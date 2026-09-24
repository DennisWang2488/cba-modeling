"""Plain-number parser and post-merge money table for cleaning v1.1."""
import csv
import json
import re
from pathlib import Path


PLAIN_NUMBER = re.compile(r'^\s*\$?\s*([+-]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?|[+-]?\.\d+)\s*%?\s*$')


def parse_q_value(value):
    """Return float for a standalone figure; formulas, ranges and prose stay null."""
    if isinstance(value, bool) or value is None:
        return None
    if isinstance(value, (int, float)):
        return float(value)
    match = PLAIN_NUMBER.fullmatch(str(value))
    return float(match.group(1).replace(',', '')) if match else None


MONEY_FIELDS = ['project_id', 'stmt_id', 'top_level', 'payment_subclass', 'obligor_canon',
                'beneficiary', 'q_value_num', 'q_value_raw', 'q_value2', 'q_value2_meaning',
                'q_value2_is_usd', 'q_value2_num', 'q_denominator', 'q_cap', 't_start_event',
                't_frequency', 'activation_condition', 'verification', 'remedy']

SECONDARY_FIELDS = ['project_id', 'stmt_id', 'value', 'value_num', 'meaning', 'unit',
                    'denominator', 'classification', 'warning']

# Manually reviewed against statement_text; all other value2 values in stated-USD
# rows are dates, durations, percentages, square footage, acres, or gallons.
USD_SECONDARIES = {
    'desoto-201': ('total', 'investment_component'),
    'desoto-214': ('per_sqft', 'rate'),
    'frederick-033': ('total', 'payment'),
    'frederick-044': ('total', 'payment'),
    'frederick-090': ('total', 'illustrative_cost'),
    'hermantown-206': ('per_event', 'refundable_deposit'),
    'hermantown-211': ('other', 'rate_per_acre'),
    'hermantown-215': ('other', 'fee_per_toilet'),
    'hermantown-221': ('other', 'monthly_service_charge'),
    'lancaster-032': ('per_building', 'alternative_payment'),
    'lancaster-033': ('per_building', 'alternative_payment'),
    'lancaster-102': ('total', 'guarantor_net_worth_threshold'),
    'piqua-013': ('per_building', 'alternative_payment'),
    'stlouis-004': ('other', 'revenue_shortfall_increment'),
    'stlouis-008': ('total', 'estimated_payment_total'),
}


def build_money_table(extract_dir, csv_path, secondary_csv_path=None):
    """Use the cleaned, mapped JSONL; emit every stated USD term, including formulas."""
    rows = []
    secondaries = []
    for path in sorted(Path(extract_dir).glob('*.mapped.jsonl')):
        for line in path.read_text(encoding='utf-8').splitlines():
            if not line.strip():
                continue
            item = json.loads(line)
            q = item.get('quantity') or {}
            t = item.get('time') or {}
            if q.get('status') != 'stated' or q.get('unit') != 'USD':
                continue
            reviewed = USD_SECONDARIES.get(item['stmt_id'])
            if reviewed:
                denominator, classification = reviewed
                secondaries.append({
                    'project_id': item.get('project_id'), 'stmt_id': item['stmt_id'],
                    'value': q.get('value2'), 'value_num': parse_q_value(q.get('value2')),
                    'meaning': q.get('value2_meaning'), 'unit': 'USD',
                    'denominator': denominator, 'classification': classification,
                    'warning': 'Do not add to primary amounts: may be alternative, component, rate, threshold, or illustration',
                })
            rows.append({
                'project_id': item.get('project_id'), 'stmt_id': item.get('stmt_id'),
                'top_level': item.get('top_level'), 'payment_subclass': item.get('payment_subclass'),
                'obligor_canon': item.get('obligor_canon') or item.get('obligor_type'),
                'beneficiary': item.get('beneficiary'), 'q_value_num': parse_q_value(q.get('value')),
                'q_value_raw': q.get('value'), 'q_value2': q.get('value2'),
                'q_value2_meaning': q.get('value2_meaning'),
                'q_value2_is_usd': int(bool(reviewed)),
                'q_value2_num': parse_q_value(q.get('value2')) if reviewed else None,
                'q_denominator': q.get('denominator'), 'q_cap': q.get('cap'),
                't_start_event': t.get('start_event'), 't_frequency': t.get('frequency'),
                'activation_condition': item.get('activation_condition'),
                'verification': item.get('verification'), 'remedy': item.get('remedy'),
            })
    with Path(csv_path).open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=MONEY_FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    secondary_csv_path = secondary_csv_path or str(Path(csv_path).with_name('money_secondary_amounts.csv'))
    with Path(secondary_csv_path).open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=SECONDARY_FIELDS)
        writer.writeheader()
        writer.writerows(secondaries)
    return len(rows)


if __name__ == '__main__':
    import sys
    print(build_money_table(*sys.argv[1:3]))
