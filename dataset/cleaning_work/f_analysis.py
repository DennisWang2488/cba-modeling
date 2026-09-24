"""Descriptive F1-F8 tables for the cleaned single-coder clause dataset.

Run only after clauses_v1.1.csv and money_terms.csv are rebuilt:
    python dataset/cleaning_work/f_analysis.py
"""
from __future__ import annotations

import csv
import json
import re
import shutil
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
TABLES = ROOT / 'analysis_tables'
CLAUSES = ROOT / 'clauses_v1.1.csv'
MONEY = ROOT / 'money_terms.csv'
SECONDARY = ROOT / 'money_secondary_amounts.csv'
REGISTRY = ROOT / 'projects_registry_v1.csv'
F9 = ROOT / 'cleaning_work'

# These document types are analytical bins, not assertions of legal effect.
TYPE = {
    'lancaster': 'CBA', 'liberty': 'CBA', 'middlesex': 'CBA', 'pima_blue': 'CBA',
    'cedar_google': 'development agreement', 'hermantown': 'development agreement',
    'piqua': 'development agreement', 'desoto': 'development agreement',
    'frye': 'development agreement', 'deforest': 'development agreement',
    'festus': 'development agreement', 'beaverdam': 'development agreement',
    'dekalb_vector': 'development agreement', 'port_washington': 'development agreement',
    'stlouis': 'plan or termsheet', 'frederick': 'development agreement',
    'warrenton': 'plan or termsheet', 'loudoun_crossmill': 'plan or termsheet',
    'cedar_qts': 'ordinance or resolution', 'stlouis_ord': 'ordinance or resolution',
}

def save(frame: pd.DataFrame, name: str) -> None:
    frame.to_csv(TABLES / name, index=False, encoding='utf-8-sig')

def filled(series: pd.Series) -> pd.Series:
    return series.fillna('').astype(str).str.strip()

def joined_ids(series: pd.Series) -> str:
    return '; '.join(series.astype(str).tolist())

def find_all(text: str, rules: list[tuple[str, str]]) -> list[str]:
    return [name for name, pattern in rules if re.search(pattern, text, re.I)]

TRIGGERS = [
    ('litigation resolved', r'litigat|lawsuit|legal challenge|appeal.{0,35}(resolv|dismiss|final)'),
    ('state program approval', r'state.{0,45}(approv|certif|exempt|abatement)|program.{0,35}(approv|certif)'),
    ('certificate of occupancy', r'certificat.{0,20}occupancy|\boccupancy\b'),
    ('completed building or phase', r'complet.{0,35}(building|phase)|building.{0,35}complet|phase.{0,35}complet'),
    ('construction start', r'commenc.{0,25}construct|start.{0,25}construct|construct.{0,25}commenc|building permit'),
    ('jobs or investment milestone', r'\bjobs?\b|employ|investment.{0,25}(threshold|milestone|minimum)|capital.{0,25}expend'),
]
TRIGGER_ORDER = [name for name, _ in TRIGGERS]

def trigger_class(row: pd.Series) -> tuple[str, str]:
    text = ' '.join(str(row.get(c, '') or '') for c in ('t_start_event', 'activation_condition'))
    matches = find_all(text, TRIGGERS)
    if matches:
        return matches[0], '; '.join(matches), 'coded start/activation fields'
    conditions = text.strip().lower()
    if conditions in ('', 'none stated', 'none', 'not stated', 'nan'):
        quote = str(row.get('statement_text', '') or '')
        # Only use a quote fallback when the event is phrased as an explicit
        # condition/timing clause; topic mentions alone do not become triggers.
        if re.search(r'\b(?:upon|after|following|within|conditioned on|subject to|if|when)\b', quote, re.I):
            fallback = find_all(quote, TRIGGERS)
            if fallback:
                if re.search(r'\b(?:shall pay|will pay|must pay|payable|payment.{0,25}(?:due|made)|contribut(?:e|ion)|deposit|disburse)\b', quote, re.I):
                    return fallback[0], '; '.join(fallback), 'quote fallback: explicit conditional payment; review'
                return 'other', '; '.join(fallback), 'quote mentions event without a payment obligation; review'
        return 'unconditional', '', 'no coded trigger'
    return 'other', '', 'coded condition outside named triggers'

RUNG_RULES = [
    ('meet and confer or mediation only', r'meet.and.confer|mediat(?:ion|or)|non.binding arbitration'),
    ('cure period then termination', r'(cure.{0,120}terminat|terminat.{0,120}cure)'),
    ('liquidated damages or penalty', r'liquidat.{0,15}damag|\bpenalt(?:y|ies)\b|civil fine'),
    ('security instrument', r'letter of credit|\bLOC\b|performance bond|surety bond|\bbonded\b|escrow|guarant(?:y|ee)|security instrument'),
    ('specific performance or injunction', r'specific performance|injunct|injunction|mandamus'),
    ('fee shifting', r'attorney.?s? fees|legal fees|fee shifting|costs of enforcement'),
]

