"""Build decision_variables_v1.csv: one row per candidate city decision variable, read off clauses_v1.1.csv.

Each variable is a transparent selector (clause class + keyword pattern + optional unit filter) over coded rows;
the member rows are written to analysis_tables/decision_variable_rows_v1.csv so every assignment can be checked.
Linked verification / consequence rows need an explicit ID edge (parent_stmt_id, alternative_of or
cross_reference_stmt_id, either direction) to a member row; a shared document or shared wording does not count.
control summarises control_locus (map_pass rule v2: "who can change this number in the next contract?").
Keyword selectors over-include and under-include; counts are a map for the model, not measurements.
Single-row selector misfires are removed through the dv_exclude column of label_overrides_v1.csv, not by editing patterns.
Usage: python build_decision_variables.py [--clauses clauses_v1.1.csv] [--output decision_variables_v1.csv]
"""
import argparse
from pathlib import Path
import pandas as pd

base = Path(__file__).resolve().parent
ap = argparse.ArgumentParser()
ap.add_argument('--clauses', type=Path, default=base / 'clauses_v1.1.csv')
ap.add_argument('--output', type=Path, default=base / 'decision_variables_v1.csv')
ap.add_argument('--rows-output', type=Path, default=base / 'analysis_tables' / 'decision_variable_rows_v1.csv')
args = ap.parse_args()

d = pd.read_csv(args.clauses, dtype=str, keep_default_na=False)
d['q_num'] = pd.to_numeric(d.q_value_num, errors='coerce')
d['txt'] = d.aim + ' || ' + d.object_direct + ' || ' + d.statement_text
ov = pd.read_csv(base / 'label_overrides_v1.csv', dtype=str, keep_default_na=False, encoding='utf-8-sig')
EXCLUDE = {(v.strip(), sid) for sid, cell in zip(ov.stmt_id, ov.get('dv_exclude', [])) for v in cell.split(';') if v.strip()}

CITY_SIDE = ['city', 'both']
DEV_SIDE = ['developer', 'tenant', 'both']

