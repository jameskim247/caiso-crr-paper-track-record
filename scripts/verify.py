"""Independent read-only check of the CurrentIQ complete daily record format."""
import argparse
import csv
import hashlib
import json
import math
import statistics
import sys
from datetime import date, timedelta
from decimal import Decimal
from itertools import groupby
from pathlib import Path

HEADERS = {
    'daily': 'date,pnl,cumulative_pnl,pnl_drawdown,proof_id',
    'weekly': 'period_start,period_end,pnl,max_pnl_drawdown,proof_id',
    'monthly': 'period_start,period_end,pnl,max_pnl_drawdown,proof_id',
    'summary': 'year,period_start,period_end,pnl,max_pnl_drawdown,sharpe,proof_id',
    'stress': 'year,worst_day,worst_day_pnl,worst_month,worst_month_pnl,max_pnl_drawdown,proof_id',
}


def require(test, message):
    if not test:
        raise ValueError(message)


def rows(root, key):
    sub = 'risk' if key == 'stress' else 'core'
    path = root / 'data' / sub / (key+'.csv')
    with path.open(encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f)
        fields=HEADERS[key].split(',')
        require(reader.fieldnames in (fields, fields[:-1]+['status','proof_id']), f'{key} header')
        for n, row in enumerate(reader, 2):
            require(None not in row and None not in row.values(), f'{key} row {n} width')
            proof = row.pop('proof_id')
            body = json.dumps(row, sort_keys=True, separators=(',', ':')).encode()
            require(hashlib.sha256(body).hexdigest() == proof, f'{key} proof on line {n}')
            yield row


def units(amount):
    x = Decimal(amount)
    require(x.is_finite() and x.as_tuple().exponent == -6, f'Expected six decimal places, got {amount!r}')
    return int(x*1_000_000)


def groups(a, period):
    return [list(g) for _, g in groupby(a, lambda pair: period(pair[0]))]


def months(a):
    return groups(a, lambda d: (d.year, d.month))


def total(a):
    return sum(n for _, n in a)


def drawdown(a):
    high = cum = low = 0
    for _, n in a:
        cum += n
        high = max(high, cum)
        low = min(low, cum-high)
    return low


def check_period(a, r):
    label = str(a[0][0])
    require((r['period_start'], r['period_end']) == (label, str(a[-1][0])), 'Wrong boundaries '+label)
    require(units(r['pnl']) == total(a), 'Wrong total '+label)
    require(units(r['max_pnl_drawdown']) == drawdown(a), 'Wrong drawdown '+label)
    if 'sharpe' in r:
        values = list(map(total, months(a)))
        if len(set(values)) < 2:
            require(r['sharpe'] == '', 'Undefined Sharpe should be blank '+label)
        else:
            ratio = math.sqrt(12)*statistics.mean(values)/statistics.stdev(values)
            require(abs(float(r['sharpe'])-ratio) <= 0.00050001, 'Wrong Sharpe '+label)


AUTUMN = ('2026-10','2026-11')
ESTIMATE_HASHES = {'2026-10': 'e4fdd5ed67ac517c93b7f1de6d51195fff7099dbb78a3473bddf7e4e64e48e53', '2026-11': 'a32ea2b7f87684c736bea64822d4e8af9e97970c43a96dcdce64c0d905e97a74'}

def pending_months(root):
    with (root/'data/core/provisional.csv').open() as stream:
        rows = list(csv.DictReader(stream))
    if [x['delivery_month'] for x in rows] != list(AUTUMN):
        raise ValueError('Invalid reconciliation periods')
    return tuple(x['delivery_month'] for x in rows if x['status']=='PROVISIONAL')

def confirmed(ledger, pending):
    import hashlib
    if tuple(pending) not in (AUTUMN, AUTUMN[1:], ()):
        raise ValueError('Unexpected provisional sequence')
    for key in AUTUMN:
        daily = {str(d):v for d,v in ledger.items() if str(d)[:7]==key}
        if len(daily)!=(31 if key=='2026-10' else 30):
            raise ValueError('Missing autumn days')
        if key in pending and hashlib.sha256(json.dumps(daily,sort_keys=True).encode()).hexdigest()!=ESTIMATE_HASHES[key]:
            raise ValueError('Provisional daily values changed')
    return {d:v for d,v in ledger.items() if str(d)[:7] not in pending}

