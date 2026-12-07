import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app'))

from flask import Flask, render_template, request, redirect, url_for, session, flash
from markupsafe import Markup
from functools import wraps
from datetime import date
from dotenv import load_dotenv
import history
import contributions
import logging

load_dotenv()

app = Flask(__name__)
# No fallbacks: refuse to start rather than run with a guessable password or session key.
app.secret_key = os.environ['FLASK_SECRET_KEY']
APP_PASSWORD = os.environ['APP_PASSWORD']
DATA_FILE = 'data/portfolio_data.csv'
PRICE_FETCH_MARKER = 'data/last_price_fetch'  # touched on each fetch; its date says if we fetched today
HISTORY_FILE = 'data/deviation_history.csv'
# Satellite tickers hidden from the page (e.g. sold off). Kept apart from portfolio_data.csv so their rows stay intact.
ARCHIVE_FILE = 'data/archived.txt'
DATA_DIR, EXAMPLE_DIR = 'data', 'example'

os.makedirs('logs', exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    filename='logs/app.log',
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
)
logger = logging.getLogger(__name__)


def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not session.get('authenticated'):
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated


def load_portfolio(update_prices=False):
    from portfolio import Portfolio
    return Portfolio(DATA_FILE, update_prices=update_prices)


def fetch_prices():
    load_portfolio(update_prices=True).save_portfolio(keep_mtime=True)
    open(PRICE_FETCH_MARKER, 'w').close()


def fetched_prices_today():
    return os.path.exists(PRICE_FETCH_MARKER) and \
        date.fromtimestamp(os.path.getmtime(PRICE_FETCH_MARKER)) == date.today()


SHARES_STALE_DAYS = 30


def archived(p):
    """Archived satellite tickers still in the portfolio. Core tickers can't be archived: the model portfolio decides them."""
    names = set(open(ARCHIVE_FILE).read().split()) if os.path.exists(ARCHIVE_FILE) else set()
    return {t for t in names if t in p.portfolio.index and t not in p.core_portfolio.index}


def shown(p):
    """Holdings the page counts and lists: everything except archived satellite holdings."""
    return p.portfolio[~p.portfolio.index.isin(archived(p))]


def statement(p):
    """Figures every screen shares, all in CAD."""
    df = shown(p)
    is_core = df.index.isin(p.core_portfolio.index)
    # Share counts are as of the data file's last change; price fetches don't count (see save_portfolio).
    shares_date = date.fromtimestamp(os.path.getmtime(p.filepath))
    return {
        'shares_date': shares_date.isoformat(),
        'shares_age': (date.today() - shares_date).days,
        'stale_days': SHARES_STALE_DAYS,
        'core_total': df[is_core].total_value_cad.sum(),
        'satellite_total': df[~is_core].total_value_cad.sum(),
        'total': df.total_value_cad.sum(),
        'prices_date': ' to '.join(sorted({df.update_date.min().strftime('%Y-%m-%d'),
                                           df.update_date.max().strftime('%Y-%m-%d')})),
        'fx': round(p.exchange_rate, 4),
        'fx_date': date.fromtimestamp(os.path.getmtime('data/exchange_rate.txt')).isoformat(),
        'fetched_today': fetched_prices_today(),
    }


def imbalance(p):
    """Each core holding against its target, furthest off first. off_value < 0 means below target."""
    # shortcut: uses local-currency values; fine while every core holding is CAD-priced, revisit if a USD ETF joins the model.
    core = p.core_portfolio
    total = core.total_value.sum()
    rows = [{'ticker': t, 'shares': x.quantity, 'value': x.total_value, 'now': x.total_value / total * 100, 'target': x.target_allocation * 100,
             'off_value': x.total_value - x.target_allocation * total} for t, x in core.iterrows()]
    return sorted(rows, key=lambda r: -abs(r['off_value']))


def rebalance_plan(p, mode):
    """Trades back to target. 'buy': buy only, nothing sold. 'trade': buy and sell, about cash-neutral."""
    core = p.get_no_sell_report_data()['report'] if mode == 'buy' else p.core_portfolio
    q, cost = ('rebalance_quantity_no_sell', 'rebalancing_cost_no_sell') if mode == 'buy' \
        else ('rebalance_quantity', 'rebalancing_cost')
    lines = [{'ticker': t, 'shares': int(x[q]), 'price': x.closing_price, 'amount': x[cost]}
             for t, x in core.iterrows() if int(x[q]) != 0]
    lines.sort(key=lambda l: -l['amount'])
    amounts = [l['amount'] for l in lines]
    return {'mode': mode, 'lines': lines,
            'buy_total': sum(a for a in amounts if a > 0),
            'sell_total': -sum(a for a in amounts if a < 0),
            'net': sum(amounts)}