# (id, name, classes, pattern, units or None, extra filter or None, model symbol, in small model, note)
V = [
    # standards: what the developer must achieve -> the mitigation level m
    ('DV01', 'Water use cap or water-source requirement', ['standard'],
     r'\bwater\b(?!\s*(?:main|line|servic|system improvement))|gallons|\bMGD\b|potable|reclaimed|gray ?water|evaporative', None, None,
     'm', 'yes', 'one dimension of the mitigation level m; the small model collapses all standards into one index'),
    ('DV02', 'Noise limit', ['standard'], r'\bnoise\b|\bsound\b|\bdB\b|decibel|\bLEQ\b', None, None,
     'm', 'yes', 'one dimension of m'),
    ('DV03', 'Cooling technology requirement', ['standard'],
     r'cooling (?:system|technolog|tower|equipment)|chiller|closed[- ]loop|air[- ]cool|water-based cooling|evaporative', None, None,
     'm', 'yes', 'one dimension of m; a technology choice, so a discrete level'),
    ('DV04', 'Clean or renewable energy share', ['standard', 'payment'],
     r'clean energy|renewable|carbon[- ]free|(?-i:\bRECs?\b)', None, lambda x: x.top_level.eq('standard') | x.payment_subclass.eq('in_lieu'),
     'm', 'yes', 'one dimension of m; Lancaster also prices the shortfall (DV12)'),
    ('DV05', 'Backup generator type, emissions and run hours', ['standard'], r'generator|\bTier 4\b|emission|diesel', None, None,
     'm', 'yes', 'one dimension of m'),
    ('DV06', 'Buffer, setback, screening, landscaping, height, lighting', ['standard'],
     r'setback|buffer|screen|berm|landscap|fenc|\btrees?\b|height|lighting|reforest', None, None,
     'm', 'yes', 'one dimension of m (visual and land-use harm)'),
    ('DV07', 'Local hiring, jobs and wage commitments', ['standard', 'payment', 'verification'],
     r'\bjobs?\b|\bemployment|\bemployees?\b|\bhire\b|hiring|workforce|\bwages?\b|apprentic|\bFTE', None, None,
     'not in small model yet (b_g, a jobs benefit)', 'no', 'a benefit rather than harm mitigation; would add a second benefit term to U_g'),
    ('DV08', 'Minimum investment or build-out commitment', ['standard'],
     r'minimum investment|capital investment|invest(?:ed|ment) of|minimum (?:assessed|taxable) value|commence construction|substantial(?:ly)? complet', None, None,
     'not in small model yet (project size, fixed)', 'no', 'project size is given in the small model; needed for the phase extension'),
    # payments: money the developer pays
    ('DV09', 'Community fund payment: lump sum or instalments', ['payment'],
     r'communit|donat|foundation|nonprofit|non-profit|school|park|library|scholarship|benefit fund|betterment|grant program',
     ['USD'], lambda x: ~x.q_denominator.isin(['per_year']),
     'sum_g n_g t_g', 'yes', 'total cash to residents; t_g is its split by group'),
    ('DV10', 'Recurring annual community payment', ['payment'],
     r'annual|per year|each year|every year|yearly', ['USD'], lambda x: x.q_denominator.eq('per_year') | x.t_frequency.eq('annual'),
     'sum_g n_g t_g', 'yes', 'same object as DV09 in a static model; timing matters only once the model is dynamic'),
    ('DV11', 'Payment base: rate per MW, per square foot or per building', ['payment'],
     r'.', None, lambda x: x.q_denominator.isin(['per_MW', 'per_sqft', 'per_building']) & x.q_unit.eq('USD'),
     'not in small model yet (rate per unit of size)', 'no', 'makes transfers scale with project size, which the small model fixes'),
    ('DV12', 'Price for falling short of a standard (in-lieu payment)', ['payment'],
     r'.', None, lambda x: x.payment_subclass.eq('in_lieu'),
     'not in small model yet (p, price on shortfall)', 'no', 'a price on mitigation below the standard; menus are outside the small model'),
    ('DV13', 'Who allocates the community money', ['governance_scope', 'payment'],
     r'discretion|allocat|distribut|\bselect|committee|advisory board|grant ?making|\bRFP\b|use of (?:the )?(?:fund|payment)|used (?:for|to)',
     None, lambda x: x.txt.str.contains(r'communit|donat|foundation|benefit|distribution', case=False, regex=True),
     'who chooses t_g', 'partly', 'the small model lets the city choose t_g; in pima_blue the developer chooses (pima_blue-019, -028)'),
    ('DV14', 'Tax abatement, TIF share or rebate given by the city', ['payment', 'governance_scope'],
     r'abat|exempt|\bTIF\b|tax increment|available increment|rebate|\bMRO\b|\bIRBs?\b', None, lambda x: x.obligor_canon.isin(CITY_SIDE),
     'not in small model yet (s, a subsidy that would raise K)', 'no', 'K is given in the small model; incentives would make K partly a city choice'),
    ('DV15', 'Payment in lieu of taxes, fees and fiscal cost sharing', ['payment'],
     r'in lieu of tax|\bPILOT\b|payment for municipal services|impact fee|connection fee|reimburse|cost[- ]shar|\bfees?\b',
     None, lambda x: x.obligor_canon.isin(DEV_SIDE) & ~x.payment_subclass.eq('in_lieu'),
     'not in small model yet (F, fiscal payment)', 'no', 'money to the city budget, not to a resident group; could enter as a group-neutral transfer'),
    ('DV16', 'Payment trigger: construction start, occupancy, operation or phase', ['payment'],
     r'certificate of occupancy|commence(?:ment)? of (?:construction|operation)|construction financing|\bphases?\b|substantial completion|operations? (?:date|commence)|occupancy',
     None, None, 'not in small model yet (phase count)', 'no', 'model step 2: payments conditional on completed phases'),
    # verification: how anyone finds out
    ('DV17', 'Reporting duty: content and frequency', ['verification'], r'report|certif|affidavit|disclos|accounting|records', None, None,
     'not in small model yet (pi, detection probability)', 'no', 'the small model assumes every promise is kept'),
    ('DV18', 'Inspection, testing or audit right; who checks', ['verification'],
     r'inspect|\btest|audit|monitor|measure|independent|engineer|consultant', None, None,
     'not in small model yet (pi, detection probability)', 'no', 'who checks, and who pays for the check'),
    # consequences: what follows a verified breach
    ('DV19', 'Security: letter of credit, bond, escrow or guarantee', ['consequence'],
     r'letter of credit|\bbond\b|escrow|guarant|security|surety|deposit|holdback', None, None,
     'not in small model yet (S, security deposit)', 'no', 'model step 2: a deposit kept by the city if phases are not completed'),
    ('DV20', 'Cure period before remedies', ['consequence'], r'\bcure\b|days after (?:written )?notice|notice of default', None, None,
     'not in small model yet (cure period)', 'no', 'timing of enforcement'),
    ('DV21', 'Clawback, liquidated damages or penalty amount', ['consequence', 'payment'],
     r'claw ?back|recapture|repay|liquidated damages|penalt|forfeit', None, lambda x: x.top_level.eq('consequence') | x.role_L1.str.startswith('R6'),
     'not in small model yet (e, penalty)', 'no', 'what a verified breach costs the developer'),
    ('DV22', 'Termination and remedy rights', ['consequence'], r'terminat|injunct|specific performance|damages|remed', None, None,
     'not in small model yet', 'no', 'the "or else" behind each standard'),
    # governance and scope
    ('DV23', 'Agreement term and duration of obligations', ['governance_scope', 'standard', 'payment'],
     r'\bterm\b|expire|expiration|duration|years? (?:after|from|following)', ['years', 'year', 'months'], None,
     'not in small model yet (horizon)', 'no', 'the small model is static'),
    ('DV24', 'Assignment, successors and change of control', ['governance_scope'], r'assign|successor|change of control|runs? with the land', None, None,
     'not in small model yet', 'no', 'who stays liable when the site is sold'),
]