def label_csv(raw, pending):
    import io,hashlib
    reader=csv.DictReader(io.StringIO(raw.decode()))
    out=io.StringIO()
    fields=[k for k in reader.fieldnames if k not in ('status','proof_id')]
    w=csv.writer(out,lineterminator='\n')
    w.writerow(fields+['status','proof_id'])
    for row in reader:
        record={k:row[k] for k in fields}
        start=row.get('date',row.get('period_start',row.get('year','')+'-01'))[:7]
        end=row.get('date',row.get('period_end',row.get('year','')+'-12'))[:7]
        status='SIMULATED'
        if any(start<=m<=end for m in pending):
            status='PROVISIONAL' if start==end else 'INCLUDES_PROVISIONAL'
        elif start==end and start in AUTUMN:
            status='RECONCILED'
        record['status']=status
        proof=hashlib.sha256(json.dumps(record,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        w.writerow([*record.values(),proof])
    return out.getvalue().encode()

def pending_label(pending):
    return ('PROVISIONAL  /  '+('Oct and Nov 2026' if len(pending)==2 else 'Nov 2026')+' included in results') if pending else ''

def autumn_report(ledger, prefix=''):
    """Only complete ledger months can replace the dated estimates. Integer microdollars."""
    import calendar
    from decimal import Decimal
    estimates = {10: 131881957187, 11: -166647662322}
    fmt = lambda n: format(Decimal(n) / 1000000, '.6f')
    money = lambda n: ('−' if n < 0 else '') + '$' + format(abs(Decimal(n)) / 1000000, ',.2f')
    lines = ['delivery_month,status,estimate_as_of,original_estimate_usd,reconciled_simulation_usd,revision_usd']
    table = ['| Delivery | Status | Original estimate | Reconciled P&L | Revision |',
             '|---|---|---:|---:|---:|']
    pending = False
    for month, original in estimates.items():
        key = date(2026, month, 1)
        dates = [key.replace(day=i+1) for i in range(calendar.monthrange(2026, month)[1])]
        daily = [ledger[d] for d in dates if d in ledger]
        if daily and (len(daily) != len(dates) or pending):
            raise ValueError('Incomplete or out-of-order autumn ledger')
        pending = not daily
        status = 'PROVISIONAL' if pending else 'RECONCILED'
        amounts = [original, None, None] if pending else [original, sum(daily), sum(daily)-original]
        lines.append(','.join([str(key)[:7], status, '2026-12-20'] + [fmt(x) if x is not None else '' for x in amounts]))
        table.append('| ' + ' | '.join([key.strftime('%B %Y'), '**'+status+'**'] + [money(x) if x is not None else '—' for x in amounts]) + ' |')
    title = 'Provisional estimates' if pending else 'Reconciled estimates'
    note = ('These hypothetical estimates can change. The ledger, total P&L, Sharpe and drawdown include provisional months. ' if pending else 'Both months are included in the ledger and performance figures. ')
    note += 'Reconciled P&L is a simulation using published inputs. No live trades occurred.'
    text = '## ' + title + ' · October–November 2026\n\n' + '\n'.join(table)
    text += '\n\n' + note + '\n\nThe restated estimates used proxy deductions. Reconciliation applies the monthly market-wide deduction calculated from published CAISO payments. Individual accounts may differ. [Monthly reconciliation CSV](' + prefix + 'data/core/provisional.csv)'
    return ('\n'.join(lines)+'\n').encode(), text


def annotate(root,pending):
    ledger = {date.fromisoformat(r['date']):units(r['pnl']) for r in rows(root,'daily')}
    settled=confirmed(ledger,pending)
    for f in (root/'data').rglob('*.csv'):
        if f.name!='provisional.csv':f.write_bytes(label_csv(f.read_bytes(),pending))
    for name, prefix in [('README.md',''), ('data/docs/caiso-crr-investor-overview.md','../../')]:
        data, notice = autumn_report(settled, prefix)
        page = root/name
        before, marker, after = page.read_text(encoding='utf8').partition('**Net ')
        require(marker and '## Provisional estimates' not in before and '## Reconciled estimates' not in before, 'Expected fresh report')
        page.write_bytes((before+notice+'\n\n'+marker+after).encode())
    (root/'data/core/provisional.csv').write_bytes(data)
    files = [root/'README.md'] + sorted(p for p in (root/'data').rglob('*') if p.is_file())
    (root/'proof/records.sha256').write_bytes(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(root).as_posix()+'\n' for p in files).encode())

def check(root, start, end):
    root = root.resolve()
    require(start.day == 1 and (end+timedelta(days=1)).day == 1 and end >= start,
            'Select complete calendar months')
    a = []
    high = cum = 0
    for r in rows(root, 'daily'):
        d = date.fromisoformat(r['date'])
        require(d == start+timedelta(days=len(a)), f'Missing, repeated or out-of-order date near {d}')
        require(r['pnl'] != '', f'Unscored {d}. Review coverage. Never fill this with an assumed zero.')
        amount = units(r['pnl'])
        a.append((d, amount))
        cum += amount
        high = max(high, cum)
        require(units(r['cumulative_pnl']) == cum and units(r['pnl_drawdown']) == cum-high,
                f'Daily cumulative or drawdown mismatch {d}')
    require(a and a[-1][0] == end, 'Record does not reach the requested end date')
    years = groups(a, lambda d: d.year)
    for k, buckets in [('weekly', groups(a, lambda d: d.isocalendar()[:2])),
                       ('monthly', months(a)), ('summary', years+[a])]:
        reports = list(rows(root, k))
        require(len(reports) == len(buckets), f'{k} period count')
        for i, (g, r) in enumerate(zip(buckets, reports)):
            if k == 'summary':
                require(r['year'] == (str(g[0][0].year) if i<len(years) else 'Total'), 'Year label')
            check_period(g, r)
    stress = list(rows(root, 'stress'))
    require(len(years) == len(stress), 'Risk row count')
    for g, r in zip(years, stress):
        day, loss = min(g, key=lambda x: x[1])
        worst = min(months(g), key=total)
        require(r['year'] == str(day.year) and r['worst_day'] == str(day)
                and units(r['worst_day_pnl']) == loss and r['worst_month'] == str(worst[0][0])[:7]
                and units(r['worst_month_pnl']) == total(worst)
                and units(r['max_pnl_drawdown']) == drawdown(g), f'Annual risk {day.year}')
    expected = {'README.md'} | {p.relative_to(root).as_posix() for p in (root/'data').rglob('*') if p.is_file()}
    for name, prefix in [('README.md',''), ('data/docs/caiso-crr-investor-overview.md','../../')]:
        pending=pending_months(root)
        data, notice = autumn_report(confirmed(dict(a),pending), prefix)
        for f in (root/'data').rglob('*.csv'):
            if f.name!='provisional.csv':require(label_csv(f.read_bytes(),pending)==f.read_bytes(),'Status or hash mismatch')
        require((root/'data/core/provisional.csv').read_bytes()==data and notice in (root/name).read_text(encoding='utf8'), 'Reconciliation mismatch')
    seen = set()
    for line in (root/'proof/records.sha256').read_text(encoding='utf-8').splitlines():
        checksum, name = line.split('  ', 1)
        path = root/name
        require(name in expected-seen and path.resolve().is_relative_to(root), 'Unexpected manifest path '+name)
        require(hashlib.sha256(path.read_bytes()).hexdigest() == checksum, 'File digest mismatch '+name)
        seen.add(name)
    require(seen == expected, 'Missing file hashes '+str(sorted(expected-seen)))
    print(f'PASS {root.name} | {len(a)} days | {len(months(a))} months | net {cum/1e6:,.2f} USD | '
          f'Sharpe {reports[-1]["sharpe"]} | drawdown {drawdown(a)/1e6:,.2f} USD')


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('checkout', type=Path, nargs='?', default=Path(__file__).resolve().parents[1])
    cli.add_argument('--start', type=date.fromisoformat, default=date(2023, 1, 1))
    cli.add_argument('--end', type=date.fromisoformat, default=date.fromisoformat('2026-11-30'))
    opts = cli.parse_args()
    try:
        check(opts.checkout, opts.start, opts.end)
    except (ValueError, KeyError, OSError, ArithmeticError, csv.Error) as exc:
        sys.exit('FAIL '+str(exc))
