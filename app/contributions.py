"""FHSA, RRSP and TFSA contribution room: how much is left of the room CRA says you have.

Room is the figure CRA gives (RRSP deduction limit on the Notice of Assessment, FHSA participation
room and TFSA contribution room in My Account), entered with the date it applies from. Contributions on or after that date
count against it. CRA's figure already folds in carry-forward, the RRSP 60-day rule, the FHSA
lifetime cap and TFSA withdrawals added back on January 1, so none of those rules are coded here.

Until either real file exists in data/, the page shows the sample files in example/.
"""
import csv
import math
import os
from datetime import date

ACCOUNTS = ('FHSA', 'RRSP', 'TFSA')
ROOM_COLUMNS = ['account', 'room', 'as_of']
CONTRIB_COLUMNS = ['date', 'account', 'amount']
CLOSE = 90  # percent used at which an account counts as close to its limit


def _read(path):
    if not os.path.exists(path):
        return []
    with open(path, newline='') as f:
        return list(csv.DictReader(f))


def _write(path, columns, rows):
    # Temp file then swap, so a crash mid-write can't leave a half-written file.
    with open(path + '.tmp', 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=columns)
        w.writeheader()
        w.writerows(rows)
    os.replace(path + '.tmp', path)


def load(data_dir, example_dir):
    """(rooms, contributions, sample). Sample files are used only while neither real file exists."""
    files = [os.path.join(data_dir, n) for n in ('contribution_room.csv', 'contributions.csv')]
    sample = not any(os.path.exists(f) for f in files)
    if sample:
        files = [os.path.join(example_dir, n) for n in ('contribution_room.csv', 'contributions.csv')]
    rooms = {r['account']: {'room': float(r['room']), 'as_of': r['as_of']} for r in _read(files[0])}
    contribs = [{'date': r['date'], 'account': r['account'], 'amount': float(r['amount'])} for r in _read(files[1])]
    return rooms, contribs, sample


def summary(rooms, contribs):
    """One row per account: room, what's been contributed since its as-of date, what's left, and a status."""
    rows = []
    for a in ACCOUNTS:
        r = rooms.get(a)
        if not r:
            rows.append({'account': a, 'room': None})
            continue
        used = sum(c['amount'] for c in contribs if c['account'] == a and c['date'] >= r['as_of'])
        pct = used / r['room'] * 100 if r['room'] else (100 if used else 0)
        left = r['room'] - used
        status = 'over' if left < 0 else 'full' if left == 0 else 'close' if pct >= CLOSE else 'ok'
        rows.append({'account': a, 'room': r['room'], 'as_of': r['as_of'], 'contributed': used, 'left': left,
                     'pct': pct, 'status': status})
    return rows


def parse(account, day, amount, allow_zero=False):
    """Validate form input; raises ValueError with a message fit to show."""
    if account not in ACCOUNTS:
        raise ValueError('Choose FHSA, RRSP or TFSA.')
    day = date.fromisoformat(day).isoformat()  # ValueError on a bad date
    amount = round(float(amount), 2)
    if not math.isfinite(amount):
        raise ValueError('Enter a number.')
    if allow_zero and amount < 0:
        raise ValueError("Room can't be negative.")
    if not allow_zero and amount <= 0:
        raise ValueError('Amount must be more than zero.')
    return account, day, amount


def add(data_dir, account, day, amount):
    path = os.path.join(data_dir, 'contributions.csv')
    rows = _read(path) + [{'date': day, 'account': account, 'amount': amount}]
    _write(path, CONTRIB_COLUMNS, sorted(rows, key=lambda r: r['date']))
    _touch_room(data_dir)


def remove(data_dir, index):
    path = os.path.join(data_dir, 'contributions.csv')
    rows = _read(path)
    if not 0 <= index < len(rows):
        raise ValueError('That contribution is no longer there.')
    gone = rows.pop(index)
    _write(path, CONTRIB_COLUMNS, rows)
    return gone


def set_room(data_dir, account, as_of, room):
    path = os.path.join(data_dir, 'contribution_room.csv')
    rows = [r for r in _read(path) if r['account'] != account] + [{'account': account, 'room': room, 'as_of': as_of}]
    _write(path, ROOM_COLUMNS, sorted(rows, key=lambda r: r['account']))
    if not os.path.exists(os.path.join(data_dir, 'contributions.csv')):
        _write(os.path.join(data_dir, 'contributions.csv'), CONTRIB_COLUMNS, [])


def _touch_room(data_dir):
    # Saving anything leaves sample mode, so both real files must exist from then on.
    path = os.path.join(data_dir, 'contribution_room.csv')
    if not os.path.exists(path):
        _write(path, ROOM_COLUMNS, [])