@app.template_filter()
def money(x):
    s = f'{abs(x):,.2f}'
    return Markup(f'<span class="neg">({s})</span>') if x < 0 else s


@app.template_filter()
def qty(x):
    s = f'{abs(int(x)):,}'
    return Markup(f'<span class="neg">({s})</span>') if x < 0 else s


@app.template_filter()
def gap(x):
    """Percentage points from target; below target in parentheses, as on a statement."""
    s = f'{abs(x):.1f}'
    return Markup(f'<span class="neg">({s})</span>') if round(x, 1) < 0 else s


@app.template_global()
def here(anchor=None, **changes):
    """This page's URL with some query args changed (None drops one), so each switch keeps the others."""
    args = {k: v for k, v in {**request.args, **changes}.items() if v}
    return url_for(request.endpoint, **args) + (f'#{anchor}' if anchor else '')


def satellite_rows(p):
    df = shown(p)
    sat = df[~df.index.isin(p.core_portfolio.index)].sort_values('total_value_cad', ascending=False)
    total = sat.total_value_cad.sum()
    return [{'ticker': t, 'shares': x.quantity, 'price': x.closing_price, 'currency': x.currency,
             'value': x.total_value_cad, 'share': x.total_value_cad / total * 100 if total else 0}
            for t, x in sat.iterrows()]


@app.route('/dashboard')  # old bookmarks and home-screen shortcuts
@app.route('/overview')
@app.route('/buy')
@app.route('/holdings')
def old_pages():
    return redirect(url_for('index'))


@app.route('/')
@login_required
def index():
    mode = 'trade' if request.args.get('plan') == 'trade' else 'buy'
    view = 'satellite' if request.args.get('view') == 'satellite' else 'core'
    try:
        p = load_portfolio()
        df = p.portfolio
        rows = imbalance(p)
        sat = satellite_rows(p)
        try:
            history.record(HISTORY_FILE, rows, sat, date.today())
        except Exception as e:  # the chart can miss a day; the page must still load
            logger.error('Could not record history: %s', e)
        return render_template('index.html', s=statement(p), rows=rows, plan=rebalance_plan(p, mode),
                               view=view, sat=sat,
                               satellite=[r['ticker'] for r in sat],
                               holdings=shown(p).sort_index().reset_index().to_dict('records'),
                               archived=sorted(archived(p)))
    except Exception as e:
        logger.error('Portfolio page error: %s', e, exc_info=True)
        return render_template('index.html', error=str(e))


@app.route('/history')
@login_required
def trend():
    view = 'satellite' if request.args.get('view') == 'satellite' else 'core'
    try:
        from portfolio import Portfolio
        # Core keeps model order so each ticker keeps its colour; satellite goes alphabetical.
        tickers = list(Portfolio._load_model(None).index) if view == 'core' else None
        return render_template('trend.html', view=view, chart=history.chart(HISTORY_FILE, view, tickers))
    except Exception as e:
        logger.error('History page error: %s', e, exc_info=True)
        return render_template('trend.html', view=view, error=str(e))


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        if request.form.get('password', '') == APP_PASSWORD:
            session['authenticated'] = True
            # The price API has few credits: fetch once, on the first login of the day.
            if not fetched_prices_today():
                try:
                    fetch_prices()
                except Exception as e:
                    logger.error('Login price fetch error: %s', e, exc_info=True)
                    flash(f'Could not fetch latest prices: {e}', 'warning')
            return redirect(url_for('index'))
        flash('Wrong password. Try again.', 'danger')
    elif session.get('authenticated'):
        return redirect(url_for('index'))
    return render_template('login.html')


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))


@app.route('/update-prices', methods=['POST'])
@login_required
def update_prices():
    try:
        fetch_prices()
        flash('Prices updated successfully.', 'success')
    except Exception as e:
        logger.error('Price update error: %s', e, exc_info=True)
        flash(f'Error updating prices: {e}', 'danger')
    return redirect(url_for('index'))