nbr = {}
ids_all = set(d.stmt_id)
for c in ('parent_stmt_id', 'alternative_of', 'cross_reference_stmt_id'):
    for a, b in zip(d.stmt_id, d[c]):
        if b and b in ids_all and a != b:
            nbr.setdefault(a, set()).add(b); nbr.setdefault(b, set()).add(a)
top = dict(zip(d.stmt_id, d.top_level))


def control_summary(x):
    """Majority control_locus, plus the rows where one side alone sets the number."""
    c = x.control_locus.value_counts()
    lead = c.index[0] if c.iloc[0] / c.sum() >= 0.6 else 'mixed'
    counts = ', '.join(f'{k} {v}' for k, v in c.items())
    exc = []
    for side in ('developer', 'city'):
        ids = list(x.stmt_id[x.control_locus.eq(side)])
        if ids and side != lead:
            exc.append(f"{side}: {'; '.join(ids[:8])}{' ...' if len(ids) > 8 else ''}")
    return lead, counts, ' | '.join(exc)


def num_range(x):
    q = x[x.q_num.notna() & x.q_unit.ne('')]
    if q.empty:
        return 'no stated number'
    fmt = lambda z: f'{z:,.0f}' if abs(z) >= 100 else f'{z:g}'
    out = []
    for (u, den), g in q.groupby(['q_unit', 'q_denominator']):
        v = g.q_num
        rng = fmt(v.iloc[0]) if len(v) == 1 else f'{fmt(v.min())} to {fmt(v.max())}, median {fmt(v.median())}'
        out.append((len(g), f"{u}{'/' + den if den and den not in ('total', 'other') else ''}: {rng} (n={len(g)})"))
    out.sort(key=lambda t: -t[0])
    return '; '.join(s for _, s in out[:3])


rows, members = [], []
for vid, name, classes, pat, units, extra, sym, small, note in V:
    x = d[d.top_level.isin(classes) & d.txt.str.contains(pat, case=False, regex=True)]
    if units:
        x = x[x.q_unit.isin(units)]
    if extra is not None:
        x = x[extra(x)]
    x = x[~x.stmt_id.map(lambda i: (vid, i) in EXCLUDE)]
    ids = list(x.stmt_id)
    linked = {b for a in ids for b in nbr.get(a, ())} - set(ids)
    ver = sorted(i for i in linked if top[i] == 'verification')
    con = sorted(i for i in linked if top[i] == 'consequence')
    ctrl, ctrl_counts, ctrl_exc = control_summary(x)
    docs = x.project_id.value_counts()
    rows.append({
        'variable_id': vid, 'variable': name, 'clause_class': ' / '.join(sorted(set(x.top_level))),
        'n_rows': len(x), 'n_documents': len(docs), 'documents': '; '.join(f'{k} ({v})' for k, v in docs.sort_index().items()),
        'unit_and_range': num_range(x), 'control': ctrl, 'control_counts': ctrl_counts, 'control_exceptions': ctrl_exc,
        'n_linked_verification': len(ver), 'linked_verification_rows': '; '.join(ver),
        'n_linked_consequence': len(con), 'linked_consequence_rows': '; '.join(con),
        'model_symbol': sym, 'in_small_model': small, 'model_note': note,
        'selector': f"top_level in {classes}; pattern /{pat}/" + (f'; unit in {units}' if units else '') + ('; plus filter in script' if extra else ''),
        'example_rows': '; '.join(ids[:5]),
    })
    members += [{'variable_id': vid, 'stmt_id': i} for i in ids]

out = pd.DataFrame(rows)
# Reviewed by hand: for allocation the question is who holds the choice, and the answer differs by document.
CONTROL_REVIEWED = {'DV13': 'city or developer, by document: city in festus, middlesex, frederick, cedar_google; developer in pima_blue'}
for vid, text in CONTROL_REVIEWED.items():
    out.loc[out.variable_id.eq(vid), 'control'] = text
out.to_csv(args.output, index=False, encoding='utf-8-sig')
pd.DataFrame(members).merge(d[['stmt_id', 'project_id', 'top_level', 'payment_subclass', 'control_locus', 'q_value', 'q_unit', 'q_denominator', 'aim', 'statement_text']],
                            on='stmt_id').to_csv(args.rows_output, index=False, encoding='utf-8-sig')
print(out[['variable_id', 'n_rows', 'n_documents', 'control', 'n_linked_verification', 'n_linked_consequence', 'model_symbol']].to_string())
