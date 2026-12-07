"""Run: python -m pytest tests  (or python tests/test_rebalance.py)"""
import os, sys
import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'app'))
from portfolio import Portfolio


def core(rows):
    df = pd.DataFrame(rows, columns=['ticker', 'quantity', 'closing_price', 'target_allocation']).set_index('ticker')
    df['total_value'] = df.quantity * df.closing_price
    return Portfolio._rebalance(None, df)


def test_no_sell_never_sells():
    # ZNQ has the biggest $ overweight, but XRE is the most overweight against its small target:
    # sizing to ZNQ (the old bug) would sell 4,569 XRE.
    df = Portfolio._rebalance_no_sell(None, core([
        ('VFV', 23940, 148.07, 0.525), ('ZNQ', 80000, 95.12, 0.25), ('XIU', 90000, 37.61, 0.15),
        ('XIN', 8148, 36.29, 0.05), ('XRE', 50000, 16.75, 0.025),
    ]))
    assert (df.rebalance_quantity_no_sell >= 0).all(), df.rebalance_quantity_no_sell
    assert df.loc['XRE', 'rebalance_quantity_no_sell'] == 0


def test_buy_and_sell_nets_to_about_zero():
    df = core([('A', 100, 10.0, 0.5), ('B', 300, 10.0, 0.5)])
    assert df.loc['A', 'rebalance_quantity'] == 100 and df.loc['B', 'rebalance_quantity'] == -100
    assert abs(df.rebalancing_cost.sum()) < 1


def test_price_save_keeps_file_date():
    # The page dates share counts by the file's modified time, so a price-only save must not move it.
    import tempfile
    path = os.path.join(tempfile.mkdtemp(), 'portfolio.csv')
    pd.DataFrame({'ticker': ['VFV'], 'exchange': ['XTSE'], 'quantity': [10], 'currency': ['CAD'],
                  'closing_price': [1.0], 'update_date': ['2024-11-08']}).to_csv(path, index=False)
    os.utime(path, (1_700_000_000, 1_700_000_000))
    p = Portfolio.__new__(Portfolio)
    p.portfolio = p._load_portfolio(path)
    p.save_portfolio(keep_mtime=True)
    assert os.path.getmtime(path) == 1_700_000_000
    p.save_portfolio()
    assert os.path.getmtime(path) > 1_700_000_000


def test_history_same_day_replaces_and_charts():
    import tempfile
    from datetime import date
    import history
    path = os.path.join(tempfile.mkdtemp(), 'history.csv')
    core = lambda now: [{'ticker': 'VFV', 'value': 100.0, 'now': now, 'target': 50.0, 'off_value': 1.0}]
    sat = lambda v: [{'ticker': 'SATA', 'value': v, 'share': 100.0}, {'ticker': 'SATB', 'value': 0.0, 'share': 0.0}]
    history.record(path, core(40.0), sat(3000.0), date(2026, 12, 1))
    assert history.chart(path, 'core', ['VFV']) == {'enough': False, 'since': '2026-12-01'}
    history.record(path, core(45.0), sat(3500.0), date(2026, 12, 2))
    history.record(path, core(47.0), sat(4100.0), date(2026, 12, 2))  # same day again: replaces, no duplicate
    h = pd.read_csv(path)
    assert len(h) == 4  # SATB at zero value isn't recorded
    assert h[h.group == 'core'].off_pts.tolist() == [-10.0, -3.0]
    c = history.chart(path, 'core', ['VFV'])
    assert c['enough'] and c['series'][0]['latest'] == -3.0
    assert [t['label'] for t in c['ticks']] == ['-10', '-5', '0', '+5', '+10']
    s = history.chart(path, 'satellite', None)
    assert [x['ticker'] for x in s['series']] == ['SATA'] and s['series'][0]['latest'] == 4100.0
    assert s['ticks'][0]['label'] == '0' and s['ticks'][-1]['label'] == '6k'


def test_contribution_room():
    import contributions as c, tempfile
    ex = os.path.join(os.path.dirname(__file__), '..', 'example')
    d = tempfile.mkdtemp()
    rooms, contribs, sample = c.load(d, ex)
    assert sample and contribs  # no real files yet: sample data
    fhsa, rrsp, tfsa = c.summary(rooms, contribs)
    assert tfsa['contributed'] == 10000 and tfsa['status'] == 'ok'
    assert rrsp['contributed'] == 10000  # the February contribution is before the as-of date
    assert fhsa['left'] == 1500 and fhsa['status'] == 'close'
    c.set_room(d, 'RRSP', '2026-03-01', 5000)
    c.add(d, 'RRSP', '2026-02-28', 900)  # before as-of: not counted
    c.add(d, 'RRSP', '2026-03-01', 6000)
    rooms, contribs, sample = c.load(d, ex)
    assert not sample and len(contribs) == 2  # real files only, no samples mixed in
    fhsa, rrsp, tfsa = c.summary(rooms, contribs)
    assert fhsa['room'] is None and tfsa['room'] is None
    assert rrsp['left'] == -1000 and rrsp['status'] == 'over'
    assert c.remove(d, 1)['amount'] == '6000'
    assert c.summary(*c.load(d, ex)[:2])[1]['status'] == 'ok'
    for bad in [('LIRA', '2026-01-01', '1'), ('RRSP', 'soon', '1'), ('RRSP', '2026-01-01', '0'), ('RRSP', '2026-01-01', 'nan')]:
        try:
            c.parse(*bad); assert False, bad
        except ValueError:
            pass


if __name__ == '__main__':
    test_no_sell_never_sells(); test_buy_and_sell_nets_to_about_zero(); test_price_save_keeps_file_date(); test_history_same_day_replaces_and_charts(); test_contribution_room(); print('ok')