@app.route('/update-quantity', methods=['POST'])
@login_required
def update_quantity():
    ticker = request.form.get('ticker', '').upper().strip()
    try:
        quantity = int(request.form.get('quantity', -1))
        if quantity < 0:
            raise ValueError('Quantity must be zero or greater.')
        p = load_portfolio()
        p.update_quantity(ticker, quantity)
        p.save_portfolio()
        flash(f'Updated {ticker} to {quantity:,} shares.', 'success')
    except ValueError as e:
        flash(f'Invalid quantity: {e}', 'danger')
    except Exception as e:
        logger.error('Update quantity error: %s', e, exc_info=True)
        flash(f'Error updating {ticker}: {e}', 'danger')
    return redirect(url_for('index'))


@app.route('/archive', methods=['POST'])
@login_required
def archive():
    ticker = request.form.get('ticker', '').upper().strip()
    restore = request.form.get('action') == 'restore'
    try:
        p = load_portfolio()
        if ticker not in p.portfolio.index or ticker in p.core_portfolio.index:
            raise ValueError(f'{ticker} is not a satellite holding.')
        names = archived(p)
        names = names - {ticker} if restore else names | {ticker}
        with open(ARCHIVE_FILE, 'w') as f:
            f.write(''.join(t + '\n' for t in sorted(names)))
        flash(f'Restored {ticker}.' if restore else f'Archived {ticker}. Restore it under Archive holdings.', 'success')
    except Exception as e:
        logger.error('Archive error: %s', e, exc_info=True)
        flash(f'Could not change {ticker}: {e}', 'danger')
    return redirect(url_for('index'))


@app.route('/add-ticker', methods=['POST'])
@login_required
def add_ticker():
    ticker = request.form.get('ticker', '').upper().strip()
    exchange = request.form.get('exchange', '').upper().strip()
    currency = 'CAD' if exchange == 'XTSE' else 'USD'
    price_input = request.form.get('closing_price', '').strip()
    try:
        quantity = int(request.form.get('quantity', 0))
        if quantity < 0:
            raise ValueError('Quantity must be zero or greater.')
        closing_price = float(price_input) if price_input else None
        p = load_portfolio()
        result = p.add_ticker(ticker, exchange, quantity, currency, closing_price)
        if result['success']:
            p.save_portfolio()
            flash(result['message'], 'success')
        else:
            flash(result['message'], 'danger')
    except ValueError as e:
        flash(f'Invalid input: {e}', 'danger')
    except Exception as e:
        logger.error('Add ticker error: %s', e, exc_info=True)
        flash(f'Error adding {ticker}: {e}', 'danger')
    return redirect(url_for('index'))


@app.route('/contributions')
@login_required
def room():
    rooms, contribs, sample = contributions.load(DATA_DIR, EXAMPLE_DIR)
    return render_template('contributions.html', rows=contributions.summary(rooms, contribs),
                           contribs=contribs, rooms=rooms, sample=sample, accounts=contributions.ACCOUNTS,
                           today=date.today().isoformat(), close=contributions.CLOSE)


@app.route('/contributions/add', methods=['POST'])
@login_required
def add_contribution():
    f = request.form
    try:
        account, day, amount = contributions.parse(f.get('account'), f.get('date', ''), f.get('amount', ''))
        contributions.add(DATA_DIR, account, day, amount)
        flash(f'Added {account} contribution of ${amount:,.2f} on {day}.', 'success')
    except ValueError as e:
        flash(f'Could not add that contribution: {e}', 'danger')
    except Exception as e:
        logger.error('Add contribution error: %s', e, exc_info=True)
        flash(f'Could not add that contribution: {e}', 'danger')
    return redirect(url_for('room'))


@app.route('/contributions/remove', methods=['POST'])
@login_required
def remove_contribution():
    try:
        gone = contributions.remove(DATA_DIR, int(request.form.get('index', -1)))
        flash(f"Removed {gone['account']} contribution of ${float(gone['amount']):,.2f} on {gone['date']}.", 'success')
    except Exception as e:
        logger.error('Remove contribution error: %s', e, exc_info=True)
        flash(f'Could not remove that contribution: {e}', 'danger')
    return redirect(url_for('room'))


@app.route('/contributions/room', methods=['POST'])
@login_required
def set_room():
    f = request.form
    try:
        account, as_of, amount = contributions.parse(f.get('account'), f.get('as_of', ''), f.get('room', ''), allow_zero=True)
        contributions.set_room(DATA_DIR, account, as_of, amount)
        flash(f'{account} room set to ${amount:,.2f} as of {as_of}.', 'success')
    except ValueError as e:
        flash(f'Could not set that room: {e}', 'danger')
    except Exception as e:
        logger.error('Set room error: %s', e, exc_info=True)
        flash(f'Could not set that room: {e}', 'danger')
    return redirect(url_for('room'))


if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=8080)