RUNG_EXCLUSIONS = {
    'cedar_google-066': {'fee shifting': 'each party bears its own fees'},
    'cedar_google-136': {'fee shifting': 'assignment processing expenses, not enforcement fee shifting'},
    'dekalb_vector-088': {'liquidated damages or penalty': 'indemnity for third-party penalties, not a contractual penalty', 'fee shifting': 'confidentiality proceeding indemnity, not contract-default fee shifting'},
    'desoto-082': {'liquidated damages or penalty': 'indemnity for third-party penalties, not a contractual penalty'},
    'desoto-095': {'liquidated damages or penalty': 'indemnity for third-party penalties, not a contractual penalty'},
    'desoto-113': {'specific performance or injunction': 'expressly excludes specific performance of minimum investment or construction'},
    'hermantown-139': {'liquidated damages or penalty': 'indemnity for third-party penalties, not a contractual penalty'},
    'frederick-218': {'specific performance or injunction': 'lists possible third-party claims, not a party remedy'},
    'frederick-232': {'specific performance or injunction': 'fragment describes notice; relief is stated in frederick-233'},
    'frederick-234': {'specific performance or injunction': 'expressly says equitable relief is unavailable in this condition'},
    'lancaster-206': {'specific performance or injunction': 'only a cure notice; remedy field points to another section'},
    'lancaster-207': {'specific performance or injunction': 'only a cure notice; remedy field points to another section'},
    'pima_blue-033': {'specific performance or injunction': 'expressly disclaims specific performance'},
    'piqua-139': {'cure period then termination': 'only cure notice; termination appears in a separate row'},
    'warrenton-008': {'security instrument': 'bond documents are cited, but the row imposes an additional PILOT'},
    'frye-039': {'security instrument': 'developer mortgage collateral is not enforcement security for the city'},
}

def remedy_rungs(row: pd.Series) -> tuple[str, str]:
    text = ' '.join(str(row.get(c, '') or '') for c in ('remedy', 'statement_text'))
    found = find_all(text, RUNG_RULES)
    # Do not code an explicit disclaimer as availability of the disclaimed remedy.
    if re.search(r'(\bno\b|\bneither\b|not entitled to|shall not).{0,45}(specific performance|injunct)', text, re.I):
        found = [x for x in found if x != 'specific performance or injunction']
    if re.search(r'(\bno\b|\bneither\b|not entitled to|shall not).{0,45}(liquidated damages|penalt)', text, re.I):
        found = [x for x in found if x != 'liquidated damages or penalty']
    if re.search(r'each party.{0,45}(own|its own).{0,25}(attorney|legal).{0,12}fees|no.{0,20}(attorney|legal).{0,12}fees', text, re.I):
        found = [x for x in found if x != 'fee shifting']
    exclusions = RUNG_EXCLUSIONS.get(row.stmt_id, {})
    found = [x for x in found if x not in exclusions]
    note = '; '.join(exclusions.values())
    if found:
        return '; '.join(found), ('explicit or described' + ('; reviewed exclusions: ' + note if note else ''))
    if re.search(r'no remedy|disclaim|waiv.{0,20}remed|limitation of liability|no party shall be entitled|under no circumstances.{0,120}(right|entitled)', text, re.I):
        return 'none or disclaimed', 'explicit disclaimer' + ('; ' + note if note else '')
    return 'none or disclaimed', 'no ladder remedy stated in this row' + ('; ' + note if note else '')

SUBJECTS = [
    ('cooling technology', r'cooling|chiller|evaporation'),
    ('water', r'water|sewer|wastewater|aquifer|well|gallon|\bMGD\b'),
    ('energy', r'energy|electric|power|renewab|\bPUE\b|carbon|emission'),
    ('noise', r'noise|decibel|\bdBA?\b|sound'),
    ('land or buffer', r'buffer|setback|landscap|screening|berm|fenc|open space|land preserv'),
    ('jobs', r'\bjobs?\b|employ|workforce|wage'),
    ('investment', r'investment|capital expend|construction cost'),
]

STATE_TRIGGERS = [
    ('force majeure', r'force majeure|pandemic|natural disaster|act of god'),
    ('litigation', r'litigat|lawsuit|legal challenge|appeal'),
    ('non-appropriation', r'non.appropriat|fail.{0,25}appropriat|budget.{0,20}fund'),
    ('development pause', r'pause|suspend.{0,25}(develop|construct)|delay.{0,25}(develop|construct)|cease.{0,25}develop'),
    ('shortage', r'shortage|insufficient.{0,25}(water|power|supply)|scarcity'),
    ('regulatory change', r'change.{0,30}(law|regulat|ordinance)|new.{0,20}(law|regulat)|amend.{0,20}(law|regulat)'),
]

