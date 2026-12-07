"""Daily record of each holding, and the History charts drawn from it.

Core rows carry how far the holding is from target; satellite rows (no targets) carry only value.
Rows with source 'backfill' were rebuilt afterwards from past closing prices; live rows leave it blank.
"""
import math
import os

import pandas as pd

COLUMNS = ['date', 'group', 'ticker', 'value', 'now', 'target', 'off_pts', 'off_value', 'source']


def record(path, core_rows, satellite_rows, day):
    """Save the day's rows (as built by flask_app.imbalance / satellite_rows). A later save the same day replaces it."""
    rows = [{'date': day.isoformat(), 'group': 'core', 'ticker': r['ticker'], 'value': round(r['value'], 2),
             'now': round(r['now'], 3), 'target': round(r['target'], 3),
             'off_pts': round(r['now'] - r['target'], 3), 'off_value': round(r['off_value'], 2)} for r in core_rows]
    rows += [{'date': day.isoformat(), 'group': 'satellite', 'ticker': r['ticker'], 'value': round(r['value'], 2),
              'now': round(r['share'], 3)} for r in satellite_rows if r['value']]
    new = pd.DataFrame(rows, columns=COLUMNS)
    if os.path.exists(path):
        old = pd.read_csv(path)
        new = pd.concat([old[old.date != day.isoformat()], new])
    # Write a temp file then swap it in, so a crash mid-write can't leave a half-written history.
    new.sort_values(['date', 'group', 'ticker']).to_csv(path + '.tmp', index=False)
    os.replace(path + '.tmp', path)


def _label(v, group):
    """Axis label: signed points for core, compact dollars (6k, 1.5M) for satellite."""
    if group == 'core':
        return f'{v:+g}' if v else '0'
    for div, unit in ((1e6, 'M'), (1e3, 'k')):
        if abs(v) >= div:
            return f'{v / div:g}{unit}'
    return f'{v:g}'


def _nice_step(span, max_ticks):
    """Smallest 1/2/2.5/5 x 10^k step that covers span in at most max_ticks steps."""
    for k in range(-1, 12):
        for m in (1, 2, 2.5, 5):
            step = m * 10 ** k
            if span <= step * max_ticks:
                return step
    return span


def chart(path, group, tickers):
    """Line chart for one group: core plots points off target (centred on 0), satellite plots value in CAD.

    tickers fixes the order, so each ticker keeps its colour (None: alphabetical). Positions are percentages of the plot area,
    so the HTML labels and a stretched SVG line up at any width.
    """
    h = pd.read_csv(path, parse_dates=['date']) if os.path.exists(path) else pd.DataFrame(columns=COLUMNS)
    h = h[h.group == group]
    tickers = tickers or sorted(h.ticker.unique())
    h = h[h.ticker.isin(tickers)]
    dates = sorted(h.date.unique())
    if len(dates) < 2:
        return {'enough': False, 'since': pd.Timestamp(dates[0]).date().isoformat() if dates else None}

    measure = 'off_pts' if group == 'core' else 'value'
    if group == 'core':
        biggest = max(h.off_pts.abs().max(), 1)
        step = _nice_step(biggest, 2)  # at most two gridlines each side of zero
        top = step * math.ceil(biggest / step)
        low = -top
    else:
        step = _nice_step(h.value.max(), 4)
        low, top = 0, step * math.ceil(h.value.max() / step)

    first, span = dates[0], (dates[-1] - dates[0]).days

    def x(d):
        return (d - first).days / span * 100

    def y(v):
        return (top - v) / (top - low) * 100

    series = []
    # shortcut: colours are defined for 8 tickers; a 9th per group would reuse none, add a slot if that happens.
    for slot, t in enumerate(tickers, start=1):
        s = h[h.ticker == t].sort_values('date')
        if s.empty:
            continue
        pts = [(x(d), y(v)) for d, v in zip(s.date, s[measure])]
        series.append({'ticker': t, 'slot': slot, 'latest': s[measure].iloc[-1],
                       'line': ' '.join(f'{a * 10:.1f},{b * 10:.1f}' for a, b in pts),
                       'end': {'x': pts[-1][0], 'y': pts[-1][1]}})
    n = round((top - low) / step)
    ticks = [{'v': v, 'y': y(v), 'label': _label(v, group)} for v in (low + i * step for i in range(n + 1))]
    rebuilt = h[h.get('source', pd.Series(dtype=str)) == 'backfill'].date
    return {'enough': True, 'series': series, 'ticks': ticks,
            'backfilled_until': pd.Timestamp(rebuilt.max()).date().isoformat() if len(rebuilt) else None,
            'start': pd.Timestamp(first).date().isoformat(), 'end': pd.Timestamp(dates[-1]).date().isoformat()}
