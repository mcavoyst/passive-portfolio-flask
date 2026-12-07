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


if __name__ == '__main__':
    test_no_sell_never_sells(); test_buy_and_sell_nets_to_about_zero(); test_price_save_keeps_file_date(); print('ok')