def main() -> None:
    if not CLAUSES.exists() or not MONEY.exists():
        raise SystemExit('Wait for E: clauses_v1.1.csv and money_terms.csv are required.')
    TABLES.mkdir(exist_ok=True)
    d = pd.read_csv(CLAUSES, dtype=str, keep_default_na=False)
    m = pd.read_csv(MONEY, dtype=str, keep_default_na=False)
    secondary = pd.read_csv(SECONDARY, dtype=str, keep_default_na=False)
    registry = pd.read_csv(REGISTRY, dtype=str, keep_default_na=False)
    assert d.stmt_id.is_unique
    assert set(d.project_id) == set(TYPE), set(d.project_id) ^ set(TYPE)
    assert set(d.project_id).issubset(set(registry.project_id) | {'stlouis_ord'})
    d['instrument_type'] = d.project_id.map(TYPE)
    mapping = pd.DataFrame([{'project_id': p, 'instrument_type': t} for p, t in TYPE.items()])
    mapping = mapping.merge(registry[['project_id', 'instrument']], on='project_id', how='left')
    mapping.loc[mapping.project_id == 'stlouis_ord', 'instrument'] = 'Ordinance 70497 (coded subset)'
    save(mapping, 'f1_instrument_mapping.csv')

    # F1: shares are within the instrument column; each row is a coded clause.
    f1 = pd.crosstab(d.top_level, d.instrument_type).stack().rename('rows').reset_index()
    f1['share_within_top_level'] = f1.rows / f1.groupby('top_level').rows.transform('sum')
    f1['share_within_instrument'] = f1.rows / f1.groupby('instrument_type').rows.transform('sum')
    save(f1, 'f1_composition.csv')

    # F2: document and class denominators are coded rows, not projects.
    d['verification_none'] = d.verification.eq('none_stated')
    f2_doc = d.groupby('project_id', as_index=False).agg(rows=('stmt_id', 'size'), none_stated=('verification_none', 'sum'))
    f2_doc['share_none_stated'] = f2_doc.none_stated / f2_doc.rows
    save(f2_doc, 'f2_verification_by_document.csv')
    f2_class = d.groupby('top_level', as_index=False).agg(rows=('stmt_id', 'size'), none_stated=('verification_none', 'sum'))
    f2_class['share_none_stated'] = f2_class.none_stated / f2_class.rows
    save(f2_class, 'f2_verification_by_top_level.csv')
    verified = d[~d.verification_none].copy()
    save(verified[['project_id', 'stmt_id', 'top_level', 'verification', 'payer', 't_frequency', 'locator', 'statement_text']], 'f2_verified_rows.csv')

    # F3: multi-label rung presence; underlying coded rows remain inspectable.
    consequence = d[d.top_level.eq('consequence')].copy()
    consequence[['rungs', 'rung_evidence']] = consequence.apply(lambda x: pd.Series(remedy_rungs(x)), axis=1)
    save(consequence[['project_id', 'stmt_id', 'locator', 'remedy', 'aim', 'rungs', 'rung_evidence', 'statement_text']], 'f3_consequence_rows.csv')
    rung_names = ['none or disclaimed'] + [x[0] for x in RUNG_RULES]
    presence = []
    for project in sorted(d.project_id.unique()):
        subset = consequence[consequence.project_id.eq(project)]
        for rung in rung_names:
            mask = subset.rungs.str.split('; ').map(lambda xs: rung in xs).astype(bool)
            matching = subset.loc[mask]
            presence.append({'project_id': project, 'rung': rung, 'present': bool(len(matching)), 'rows': len(matching), 'stmt_ids': joined_ids(matching.stmt_id)})
    save(pd.DataFrame(presence), 'f3_enforcement_rungs_by_document.csv')
    wide = pd.DataFrame(presence).pivot(index='project_id', columns='rung', values='present').reset_index()
    wide.columns.name = None
    save(wide, 'f3_enforcement_rungs_wide.csv')

    # F4: retain the raw quantity expression; exclude formula/range entries from numeric summaries.
    if 'q_value_num' not in m:
        raise ValueError('money_terms.csv must contain q_value_num')
    cols = ['stmt_id', 'q_value', 'q_unit', 'top_level', 'payment_subclass', 'statement_text', 'locator', 'remedy']
    m = m.merge(d[cols], on='stmt_id', how='left', validate='one_to_one', suffixes=('', '_clause'))
    for c in ('top_level', 'payment_subclass', 'statement_text', 'locator', 'remedy', 'q_value'):
        if c not in m and c + '_clause' in m:
            m[c] = m[c + '_clause']
        elif c + '_clause' in m:
            m[c] = m[c].where(filled(m[c]).ne(''), m[c + '_clause'])
    m[['trigger_type', 'trigger_matches', 'trigger_evidence']] = m.apply(lambda x: pd.Series(trigger_class(x)), axis=1)
    m['q_value_num_parsed'] = pd.to_numeric(m.q_value_num, errors='coerce')
    save(m.drop(columns=['q_value_num_parsed']), 'f4_money_terms_with_triggers.csv')
    assert set(secondary.stmt_id).issubset(set(m.stmt_id))
    save(secondary, 'f4_secondary_usd_amounts.csv')
    payments = m[m.top_level.eq('payment')].copy()
    f4 = payments.groupby(['trigger_type', 'q_denominator'], dropna=False).agg(
        terms=('stmt_id', 'size'), numeric_terms=('q_value_num_parsed', 'count'),
        numeric_min=('q_value_num_parsed', 'min'), numeric_max=('q_value_num_parsed', 'max'),
        stmt_ids=('stmt_id', joined_ids)).reset_index()
    save(f4, 'f4_payment_trigger_by_denominator.csv')
    save(payments[filled(payments.q_cap).ne('')][['project_id', 'stmt_id', 'q_value', 'q_value_num', 'q_denominator', 'q_cap', 'trigger_type', 'statement_text']], 'f4_payment_caps.csv')
    save(m[~m.top_level.eq('payment')][['project_id', 'stmt_id', 'top_level', 'q_value', 'q_value_num', 'q_denominator', 'q_cap', 'statement_text']], 'f4_nonpayment_usd.csv')

    # F5: base obligation is explicit alternative_of, with parent as fallback only.
    inlieu = d[d.payment_subclass.eq('in_lieu')].copy()
    byid = d.set_index('stmt_id')
    def base(row):
        target = row.alternative_of or row.parent_stmt_id
        return target if target in byid.index else ''
    inlieu['base_stmt_id'] = inlieu.apply(base, axis=1)
    inlieu['base_standard'] = inlieu.base_stmt_id.map(byid.statement_text).fillna('')
    inlieu['base_top_level'] = inlieu.base_stmt_id.map(byid.top_level).fillna('')
    # These prices are in separate definition rows that explicitly reference
    # the alternative, not in the alternative's own quantity field. Inspect
    # candidate incoming links and adjudicate the price-definition wording.
    price_sources = {'lancaster-026': 'lancaster-032', 'lancaster-028': 'lancaster-033'}
    for alt_id, price_id in price_sources.items():
        assert byid.loc[price_id, 'cross_reference_stmt_id'] == alt_id
        assert byid.loc[price_id, 'q_unit'] == 'USD'
        assert 'Required Clean Energy Payment' in byid.loc[price_id, 'statement_text']
    value2 = {}
    for path in (ROOT / 'extract_v1.1').glob('*.jsonl'):
        if path.name.count('.') != 1:
            continue
        for line in path.read_text(encoding='utf-8').splitlines():
            if '"stmt_id": "lancaster-03' in line:
                item = json.loads(line)
                value2[item['stmt_id']] = (item.get('quantity') or {}).get('value2')
    assert value2.get('lancaster-032') == '5000000' and value2.get('lancaster-033') == '10000000'
    inlieu['price_stmt_ids'] = inlieu.stmt_id.map(price_sources).fillna('')
    inlieu['price_raw_text'] = inlieu.price_stmt_ids.map(byid.statement_text).fillna('')
    inlieu['price_LPE_USD'] = inlieu.price_stmt_ids.map(byid.q_value).fillna('')
    inlieu['price_LPW_USD'] = inlieu.price_stmt_ids.map(value2).fillna('')
    inlieu['priced_standard_alternative'] = inlieu.base_top_level.eq('standard') & inlieu.price_stmt_ids.ne('')
    inlieu['review_status'] = inlieu.priced_standard_alternative.map({True: 'priced standard alternative', False: 'nonmonetary or base unresolved; review'})
    save(inlieu[['project_id', 'stmt_id', 'locator', 'alternative_of', 'parent_stmt_id', 'base_stmt_id', 'base_top_level', 'base_standard', 'priced_standard_alternative', 'review_status', 'q_value', 'q_value_num', 'q_unit', 'q_denominator', 'price_stmt_ids', 'price_LPE_USD', 'price_LPW_USD', 'price_raw_text', 'statement_text']], 'f5_in_lieu_paths.csv')
    price_table = []
    for row in inlieu[inlieu.priced_standard_alternative].itertuples(index=False):
        for campus, amount in (('LPE', row.price_LPE_USD), ('LPW', row.price_LPW_USD)):
            price_table.append({'project_id': row.project_id, 'alternative_stmt_id': row.stmt_id, 'base_standard_stmt_id': row.base_stmt_id,
                                'price_definition_stmt_id': row.price_stmt_ids, 'campus': campus, 'price_USD_per_building': amount,
                                'alternative_threshold': row.q_value + ' ' + row.q_unit, 'price_quote': row.price_raw_text})
    save(pd.DataFrame(price_table), 'f5_priced_standard_alternatives.csv')

    # F6: coded control is a model tag. Discretion candidates require actor review.
    for field in ('control_locus', 'obligor_canon'):
        tab = pd.crosstab(d.top_level, d[field]).stack().rename('rows').reset_index()
        save(tab, f'f6_top_level_by_{field}.csv')
    # 2026-09-23 correction: the v1.1 screen looked at payment rows only and missed allocation clauses coded as
    # governance (pima_blue-019, -028). Governance rows about community money are now screened too.
    choice_pattern = r'sole discretion|\bselect\b|\bdetermin(?:e|es|ed|ation)\b|\ballocat(?:e|es|ed|ion)\b|\bdistribut(?:e|es|ed|ion|ions)\b'
    money_words = r'communit|donat|foundation|benefit|fund|distribution|payment'
    text_all = d.aim + ' ' + d.execution_constraint + ' ' + d.statement_text
    candidate = d[text_all.str.contains(choice_pattern, case=False, regex=True)
                  & (d.top_level.eq('payment') | (d.top_level.eq('governance_scope') & text_all.str.contains(money_words, case=False, regex=True)))].copy()
    def actor_review(row):
        s = ' '.join([row.aim, row.execution_constraint, row.statement_text])
        dev = bool(re.search(r'(developer|company|owner|tenant|CDP).{0,90}(sole discretion|select|determin|allocat)', s, re.I))
        city = bool(re.search(r'(city|village|township|county).{0,90}(sole discretion|select|determin|allocat)', s, re.I))
        return 'developer/tenant evidence; review' if dev and not city else 'city evidence; likely false positive' if city and not dev else 'mixed or unclear; review'
    candidate['actor_review'] = candidate.apply(actor_review, axis=1)
    # Reviewed against the full quoted sentence, not against the verb alone.
    discretion_verdict = {
        'beaverdam-038': 'City decides whether to prepay',
        'beaverdam-248': 'joint-and-several allocation among owners is mandatory',
        'cedar_google-080': 'court determines debt validity',
        'cedar_google-227': 'court proceeding determines relief; Company bears its own costs',
        'deforest-001': 'Village determines approval costs',
        'deforest-021': 'Village determines reimbursement',
        'deforest-028': 'PSCW determines electric cost treatment',
        'deforest-032': 'baseline condition testing, not allocation choice',
        'deforest-044': 'Village determines fund use',
        'desoto-031': 'funding schedule is determined jointly',
        'desoto-050': 'developer elects regulatory changes, not payment allocation',
        'desoto-069': 'applicable law determines tax due date',
        'desoto-143': 'school district determines levy',
        'desoto-156': 'developer can determine substantial completion timing, not allocation',
        'festus-008': 'developer determines construction timing with City assent',
        'festus-023': 'City has sole discretion over community payment use',
        'festus-040': 'mutual consultants determine supply adequacy',
        'festus-070': 'City determines whether application deviates',
        'festus-113': 'excludes charge categories, no allocation choice',
        'liberty-013': 'City approves substitute nonprofit in its sole discretion',
        'loudoun_crossmill-043': 'Zoning Administrator determines screening impact',
        'pima_blue-023': 'initiatives identified in collaboration with County',
        'piqua-025': 'County Auditor determines building square footage',
        'piqua-042': 'Company elects regulatory changes, not payment allocation',
        # added 2026-09-23 after the governance rows were screened
        'pima_blue-019': 'DEVELOPER ALLOCATES: distribution decisions at Beale sole discretion',
        'pima_blue-021': 'DEVELOPER ALLOCATES: Beale determines the mechanism to distribute the Initial Donation',
        'pima_blue-028': 'DEVELOPER ALLOCATES: Beale selects or declines projects for Subsequent Donations at its sole discretion',
        'middlesex-015': 'Township controls and allocates the payment in its sole discretion, free of CDP direction',
        'frederick-057': 'County may reallocate Community Benefit funds at its sole discretion',
    }
    developer_allocates = {'pima_blue-019', 'pima_blue-021', 'pima_blue-028'}
    # rows not individually reviewed keep their rule-based control_locus as the verdict, flagged as such
    candidate['reviewed_allocation_verdict'] = candidate.stmt_id.map(discretion_verdict).fillna('not individually reviewed; control_locus = ' + candidate.control_locus)
    candidate['developer_unilateral_allocation'] = candidate.stmt_id.isin(developer_allocates)
    assert developer_allocates <= set(candidate.stmt_id)
    save(candidate[['project_id', 'stmt_id', 'obligor_canon', 'control_locus', 'actor_review', 'aim', 'execution_constraint', 'statement_text']], 'f6_payment_discretion_candidates.csv')
    save(candidate[['project_id', 'stmt_id', 'developer_unilateral_allocation', 'reviewed_allocation_verdict', 'statement_text']], 'f6_payment_discretion_review.csv')
    save(candidate[candidate.developer_unilateral_allocation][['project_id', 'stmt_id', 'reviewed_allocation_verdict', 'statement_text']], 'f6_developer_allocation.csv')

    # F7: links are explicit ID edges, never quote/document similarity.
    relation_cols = [c for c in ('parent_stmt_id', 'alternative_of', 'cross_reference_stmt_id') if c in d]
    edges = set()
    for row in d.itertuples(index=False):
        for field in relation_cols:
            target = getattr(row, field)
            if target and target in byid.index:
                edges.add((row.stmt_id, target))
    standards = d[d.top_level.eq('standard')].copy()
    def standard_links(row, category):
        ids = set(d[d.payment_subclass.eq('in_lieu')].stmt_id) if category == 'in_lieu' else set(d[d.top_level.eq('verification')].stmt_id)
        return '; '.join(sorted(other for a, b in edges for other in ([a] if b == row.stmt_id and a in ids else [b] if a == row.stmt_id and b in ids else [])))
    standards['all_subjects'] = standards.statement_text.map(lambda s: '; '.join(find_all(s, SUBJECTS)) or 'other')
    standards['subject'] = standards.all_subjects.str.split('; ').str[0]
    standards['linked_in_lieu_ids'] = standards.apply(lambda r: standard_links(r, 'in_lieu'), axis=1)
    standards['linked_verification_ids'] = standards.apply(lambda r: standard_links(r, 'verification'), axis=1)
    standards['has_linked_in_lieu'] = standards.linked_in_lieu_ids.ne('')
    standards['has_linked_verification'] = standards.linked_verification_ids.ne('')
    standards['linked_priced_in_lieu_ids'] = standards.linked_in_lieu_ids.map(lambda s: '; '.join(x for x in s.split('; ') if x in set(inlieu[inlieu.priced_standard_alternative].stmt_id)))
    standards['has_linked_priced_in_lieu'] = standards.linked_priced_in_lieu_ids.ne('')
    save(standards[['project_id', 'stmt_id', 'locator', 'subject', 'all_subjects', 'q_status', 'q_value', 'q_value_num', 'q_unit', 'q_denominator', 'has_linked_in_lieu', 'linked_in_lieu_ids', 'has_linked_priced_in_lieu', 'linked_priced_in_lieu_ids', 'has_linked_verification', 'linked_verification_ids', 'statement_text']], 'f7_standards_inventory.csv')
    save(standards.groupby('subject', as_index=False).agg(rows=('stmt_id', 'size'), linked_in_lieu=('has_linked_in_lieu', 'sum'), linked_verification=('has_linked_verification', 'sum')), 'f7_standards_by_subject.csv')

    # F8: preserve all matched states, then assign one precedence label for tabulation.
    contingent = d[d.role_L1.eq('R7_contingent_adaptation')].copy()
    def state(row):
        text = ' '.join(str(row.get(c, '') or '') for c in ('statement_text', 'activation_condition', 'exception'))
        matches = find_all(text, STATE_TRIGGERS)
        return pd.Series([matches[0] if matches else 'other', '; '.join(matches)])
    contingent[['trigger_type', 'all_trigger_matches']] = contingent.apply(state, axis=1)
    save(contingent[['project_id', 'stmt_id', 'adaptation_subtype', 'trigger_type', 'all_trigger_matches', 'activation_condition', 'statement_text']], 'f8_contingent_rows.csv')
    save(pd.crosstab(contingent.adaptation_subtype, contingent.trigger_type).stack().rename('rows').reset_index(), 'f8_subtype_by_trigger.csv')

    # F9 was computed offline on unchanged source quotes; check alignment and
    # publish its full row-level evidence with the descriptive tables.
    clusters = json.loads((F9 / 'f9_clusters.json').read_text(encoding='utf-8'))
    assignments = pd.read_csv(F9 / 'f9_assignments.csv', dtype=str, keep_default_na=False)
    assert assignments.stmt_id.is_unique
    # F9 was run before Port Washington was coded; it covers the first 19 documents only.
    assert set(assignments.stmt_id) <= set(d.stmt_id)
    f9_missing = sorted(set(d.stmt_id) - set(assignments.stmt_id))
    assert {s.rsplit('-', 1)[0] for s in f9_missing} <= {'port_washington'}, 'F9 missing rows outside Port Washington'
    assert assignments.set_index('stmt_id').role_L1.equals(d.set_index('stmt_id').loc[assignments.stmt_id, 'role_L1'])
    shutil.copyfile(F9 / 'f9_clusters.csv', TABLES / 'f9_clusters.csv')
    save(assignments, 'f9_assignments.csv')
    central = []
    for cluster in clusters:
        for rank, item in enumerate(cluster['central_statements'], 1):
            central.append({'cluster': cluster['cluster'], 'central_rank': rank, **item})
    save(pd.DataFrame(central), 'f9_central_statements.csv')
    metadata = json.loads((F9 / 'f9_metadata.json').read_text(encoding='utf-8'))
    assert metadata['n_rows'] == len(assignments)
    assert metadata['original_ordered_text_sha256'] == metadata['final_ordered_text_sha256']
    shutil.copyfile(F9 / 'f9_metadata.json', TABLES / 'f9_metadata.json')

    # Short, auditable interpretation. F9 is inserted by the separate cluster pass.
    top_ver = f2_class.sort_values('share_none_stated', ascending=False)
    trigger_counts = payments.trigger_type.value_counts()
    subject_counts = standards.subject.value_counts()
    f1_share = f1.set_index(['top_level', 'instrument_type']).share_within_instrument
    lines = [
        '# Descriptive analysis of cleaned clause dataset', '',
        f'This is a descriptive view of {len(d):,} coded statements from {d.project_id.nunique()} documents, coded by one coder. Counts and shares describe these documents and coding choices; they are not population estimates or causal evidence. Some source documents are drafts, proposals, or mixed instruments.', '',
        '## F1. Composition by document type', '',
        f"Standard rows make up {f1_share['standard', 'CBA']:.1%} of CBA coded rows and {f1_share['standard', 'development agreement']:.1%} of development-agreement rows in this sample; governance/scope rows are {f1_share['governance_scope', 'CBA']:.1%} and {f1_share['governance_scope', 'development agreement']:.1%}, respectively. [Composition](analysis_tables/f1_composition.csv) gives counts, row-normalised shares, and within-instrument shares. The [mapping](analysis_tables/f1_instrument_mapping.csv) records each bin: Frederick's rejected DRRA remains a development agreement by instrument title; St. Louis's term-sheet file also includes permit conditions; Cedar QTS is a resolution approving a restatement. These mixed statuses and document lengths limit direct comparison.", '',
        '## F2. Verification gap', '',
        f'{int(d.verification_none.sum()):,} of {len(d):,} rows have `verification = none_stated`. The highest no-verification share among top levels is {top_ver.iloc[0].top_level} ({top_ver.iloc[0].none_stated}/{top_ver.iloc[0].rows}). [Class](analysis_tables/f2_verification_by_top_level.csv) and [document](analysis_tables/f2_verification_by_document.csv) tables give denominators. [All explicitly checked rows](analysis_tables/f2_verified_rows.csv) retain mechanism, payer, and frequency. A coded absence means this clause does not state a mechanism; it does not establish that no monitoring occurs elsewhere.', '',
        '## F3. Enforcement spectrum', '',
        '[One-row-per-document rung presence](analysis_tables/f3_enforcement_rungs_wide.csv) is multi-label; [counts and statement IDs](analysis_tables/f3_enforcement_rungs_by_document.csv) and [row evidence](analysis_tables/f3_consequence_rows.csv) distinguish explicit disclaimers from no remedy stated. A mediation rung means that a step appears, not that all remedies in the document stop at mediation. An escrow or guarantee may secure performance or payment without being a breach sanction. Cure plus termination is credited only when both occur in a row; separate linked clauses may be undercounted.', '',
        '## F4. Payment triggers and structure', '',
        f'The money table contains {len(m)} stated USD terms, of which {len(payments)} are coded as payments; other USD terms are listed [separately](analysis_tables/f4_nonpayment_usd.csv). A [secondary-amount supplement](analysis_tables/f4_secondary_usd_amounts.csv) preserves {len(secondary)} additional USD values, including alternate campus prices, instalment balances, rates, and illustrations; they are not added to primary amounts. Among payment terms, the most common precedence trigger is {trigger_counts.index[0]} ({trigger_counts.iloc[0]} rows). Here `unconditional` means no coded event, not a legal conclusion that payment has no condition. [Trigger by denominator](analysis_tables/f4_payment_trigger_by_denominator.csv) reports counts and numeric minimum/maximum, without adding yearly, event, and total amounts or folding caps into amounts. [Raw values, all matched triggers, and evidence source](analysis_tables/f4_money_terms_with_triggers.csv) and [caps](analysis_tables/f4_payment_caps.csv) support review. Formula and range values remain unparsed.', '',
        '## F5. In-lieu paths', '',
        f"There are {len(inlieu)} rows coded `in_lieu` after the 23 September audit and the 24 September human review (was 52; the rule had tagged every alternative path as a payment). {int(inlieu.priced_standard_alternative.sum())} are the Lancaster clean-energy alternatives with explicit price-definition links: 80% clean energy (`lancaster-026`) with a Degree 1 payment of $2.5m (LPE) or $5m (LPW), and 60% (`lancaster-028`) with $5m (LPE) or $10m (LPW). Whether the LPE amount is per building or per campus is not settled by the text. The third is `frederick-066`: the Owner pays the County's estimated cost of right-of-way and infrastructure (right-of-way part capped at $2m) instead of building it. The fourth is `frederick-041` (human decision, 24 September): if the RC MOU fails, the Owner may pay the County $10m instead of building up to $10m of recreation improvements (in-kind commitment `frederick-040`). The other 48 former rows were relabelled standard, governance, consequence, verification or transfer; each verdict and reason is in `label_overrides_v1.csv`. [All paths](analysis_tables/f5_in_lieu_paths.csv) retain base, price-source ID, and full price quote; [the four campus-specific prices](analysis_tables/f5_priced_standard_alternatives.csv) are separate from the $10m letter of credit securing the fund.", '',
        '## F6. Who controls what', '',
        f"`control_locus` now answers one question: who can change this number in the next contract? `negotiated` (a bilateral term; {int(d.control_locus.eq('negotiated').sum())} rows), `city` (the city's own code, or a choice the agreement leaves to the city; {int(d.control_locus.eq('city').sum())}), `developer` (a choice left to the developer; {int(d.control_locus.eq('developer').sum())}), `fixed_external` (statute, regulator, utility or third party; {int(d.control_locus.eq('fixed_external').sum())}). A developer duty written as `shall` is negotiated, not city: the city proposes it but cannot set it alone. See [control-locus](analysis_tables/f6_top_level_by_control_locus.csv) and [obligor](analysis_tables/f6_top_level_by_obligor_canon.csv) counts. **Correction (23 September):** the v1.1 text said no developer allocation discretion exists. That was wrong: the screen looked only at payment rows. Screening governance rows about community money too ({len(candidate)} [candidates](analysis_tables/f6_payment_discretion_review.csv)) finds {int(candidate.developer_unilateral_allocation.sum())} [rows](analysis_tables/f6_developer_allocation.csv) in Pima County where the developer allocates: pima_blue-019 (distribution decisions at Beale's sole discretion), pima_blue-021 (Beale determines how to distribute the Initial Donation) and pima_blue-028 (Beale selects projects for Subsequent Donations). The opposite case also exists: festus-023, middlesex-015 and frederick-057 leave use or reallocation to the local government.", '',
        '## F7. Standards inventory', '',
        f"There are {len(standards)} standard rows; {subject_counts.iloc[0]} fall in keyword subject `{subject_counts.index[0]}`. [The inventory](analysis_tables/f7_standards_inventory.csv) retains all matched subjects, a primary subject, quantity/unit/denominator, and explicit links to in-lieu, priced in-lieu, or verification rows. [Subject totals](analysis_tables/f7_standards_by_subject.csv) use the primary subject only. Links require a `parent_stmt_id`, `alternative_of`, or `cross_reference_stmt_id` edge; shared documents or quote language alone do not count.", '',
        '## F8. Conditions and state transitions', '',
        f'{len(contingent)} R7 rows are cross-tabulated by adaptation subtype and a single precedence trigger in [the table](analysis_tables/f8_subtype_by_trigger.csv). [The row inventory](analysis_tables/f8_contingent_rows.csv) retains all matched triggers, so a clause about litigation and a construction pause does not lose either signal. “Other” also includes clauses without one of the six named trigger phrases.', '',
        '## F9. Codebook validity check', '',
        f"The offline `{metadata['model']}` snapshot `{metadata['cached_snapshot_id']}` (KMeans k={metadata['kmeans']['k']}, seed={metadata['kmeans']['random_state']}) grouped all {len(assignments)} unchanged quotes of the 19 documents coded before Port Washington; its {len(f9_missing)} rows are not yet clustered. None exceeded the encoder's {metadata['max_seq_length_tokens']}-token limit (longest input: {metadata['maximum_input_tokens']} tokens). {sum(bool(c['mixed_role_flag']) for c in clusters)} of {len(clusters)} clusters have no role above 60%; {sum(bool(c['role_fit_dominated_flag']) for c in clusters)} are dominated by role-fit uncertainty flags. Mixed semantic clusters are prompts for manual review, not proof of miscoding or a missing role. [Cluster distributions](analysis_tables/f9_clusters.csv), [three central full-text statements per cluster](analysis_tables/f9_central_statements.csv), [row assignments](analysis_tables/f9_assignments.csv), and [model metadata](analysis_tables/f9_metadata.json) make the check inspectable.", '',
        '## Implications for the model', '',
        'Most numbers in these agreements are negotiated, so a city "choice" in the model is a proposal the developer must accept. Who allocates community money differs by document: the local government in Festus, Middlesex, Frederick and Cedar Rapids (Google), the developer in Pima County. The model should therefore treat the allocation of transfers as the city\'s variable only where the agreement gives it to the city. The candidate decision variables and their model symbols are in `decision_variables_v1.csv`. Payment rules depend on heterogeneous event signals and denominators, so the model should keep amount, trigger, and cap separate. Verification should be represented as a stated information mechanism, with consequence as a separate contingent rule. Standards span several subjects and measured units. Lancaster supplies a source-linked discrete clean-energy menu (100% standard; 80% or 60% with campus-specific payment), while the other coded standards do not establish a comparable priced menu and should not automatically be treated as a continuous choice level.', ''
    ]
    (ROOT / 'analysis_v1.1.md').write_text('\n'.join(lines), encoding='utf-8')
    print(f'Wrote F1-F8 analysis for {len(d)} rows; {len(m)} stated USD terms')

if __name__ == '__main__':
    main()
