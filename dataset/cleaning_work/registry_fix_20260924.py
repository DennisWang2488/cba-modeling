"""Registry corrections of 24 Sept 2026, after the study-guide fact check against the FAS report.

1. The 26 rows coded as project_id stlouis_ord come from a 2017 St. Louis TIF ordinance (Board Bill 286 CS), which had no
   registry row; stlouis_final (the TerraWatt final plan, news only) was wrongly marked as coded. Kept in the corpus by decision
   of 24 Sept; the 2024-2026 date range bounds the search, it does not exclude documents found.
2. New column fas_indexed: how each row relates to the 10 agreements compared in FAS, "Before Breaking Ground" (Sept 2026).
Idempotent. Prints every change.
"""
from pathlib import Path
import pandas as pd

path = Path(__file__).resolve().parents[1] / 'projects_registry_v1.csv'
r = pd.read_csv(path, dtype=str, keep_default_na=False)
before = r.copy()

if 'stlouis_ord' not in set(r.project_id):
    r = pd.concat([r, pd.DataFrame([{
        'project_id': 'stlouis_ord', 'project': 'St. Louis TIF ordinance and redevelopment agreement (Board Bill 286 CS, Green Street Development Group)',
        'jurisdiction': 'St. Louis', 'state': 'MO', 'doc_date': '2017-01-20', 'instrument': 'TIF ordinance + redevelopment agreement',
        'status': 'Enacted 2017; OUTSIDE the 2024-2026 window; kept in corpus (decision 2026-09-24)', 'url': '',
        'text_available': 'yes', 'clause_coded': 'yes (v1.1, workforce / non-discrimination / bond-disclosure clauses only)',
        'tier': 'out-of-window', 'source_round': 'pilot',
        'notes': 'source file sources/stlouis_final.pdf and pdftext/stlouis_final.txt (file name is misleading); 26 rows; not a data-center CBA'}])],
        ignore_index=True)

if 'elpaso' not in set(r.project_id):
    # found 24 Sept while checking FAS coverage; executed Dec 2023 (the 17 Sept screening had excluded it as pre-2024,
    # reversed the same day: the date range bounds the search only). Coded 24 Sept from the three FAS copies.
    r = pd.concat([r, pd.DataFrame([{
        'project_id': 'elpaso', 'project': 'Wurldwide LLC (Meta) "Project Seafox" Chapter 380 Economic Development Program Agreement',
        'jurisdiction': 'El Paso', 'state': 'TX', 'doc_date': '2023-12-04', 'instrument': 'Ch.380 economic development program agreement (+ Ch.312 tax abatement, Stan Roberts Ave development agreement)',
        'status': 'Executed (council approval 2023-12-04); OUTSIDE the 2024-2026 window', 'url': 'https://www.elpasotexas.gov/assets/Documents/CoEP/Data-Centers/Ex-Wurldwide-380-Agreement-Seafox.pdf',
        'text_available': 'not_fetched', 'clause_coded': 'no', 'tier': 'out-of-window', 'fas_indexed': 'yes (the El Paso agreement FAS used; FAS mirror also hosts it)',
        'source_round': '2026-09-24 FAS check',
        'notes': 'FAS copies: fas.org/wp-content/uploads/2026/08/El-Paso-TX-Economic-Dev-Program-Agreement-MEMORANDUM-OF-UNDERSTANDING.pdf (12.1 MB), '
                 '...El-Paso-TX-Seafox_City_312_Tax_Abatement_Agreement_4873-7616-2427_11.pdf (9.9 MB), ...El-Paso-TX-Road-Improvements-Ex._Development_Agreement_Stan_Roberts.pdf (1.7 MB); '
                 'city copy 6.2 MB; Legistar 23-1572; same project as elpaso_meta (CBA still in negotiation)'}])], ignore_index=True)

i = r.index[r.project_id.eq('stlouis_final')][0]
r.loc[i, 'clause_coded'] = 'no'
if 'coded rows are the 2017 ordinance' not in r.loc[i, 'notes']:
    r.loc[i, 'notes'] = 'final text not located; coded rows are the 2017 ordinance, see stlouis_ord'

FAS = {
    'cedar_qts': 'same project; we coded only the approval resolution, FAS used the full amended and restated DA',
    'cedar_qts_full': 'yes (the document FAS used); not coded, un-OCRed scan',
    'pima_blue': 'yes', 'dekalb_vector': 'yes', 'festus': 'yes', 'lancaster': 'yes', 'warrenton': 'yes (FAS also had only the cost-benefit plan)',
    'stlouis': 'yes (FAS also used the term sheet plus conditional-use terms)',
    'frederick': 'yes (FAS calls it executed; county rejected it 2026-09-14)',
    'elpaso_meta': 'same project; FAS used the 2023 Ch.380 agreement, see elpaso',
    'marysville_aws': 'unclear: FAS describes its Marysville document in terms closer to marysville_anadonna',
    'marysville_anadonna': 'unclear: possibly the Marysville document FAS used',
}
if 'fas_indexed' not in r.columns:
    r.insert(r.columns.get_loc('source_round'), 'fas_indexed', '')
for pid, v in FAS.items():
    r.loc[r.project_id.eq(pid), 'fas_indexed'] = v

# Decision 2026-09-24 (later the same day): the 2024-2026 date range bounds the search, it is not an exclusion rule.
# Older documents that are found are kept and coded like any other.
WINDOW = {
    'stlouis_ord': dict(status='Enacted 2017; kept in corpus (date range bounds the search, not inclusion)', tier='B'),
    'elpaso': dict(status='Executed (council approval 2023-12-04); added to corpus 2026-09-24', tier='B',
                   text_available='yes (380 and 312 OCR; road DA text layer)', clause_coded='yes (v1.3; 380 + 312 + road DA as one project)',
                   url='https://fas.org/wp-content/uploads/2026/08/El-Paso-TX-Economic-Dev-Program-Agreement-MEMORANDUM-OF-UNDERSTANDING.pdf'),
}
for pid, vals in WINDOW.items():
    for c, v in vals.items():
        r.loc[r.project_id.eq(pid), c] = v

j = r.index[r.project_id.eq('marysville_aws')][0]
r.loc[j, 'notes'] = r.loc[j, 'notes'].replace('only FAS-index CBA we lack', 'FAS Marysville document unclear (see fas_indexed)')

r.to_csv(path, index=False, encoding='utf-8')
new = r.set_index('project_id'); old = before.set_index('project_id')
for pid in new.index:
    for c in new.columns:
        a = old.loc[pid, c] if (pid in old.index and c in old.columns) else '<none>'
        if a != new.loc[pid, c]:
            print(f'{pid}.{c}: {a!r} -> {new.loc[pid, c]!r}')
print('rows', len(r))
