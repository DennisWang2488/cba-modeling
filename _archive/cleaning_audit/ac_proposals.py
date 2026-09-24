"""Emit conservative A/C field edits, without touching source extraction rows."""
import json
from collections import Counter
from pathlib import Path

from ac_numeric import USD_SECONDARIES, parse_q_value

ROOT = Path(__file__).resolve().parents[1]

# A value is changed only when the quoted statement itself identifies it.
UNIT = {
    'beaverdam-078': 'feet', 'cedar_google-011': 'years',
    'cedar_google-108': 'years', 'cedar_qts-001': 'count',
    'dekalb_vector-066': 'years', 'desoto-053': 'feet',
    'desoto-054': 'years', 'desoto-125': 'years', 'desoto-235': 'hours',
    'festus-058': 'months', 'festus-120': 'years',
    'frederick-262': 'years', 'frederick-285': 'years',
    'hermantown-029': 'hours', 'hermantown-063': 'years',
    'hermantown-090': 'years',
    'desoto-022': 'months', 'desoto-048': 'count',
    'desoto-062': 'count', 'desoto-143': 'mills',
    'desoto-247': 'inches', 'desoto-281': 'months',
    'festus-059': 'count',
}

FREQUENCY = {
    'beaverdam-013': 'monthly', 'cedar_google-097': 'monthly',
    'desoto-022': 'monthly',
    'desoto-250': 'monthly', 'desoto-281': 'monthly',
    'frederick-082': 'quarterly', 'frederick-202': 'quarterly',
    'lancaster-058': 'monthly', 'hermantown-221': 'monthly',
    'piqua-111': 'monthly',
}

DENOMINATOR = {
    'cedar_google-119': 'per_building', 'frederick-066': 'total',
    'frederick-249': 'per_event', 'hermantown-214': 'per_sqft',
    'hermantown-219': 'per_event', 'piqua-025': 'per_sqft',
    'piqua-091': 'total', 'warrenton-007': 'per_year',
    'cedar_google-055': 'per_year', 'cedar_google-057': 'per_year',
    'cedar_qts-007': 'per_building', 'desoto-019': 'per_event',
    'desoto-048': 'per_event', 'desoto-054': 'total',
    'desoto-062': 'per_year', 'desoto-125': 'total',
    'desoto-281': 'per_event',
    'festus-058': 'total', 'festus-059': 'per_event',
    'frederick-223': 'per_event', 'hermantown-063': 'per_event',
    'lancaster-222': 'other', 'stlouis_ord-024': 'other',
}

def rows():
    for path in sorted((ROOT / 'extract').glob('*.jsonl')):
        if path.name.endswith(('.mapped.jsonl', '.validated.jsonl')):
            continue
        for line in path.read_text(encoding='utf-8').splitlines():
            if line.strip():
                yield json.loads(line)


def main():
    proposals = []
    unresolved = []
    source = list(rows())

    def add(row, path, new, reason):
        target = row
        for part in path.split('.'):
            target = target.get(part) if isinstance(target, dict) else None
        if target == new:
            return
        proposals.append({'stmt_id': row['stmt_id'], 'field': path, 'old': target,
                          'new': new, 'reason': reason, 'agent': 'AC'})

    for row in source:
        stmt = row['stmt_id']
        q = row.get('quantity') or {}
        t = row.get('time') or {}
        if stmt in UNIT:
            add(row, 'quantity.unit', UNIT[stmt], 'Unit explicitly stated in statement_text')
        if stmt in FREQUENCY:
            add(row, 'time.frequency', FREQUENCY[stmt], 'Cadence explicitly stated in statement_text')
        if stmt in DENOMINATOR:
            add(row, 'quantity.denominator', DENOMINATOR[stmt], 'Denominator explicitly supported by statement_text')
        if stmt in {'piqua-111', 'desoto-270'}:
            # The source gives only a cadence, not a numeric quantity.
            for field, new in [('quantity.status', 'absent'), ('quantity.value', None),
                               ('quantity.unit', None), ('quantity.denominator', None)]:
                add(row, field, new, 'Quoted text gives no numeric quantity; cadence belongs in time.frequency when quoted')
        if stmt == 'desoto-270':
            add(row, 'time.frequency', None, 'Quoted span stops before the monthly cadence on the continuation row')
        if q.get('status') == 'stated' and q.get('unit') == 'USD' and q.get('denominator') in (None, 'other') and stmt not in DENOMINATOR:
            unresolved.append({'stmt_id': stmt, 'issue': 'USD denominator has a natural unit outside permitted enum or cannot be inferred',
                               'value': q.get('value'), 'statement_text': row.get('statement_text')})
        if stmt == 'festus-116':
            unresolved.append({'stmt_id': stmt, 'issue': 'uncertainty_flag claims monthly cadence, but quoted fragment does not contain the cadence',
                               'value': t.get('frequency'), 'statement_text': row.get('statement_text')})

    keys = [(p['stmt_id'], p['field']) for p in proposals]
    if len(keys) != len(set(keys)):
        raise ValueError('duplicate stmt_id/field proposals')

    out = ROOT / 'cleaning_work'
    (out / 'ac_patch_proposals.json').write_text(json.dumps(proposals, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    (out / 'ac_unresolved.json').write_text(json.dumps(unresolved, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    stated = [r for r in source if (r.get('quantity') or {}).get('status') == 'stated']
    parsed = sum(parse_q_value(r['quantity'].get('value')) is not None for r in stated)
    usd = [r for r in stated if r['quantity'].get('unit') == 'USD']
    usd_parsed = sum(parse_q_value(r['quantity'].get('value')) is not None for r in usd)
    report = {'rows': len(source), 'stated_quantities': len(stated), 'parsed_stated': parsed,
              'parse_rate_stated': round(parsed / len(stated), 4), 'stated_USD': len(usd),
              'parsed_stated_USD': usd_parsed, 'parse_rate_stated_USD': round(usd_parsed / len(usd), 4),
              'proposals_by_field': dict(Counter(p['field'] for p in proposals)),
              'proposed_rows': len({p['stmt_id'] for p in proposals}),
              'unresolved_stated_USD_denominator': sum(r['issue'].startswith('USD') for r in unresolved),
              'unresolved_frequency_evidence': sum(r['issue'].startswith('uncertainty') for r in unresolved),
              'stated_USD_with_value2': sum((r.get('quantity') or {}).get('value2') not in (None, '') for r in usd),
              'reviewed_monetary_secondaries': len(USD_SECONDARIES),
              'money_terms_note': 'Primary table remains one row per stated USD clause. Secondary table includes other amounts that may be alternatives, components, rates, thresholds, or illustrations; never add them indiscriminately.',
              'unresolved_ids': [r['stmt_id'] for r in unresolved]}
    (out / 'ac_report.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
