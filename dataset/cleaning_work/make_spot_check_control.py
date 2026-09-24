"""Build dataset/review/spot_check_control_30.xlsx: a human check of 30 control_locus labels.

Stratified by control_locus (city 6, developer 6, fixed_external 6, negotiated 12) and, within each value, by the
rule branch that fired and by document (at most one row per document per value where possible). Rows already fixed
by override and rows in the earlier spot_check_30.xlsx are excluded. Seeded, so the sample is reproducible.
Run: python dataset/cleaning_work/make_spot_check_control.py
"""
import json, random, re
from pathlib import Path
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

BASE = Path(__file__).resolve().parents[1]
OUT = BASE / 'review' / 'spot_check_control_30.xlsx'
QUOTA = {'city': 6, 'developer': 6, 'fixed_external': 6, 'negotiated': 12}
VERDICTS = ['agree', 'should_be_city', 'should_be_developer', 'should_be_negotiated', 'should_be_fixed_external']
rng = random.Random(20260924)

rows = [json.loads(l) for f in sorted((BASE / 'extract_v1.1').glob('*.mapped.jsonl'))
        for l in f.read_text(encoding='utf-8').splitlines() if l.strip()]
seen = set(pd.read_excel(BASE / 'review' / 'spot_check_30.xlsx', sheet_name=0).stmt_id)
pool = [r for r in rows if not r['control_locus_rule'].startswith('override') and r['stmt_id'] not in seen]


def branch(r):
    return re.sub(r"'.*'", '', r['control_locus_rule']).split(':')[0]


def rule_text(r):
    t = r['control_locus_rule']
    if t.startswith('legal_basis outside'):
        t += f": '{r.get('legal_basis')}'"
    return t


picked = []
for value, n in QUOTA.items():
    cand = [r for r in pool if r['control_locus'] == value]
    rng.shuffle(cand)
    branches = sorted({branch(r) for r in cand}, key=lambda b: -sum(branch(r) == b for r in cand))
    # take one row per branch in turn (rarest branches kept by round-robin), new documents first
    by_branch = {b: [r for r in cand if branch(r) == b] for b in branches}
    docs, out = set(), []
    while len(out) < n and any(by_branch.values()):
        for b in branches:
            if len(out) >= n or not by_branch[b]:
                continue
            lst = by_branch[b]
            r = next((x for x in lst if x['project_id'] not in docs), lst[0])
            lst.remove(r); out.append(r); docs.add(r['project_id'])
    picked += out

picked.sort(key=lambda r: (list(QUOTA).index(r['control_locus']), r['project_id'], r['stmt_id']))
wb = Workbook()
ws = wb.active; ws.title = 'check'
head = ['stmt_id', 'document', 'statement_text', 'top_level', 'control_locus', 'rule_fired', 'human_verdict', 'note']
ws.append(head)
for r in picked:
    ws.append([r['stmt_id'], r['project_id'], r['statement_text'], r['top_level'], r['control_locus'], rule_text(r), None, None])
dv = DataValidation(type='list', formula1='"' + ','.join(VERDICTS) + '"', allow_blank=True,
                    showErrorMessage=True, errorTitle='Pick from the list', error='Use one of: ' + ', '.join(VERDICTS))
ws.add_data_validation(dv); dv.add(f'G2:G{len(picked) + 1}')
widths = dict(A=20, B=18, C=90, D=16, E=15, F=45, G=24, H=40)
for col, w in widths.items():
    ws.column_dimensions[col].width = w
fill = PatternFill('solid', fgColor='FFF2CC')
for c in ws[1]:
    c.font = Font(bold=True)
for row in ws.iter_rows(min_row=2):
    for c in row:
        c.alignment = Alignment(wrap_text=True, vertical='top')
    row[6].fill = fill; row[7].fill = fill
ws.freeze_panes = 'C2'

rd = wb.create_sheet('README', 0)
for line in [
    'Question for each row: who can change this number (or duty) in the next contract?',
    'negotiated = written into the agreement, both sides must agree to change it; city = the city can change it alone (its own code, or the agreement leaves the choice to the city); developer = the agreement leaves the choice to the developer; fixed_external = set by state/federal law, a regulator, a utility tariff or a third party.',
    'Read statement_text only (the quote is verbatim). Ignore how the duty is carried out; judge only who can reset the term itself. A developer "shall" duty is negotiated, not city.',
    'In human_verdict (yellow) pick "agree" if control_locus is right, otherwise the value it should be. rule_fired shows which rule or keyword produced the label.',
    'Use note for anything unclear (e.g. "depends on another document"). Leave no verdict blank; return the file as is.',
]:
    rd.append([line])
rd.column_dimensions['A'].width = 130
for row in rd.iter_rows():
    row[0].alignment = Alignment(wrap_text=True, vertical='top')
wb.save(OUT)
print(OUT, len(picked), pd.Series([r['control_locus'] for r in picked]).value_counts().to_dict(),
      'documents', len({r['project_id'] for r in picked}))
