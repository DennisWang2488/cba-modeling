"""Build elpaso_380.jsonl + ledger for E:\\DDid\\sources\\pdftext\\elpaso_380.txt (codebook v1.3).
Chapter 380 Economic Development Program Agreement, City of El Paso - Wurldwide LLC (Project Seafox), Dec 2023.
page = page number in elpaso_380.txt (no offset). stmt_id range elpaso-001..399.
"""
import json
import re
from pathlib import Path

OUT = Path(__file__).parent
PID = "elpaso"
rows = []
n = [0]

RAW = Path(r"E:\DDid\sources\pdftext\elpaso_380.txt").read_text(encoding="utf-8", errors="ignore")
# running footer/header block at every page break (footer line 1 is missing at p30->31)
HDR = re.compile(r"(?:380 ?Economic ?Development ?Program ?Agreement ?-* ?Page \d+[ \t]*\n)?23-478-TRAN-[^\n]*\n=====PAGE \d+=====[ \t]*\n[^\n]*egal ?Approved[^\n]*\n")
_skip = [False] * len(RAW)
for m in HDR.finditer(RAW):
    for k in range(m.start(), m.end()):
        _skip[k] = True
_sq, _map = [], []
for k, ch in enumerate(RAW):
    c = ch.lower()
    if not _skip[k] and re.match(r"[a-z0-9$%]", c):
        _sq.append(c)
        _map.append(k)
_SQ = "".join(_sq)
_PAGES = [(m.start(), int(m.group(1))) for m in re.finditer(r"=====PAGE (\d+)=====", RAW)]


def align(text):
    s = re.sub(r"[^a-z0-9$%]", "", text.lower())
    i = _SQ.find(s)
    if i < 0 or (_SQ.find(s, i + 1) >= 0 and len(s) < 60):
        return None
    a, b = _map[i], _map[i + len(s) - 1] + 1
    span = RAW[a:b]
    pg = max(p for pos, p in _PAGES if pos <= a)
    crosses = bool(re.search(r"=====PAGE \d+=====", span))
    return " ".join(span.split()), pg, crosses


def Q(status="absent", value=None, unit=None, denominator=None, cap=None, value2=None, value2_meaning=None):
    return {"status": status, "value": value, "unit": unit, "denominator": denominator, "cap": cap,
            "value2": value2, "value2_meaning": value2_meaning}


def T(start_event=None, deadline_start=None, deadline_complete=None, duration=None, frequency=None):
    return {"start_event": start_event, "deadline_start": deadline_start, "deadline_complete": deadline_complete,
            "duration": duration, "frequency": frequency}


def R(page, locator, text, ig, obligor, otype, deontic, aim, obj, role, *, parent=None, alt=None,
      beneficiary="unstated", payer=None, cond="none stated", constraint=None, exception=None, q=None, t=None,
      verification="none_stated", enforcer=None, remedy="none stated", legal=None, subtype=None, xref=None, flag=None):
    n[0] += 1
    sid = f"{PID}-{n[0]:03d}"
    al = align(text)
    if al is None:
        print("WARN no alignment:", sid, text[:70])
        quote = " ".join(text.split())
    else:
        quote, pg, crosses = al
        if pg != page:
            print(f"note {sid}: start page {pg} (given {page}) -> using {pg}")
            page = pg
        if crosses:
            note = "span crosses a page break; running page footer/header included verbatim"
            flag = f"{flag} | {note}" if flag else note
    if len(quote) > 1200:
        print("WARN too long:", sid, len(quote))
    rows.append({
        "stmt_id": sid, "project_id": PID, "parent_stmt_id": parent, "alternative_of": alt,
        "page": page, "locator": locator, "statement_text": quote,
        "ig_type": ig, "obligor": obligor, "obligor_type": otype, "deontic": deontic, "aim": aim,
        "object_direct": obj, "beneficiary": beneficiary, "payer": payer, "activation_condition": cond,
        "execution_constraint": constraint, "exception": exception, "quantity": q or Q(), "time": t or T(),
        "verification": verification, "enforcer": enforcer, "remedy": remedy, "legal_basis": legal,
        "role_L1": role, "adaptation_subtype": subtype, "cross_reference": xref, "uncertainty_flag": flag,
        "codebook_version": "v1.3",
    })
    return sid


OCR = "OCR dropped one or more lines inside this span; quoted as it appears"
D = "380:2"

# ============================ 2. DEFINITIONS (p3-10) ============================
R(3, f"{D}(Annual Area Median Wage)",
  "Annual Area Median Wage means the median hourly wage as determined by the Bureau of Labor Statistics'Occupational Employment and Wage Statistics Program for all occupations within the El Paso Metropolitan Statistical Area, as adjusted on January 1$ of each applicable calendar year, and multiplied by 2,080 hours; provided, however that in no event shall the applicable median hourly wage used to calculate the Annual the El Paso Metropolitan Statistical Area, which is $16.43.",
  "constitutive", "none", "none", "none", "define wage floor for Full-Time Jobs: BLS El Paso MSA median x 2,080 hours",
  "Annual Area Median Wage", "R9_definitions_scope", beneficiary="employees in Full-Time Jobs",
  q=Q("stated", "BLS OEWS median hourly wage, El Paso MSA, all occupations x 2,080 hours", "USD", "per_year",
      value2="16.43", value2_meaning="floor on median hourly wage used (USD/hour), per OCR-truncated proviso"),
  t=T(start_event="January 1 of each calendar year (adjustment)", frequency="annual"), legal=None, xref="380:2(Full-Time Job)",
  flag=OCR + "; the floor proviso is truncated (text between 'the Annual' and 'the El Paso Metropolitan Statistical Area' lost) - $16.43/hour appears to be a minimum hourly wage used in the calculation (i.e., at least $34,174/yr) but the exact wording is not legible; 'January 1$' is OCR for 'January 1st'")
R(3, f"{D}(Annual Payment Date)",
  "Annual Payment Date means by July 1st of each year in which a Property Tax Grant is due and owing to Company.",
  "constitutive", "none", "none", "none", "set grant payment deadline at July 1 each grant year",
  "Annual Payment Date", "R9_definitions_scope", beneficiary="Company",
  t=T(deadline_complete="by July 1st of each year in which a Property Tax Grant is due", frequency="annual"),
  xref="380:5.1.1; 380:5.1.2")
R(3, f"{D}(Commencement of Construction)",
  "Commencement of Construction shall mean when clearing and grading on the land has commenced.",
  "constitutive", "none", "none", "none", "define construction commencement as start of clearing and grading",
  "Commencement of Construction", "R9_definitions_scope", xref="380:4.1(i); 380:6.2")
R(4, f"{D}(Commencement of Vertical Construction)",
  "Affiliate has executed a construction contract and commenced or caused the commencement of installation of footings for buildings to begin vertical construction on the Land.",
  "constitutive", "none", "none", "none", "define vertical construction start: contract executed and footings begun",
  "Commencement of Vertical Construction", "R9_definitions_scope", xref="380:2(Completion Deadline)",
  flag="Definition head lost at page break (OCR); term name inferred from its use in 'Completion Deadline'; locator is the coder's label")
R(4, f"{D}(Company's Proportionate Share)",
  "Company's Proportionate Share means the costs attributable to the portion of the design and construction of the Stan Roberts Sr.Avenue Improvements that are the responsibility of the Company as the property owner of the Land under Title 19 (Subdivision and Development Plats) of the El Paso Municipal Code. The Parties agree that Company's Proportionate Share under Title 19 of the El Paso Municipal Code with respect to the Stan Roberts Sr. Avenue Improvements is one-half of the right-of-way width. Otherwise stated, Company's Proportionate Share will equal half of the total Construction Costs for the Stan Roberts Sr. Avenue Improvements.",
  "constitutive", "Company", "developer", "none", "fix Company's road share at half of total road Construction Costs",
  "Company's Proportionate Share of Stan Roberts Sr. Avenue Improvements", "R4_fiscal_cost_sharing", beneficiary="City",
  payer="Company", q=Q("stated", "50", "percent", "total", value2="one-half of the right-of-way width", value2_meaning="physical basis of share under Title 19"),
  legal="El Paso Municipal Code Title 19 (Subdivision and Development Plats)", xref="380:4.6.1",
  flag="Implies City's Proportionate Share (4.6.1) is the other half, but 4.6.1 caps City reimbursement at the $7,500,000 Maximum Reimbursement Amount; relation to the Stan Roberts road DA (reimbursement outside the cap) is cross-document")
R(4, f"{D}(Completion Date)",
  "Completion Date means the date as of which Company receives a temporary or permanent certificate of occupancy for one or more buildings or portion of a building on the Land. The Completion Date must occur on or before the Completion Deadline.",
  "constitutive", "Company", "developer", "shall", "obtain first certificate of occupancy by the Completion Deadline",
  "Completion Date", "R9_definitions_scope", beneficiary="City",
  t=T(deadline_complete="on or before the Completion Deadline", frequency="one_time"), xref="380:4.1(ii); 380:6.1",
  flag="Same requirement restated operatively in 4.1(ii)")
R(4, f"{D}(Completion Deadline)",
  "Completion Deadline means seven (7) years from the Commencement of Vertical Construction, subject to extension on account of Force Majeure, as provided in Section 23.",
  "constitutive", "none", "none", "none", "set Completion Deadline at 7 years after vertical construction starts",
  "Completion Deadline", "R9_definitions_scope", cond="Commencement of Vertical Construction",
  q=Q("stated", "7", "years", "total"), t=T(start_event="Commencement of Vertical Construction", duration="seven (7) years"),
  xref="380:23")
R(4, f"{D}(Construction Costs)",
  "Construction Costs means the aggregate of the following costs expended or caused to be expended by or on behalf of Company or an Affiliate relating to construction and installation of Project Improvements and related infrastructure, including costs such as land acquisition; site development and construction costs; general contractor and subcontractor fees; the costs of supplies, materials and construction labor; buildings (foundation, interior, and exterior improvements); structures; utilities; paving; grading; demolition; environmental remediation; lighting; signage; landscaping; engineering fees and costs; surveying costs; fees of consultants; architectural and design fees; legal fees; financing costs and fees; zoning fees; building permit, development, and other city fees (if applicable); sewer basin fees; water and sewer tap fees; water, wastewater and thoroughfare impact fees (if applicable); insurance and taxes directly related to the construction of the Project Improvements; and other costs and fees for the",
  "constitutive", "none", "none", "none", "define Construction Costs counting toward Investment, incl. land acquisition and financing",
  "Construction Costs", "R9_definitions_scope", xref="380:2(Investment); 380:4.1",
  flag="Definition ends mid-sentence at page break (OCR lost remainder). Notably counts land acquisition, legal and financing costs toward the $800M Investment Commitment")
R(6, f"{D}(First Grant Year)",
  "First Grant Year (i) for the Initial Project Improvements, shall mean the twelfth Completion Report; and (ii) for each Subsequent Phase, shall mean the twelfth calendar year following the year in which the Company provides the City with the Subsequent Investment Report for such Subsequent Phase, as applicable. For the avoidance of doubt, the intent of the timing for the First Grant Year is that the first Property Tax Grant (for each Phase, respectively) includes the Property Tax Revenues attributable to the eleventh calendar year following the year in which Company provides the City with the applicable completion report, which such taxes are due in January of the twelfth calendar year (hence the reason that the grant payments begin in the twelfth calendar year). The Tax Abatement Agreement abates taxes in the first through tenth years following the year in",
  "constitutive", "none", "none", "none", "start grants in 12th calendar year after completion/subsequent investment report",
  "First Grant Year", "R9_definitions_scope", beneficiary="Company",
  q=Q("stated", "12", "years", "per_phase", value2="1-10", value2_meaning="years of City tax abatement under the Tax Abatement Agreement preceding the grants"),
  t=T(start_event="year Company provides Initial Completion Report / Subsequent Investment Report", deadline_start="twelfth calendar year following"),
  xref="Tax Abatement Agreement (separately coded 312 agreement); 380:4.4.1; 380:4.4.3",
  flag=OCR + "; cross-document sequencing: 312 abatement years 1-10, then 380 grants from year 12 (grant 1 rebates year-11 taxes); final clause truncated")
fm = R(6, f"{D}(Force Majeure)",
       "Force Majeure shall mean any delay due to any of the following acts or events: (i) transportation disasters, whether by sea, rail, air or land; (i) strikes, lockouts, work stoppage or slowdown or other labor disputes or material shortages; (ii) actions or failures to act of a governmental authority, including any changes to the plans and specifications required as a condition to issuance of any permits or any changes in laws or codes not reasonably foreseeable, and any delay in issuance of necessary permits by any governmental authority having jurisdiction, including unreasonable delays by the City (based on the then-current workload of the City department(s) responsible for undertaking the activity in question) in issuing any permits, consents, or certificates of n og Improvements, but excluding delays due to work conditions that violate applicable codes and regulations;",
       "constitutive", "none", "none", "none", "define Force Majeure incl. government and unreasonable City permitting delays",
       "Force Majeure", "R9_definitions_scope", exception="delays due to work conditions that violate applicable codes and regulations",
       xref="380:23", flag=OCR + "; list split into three rows for length (items i-iii / iv-viii / ix-xvi); OCR numbering repeats '(i)' and '(ii)'")
R(6, f"{D}(Force Majeure)",
  "(iv) adverse weather conditions, including rain of unusual duration or volume, hurricanes, lightning, tornadoes, earthquakes, floods or the acts of God; (v) a orders, actions, shut-downs, mandates, restrictions or quarantines, or any quasi-governmental orders, actions, shut-downs, mandates, restrictions or quarantines resulting from any epidemics or pandemics, and any public health emergencies, whether declared by local, state or federal governmental authorities or agencies; (vi) wars, terrorism, civil disturbances, riots, insurrections, civil unrest, vandalism and sabotage; (vii) labor shortages or moratoriums; (viii) fire or other material casualty;",
  "constitutive", "none", "none", "none", "list weather, pandemic orders, war, labor shortage, casualty as Force Majeure",
  "Force Majeure", "R9_definitions_scope", parent=fm, xref="380:23", flag=OCR + "; continuation of Force Majeure list")
R(6, f"{D}(Force Majeure)",
  "(ix) mechanical failure of equipment; (x) utility delays or interruptions; (xi) any emergency event that threatens imminent harm to property or injury to persons; (xii) any force majeure event or excusable delay under the general contractor's construction contract; (xiii) discovery or remediation of an environmental issue on the Land; (xiv) inability or delay in obtaining a permit or approval from TxDOT or another entity required for construction of any of the Stan Roberts Sr. Avenue Improvements; (xv) inability or delay in obtaining any easements needed for construction of the Stan Roberts Sr. Avenue Improvements; and (xvi) any other causes of any kind whatsoever, whether similar to those enumerated or not, which are beyond the control of such Party in the performance of its obligations hereunder.",
  "constitutive", "none", "none", "none", "list utility, TxDOT/easement delays and any uncontrollable cause as Force Majeure",
  "Force Majeure", "R9_definitions_scope", parent=fm, xref="380:23; 380:4.6.1",
  flag="continuation of Force Majeure list; catch-all (xvi) makes the category open-ended")
R(7, f"{D}(Full-Time Job)",
  "Full-Time Job means a job located at or based out of the Project Improvements that: (i) is filled by an individual for (a) forty (40) hours per week or (b) less than forty (40) hours per week if such other measurement is used by Company or an Affiliate to define full-time employment in accordance with its then current personnel policies and regulations (including paid time off); and (i) pays at least the Annual Area Median Wage. For example, if Company or an Affiliate has a company-wide policy that considers full-time employment to be thirty-five (35) hours per week, a job provided by Company or an Affiliate for at least thirty-five (35) hours per week shall be considered a Full-Time Job. A Full-Time Job is considered \"based out of\" the Project Improvements if the Full-Time Job is on the payroll at such location. A Full-Time Job may include remote employees so long as the remote employees are Regional Residents.",
  "constitutive", "none", "none", "none", "define countable job: 40 h/week (or company policy) at Annual Area Median Wage",
  "Full-Time Job", "R9_definitions_scope", beneficiary="employees",
  q=Q("stated", "40", "hours", "other", value2="Annual Area Median Wage", value2_meaning="minimum pay per job"),
  xref="380:2(Annual Area Median Wage); 380:2(Regional Resident(s)); 380:4.3",
  flag="hours threshold per week can be lowered by Company/Affiliate personnel policy (example 35 h); remote employees count if Regional Residents")
R(7, f"{D}(Initial Project Improvements)",
  "Initial Project Improvements means the first building, portion of a building, or group of buildings to be constructed and completed on the Land (including any Personal Property located therein) which meets the Investment Commitment, and may be designated by Company as the Initial Project Improvements (also referred to as Phase 1) or otherwise considered a part of the Initial Project Improvements in accordance with the terms of this Agreement, including but not limited to Section 4.2 herein.",
  "constitutive", "Company", "developer", "may", "define Phase 1 as first improvements meeting the Investment Commitment, as Company designates",
  "Initial Project Improvements (Phase 1)", "R9_definitions_scope", xref="380:4.1; 380:4.2")
R(7, f"{D}(Investment)",
  "Investment shall mean costs expended by or on behalf of Company or an Affiliate for (i) Construction Costs, and/or (ii) Personal Property.",
  "constitutive", "none", "none", "none", "count Construction Costs and Personal Property toward Investment",
  "Investment", "R9_definitions_scope", xref="380:2(Construction Costs); 380:2(Personal Property); 380:4.1")
R(7, f"{D}(Land)",
  "Land means the real property described on Exhibit \"A\" which is attached hereto and incorporated herein by reference for all purposes under this Agreement, plus any additional land within a half-mile radius of the real property boundaries referenced on Exhibit \"A\" that is acquired by Company or an Affiliate subsequent to the Effective Date. If Company or an Affiliate acquires any such additional land, upon notice thereof to the City, this Agreement shall automatically apply with respect thereto, and the definition legal description of such additional property is attached hereto.",
  "constitutive", "Company", "developer", "none", "extend Agreement automatically to later-acquired land within half a mile",
  "Land", "R9_definitions_scope", cond="Company or Affiliate acquires additional land within half-mile radius and gives notice",
  q=Q("stated", "0.5", "miles", "other"), xref="380:Exh.A", flag=OCR + "; last sentence truncated")
R(8, f"{D}(Personal Property)",
  "Personal Property means any personal property that (i) is subject to ad valorem taxation and is rendered for that purpose to the appraisal district having jurisdiction over the Land; (ii) is located on the Land (or within improvements on the Land); and (ii) was not located in the Cityprior to the EffectiveDate.",
  "constitutive", "none", "none", "none", "count only new taxable personal property located on the Land",
  "Personal Property", "R9_definitions_scope", xref="380:2(Investment); 380:2(Property Tax Revenues)")
R(8, f"{D}(Phase)",
  "The total number of Phases eligible for Property Tax Grants as described hereunder shall be limited to five (5) Phases. Each Phase will require one or more separately identifiable Tax Account(s) as further described in Section 4.2 herein.",
  "constitutive", "none", "none", "none", "cap grant-eligible Phases at five, each with own Tax Account",
  "Phases eligible for Property Tax Grants", "R9_definitions_scope", beneficiary="Company",
  q=Q("stated", "5", "count", "total", cap="5"), xref="380:4.2",
  flag="Definition head of 'Phase' garbled by OCR; quote starts at the operative sentence")
R(8, f"{D}(Property Tax Revenues)",
  "Property Tax Revenues means the total amount of City ad valorem taxes on (i) the Land and any improvements thereon, including the Project Improvements; and (ii) Personal Property, paid by or on behalf of Company or an Affiliate. For the avoidance of doubt, taxes \"paid by or on behalf of Company or an Affiliate\" includes without limitation taxes received by the City that are paid by or on behalf of Company or an Affiliate to the State of Texas or other entity and are then remitted to the City.",
  "constitutive", "none", "none", "none", "define grant base as City ad valorem taxes on Land, improvements and Personal Property",
  "Property Tax Revenues", "R9_definitions_scope", payer="Company", xref="380:5.1.1; 380:5.1.2")
R(8, f"{D}(Regional Resident(s))",
  "Regional Resident(s) means individuals who reside (1) within El Paso County, Texas and/or (2) at any location within fifty (50) miles of the real property boundaries of the Land.",
  "constitutive", "none", "none", "none", "define Regional Residents: El Paso County or within 50 miles",
  "Regional Resident(s)", "R9_definitions_scope", q=Q("stated", "50", "miles", "other"), xref="380:2(Full-Time Job)")
sr = R(8, f"{D}(Stan Roberts Sr. Avenue Improvements)",
       "Stan Roberts Sr. Avenue Improvements means improvements to Stan Roberts Sr. Avenue to include the full reconstruction and widening of approximately 7,5oo linear feet of Stan Roberts Sr. Avenue, in the location generally depicted on Exhibit \"F\" hereto, which will include: a four lane divided road (two lanes in each direction); landscaped raised medians; sidewalks with landscaped parkways; street illumination; and bicycle facilities, as further illustrated on the street cross-section included with Exhibit \"F\" attached hereto or any equivalent cross-section included as part of the City's adopted",
       "constitutive", "none", "none", "none", "define road scope: ~7,500 ft four-lane divided road with medians, sidewalks, lights, bikes",
       "Stan Roberts Sr. Avenue Improvements", "R9_definitions_scope", beneficiary="City / public",
       q=Q("stated", "7500", "feet", "total"), xref="380:Exh.F; 380:4.6",
       flag="OCR renders the length as '7,5oo' (read as 7,500 linear feet); sentence continues after page break with lost text")
R(9, f"{D}(Stan Roberts Sr. Avenue Improvements)",
  "in its discretion, to comply with the street cross-section included with Exhibit \"F\" or another equivalent street cross-section included as part of the City's adopted Street Design Manual.",
  "regulative", "unstated (OCR loss)", "none", "may", "choose Exhibit F cross-section or an equivalent Street Design Manual section",
  "street cross-section", "R7_contingent_adaptation", parent=sr, alt=sr, subtype="alternative_path", xref="380:Exh.F",
  flag="Subject of the discretion lost at page break (OCR); likely Company elects between Exhibit F and an equivalent City cross-section, but not legible")
R(9, f"{D}(Stan Roberts Sr. Avenue Improvements)",
  "The Stan Roberts Sr. Avenue Improvements do not include water, sewer, or storm water improvements.",
  "constitutive", "none", "none", "none", "exclude water, sewer and storm water from road scope",
  "Stan Roberts Sr. Avenue Improvements", "R9_definitions_scope", parent=sr)
R(9, f"{D}(Subsequent Phase)",
  "the Land subsequent to the Initial Project Improvements which meets the Subsequent Investment Threshold, and may be designated by Company or otherwise considered part of a Subsequent Phase in accordance with the terms of this Agreement, including but not limited to Section 4.2 herein. Any Subsequent Phase(s) will be numbered in sequential order of development by Company in its discretion. By way of example, the second Phase shall be \"Phase 2,\" the third Phase shall be\"Phase 3,\"and so on and so forth.",
  "constitutive", "Company", "developer", "may", "define Subsequent Phase meeting threshold, numbered by Company",
  "Subsequent Phase", "R9_definitions_scope", xref="380:4.2; 380:4.4.3",
  flag="Definition head truncated by OCR ('Subsequent Phase means any building, portion of a building, or group of' ... lost)")
R(10, f"{D}(Twelve-Month Period)",
  "Twelve-Month Period means the period between February 1 of a given year and January 31 of the following year.",
  "constitutive", "none", "none", "none", "define grant measurement window Feb 1 - Jan 31",
  "Twelve-Month Period", "R9_definitions_scope", xref="380:5.1.1; 380:5.1.2")

# ============================ 3. TERM (p10) ============================
R(10, "380:3",
  "This Agreement will take effect on the last date of execution of this Agreement by all Parties (the \"Effective Date\") and, unless terminated earlier in accordance with its terms and conditions, will expire thirty-five (35) years from the Effective Date (the \"Term\").",
  "constitutive", "both", "both", "none", "set 35-year term from last execution",
  "Term", "R8_governance", q=Q("stated", "35", "years", "total"),
  t=T(start_event="Effective Date (last execution)", duration="thirty-five (35) years"), xref="380:5.2")
R(10, "380:3",
  "The Company may at any time and for any reason terminate this Agreement automatically upon notice thereof to the City, and upon such termination this Agreement shall be null and void and the Parties shall have no further rights or obligations with respect hereto.",
  "regulative", "Company", "developer", "may", "terminate Agreement at will on notice, ending all rights and obligations",
  "the Agreement", "R6_security_remedy", beneficiary="Company", cond="notice to the City", t=T(frequency="one_time"),
  flag="unilateral termination for convenience by Company; no repayment obligation stated")

# ============================ 4. COMPANY OBLIGATIONS (p10-17) ============================
inv_cc = R(10, "380:4.1",
           "Majeure in accordance with Section 23 herein,(i) the Commencement of Construction must occur within five (5) years of the Effective Date;",
           "regulative", "Company", "developer", "shall", "commence construction within 5 years of Effective Date",
           "Commencement of Construction", "R2_performance_limit", beneficiary="City", cond="subject to Force Majeure extension",
           q=Q("stated", "5", "years", "total"), t=T(start_event="Effective Date", deadline_start="within five (5) years of the Effective Date", frequency="one_time"),
           enforcer="City", remedy="see 6.2: City notice, 90-day cure, then City may cut Phase 1 grant years (one per year of delay), sole remedy",
           xref="380:23; 380:6.2",
           flag="Opening words of 4.1 lost by OCR (quote begins mid-phrase '...Majeure in accordance with Section 23')")
inv_cd = R(10, "380:4.1",
           "(ii) the Completion Date must occur on or before the Completion Deadline,",
           "regulative", "Company", "developer", "shall", "reach Completion Date (first CO) by Completion Deadline",
           "Completion Date", "R2_performance_limit", beneficiary="City", cond="subject to Force Majeure extension",
           q=Q("stated", "7", "years", "total"), t=T(start_event="Commencement of Vertical Construction", deadline_complete="on or before the Completion Deadline (7 years from vertical construction)", frequency="one_time"),
           enforcer="City", remedy="see 6.1: City may terminate, sole remedy", xref="380:2(Completion Deadline); 380:6.1",
           flag="7-year figure comes from the Completion Deadline definition")
inv = R(10, "380:4.1",
        "Company must expend or cause the expenditure by the Completion Deadline of an Investment of at least Eight Hundred Million Dollars ($800,0o0,00o.oo) (the \"Investment Commitment\").",
        "regulative", "Company", "developer", "shall", "invest at least $800M by the Completion Deadline",
        "Investment (Construction Costs and Personal Property)", "R2_performance_limit", beneficiary="City",
        cond="subject to Force Majeure extension", q=Q("stated", "800000000", "USD", "total"),
        t=T(start_event="Effective Date", deadline_complete="by the Completion Deadline", frequency="one_time"),
        verification="self_report", enforcer="City", remedy="see 6.1: City may terminate, sole remedy; grants conditional (5.1.1)",
        xref="380:4.4.1; 380:5.1.1; 380:6.1",
        flag="OCR renders amount as '$800,0o0,00o.oo'; words confirm Eight Hundred Million Dollars")
R(10, "380:4.1",
  "For the avoidance of doubt, the same Investment counted and reported for purposes of measuring attainment of the Investment Commitment under this Agreement will also be counted for purposes of measuring attainment of the Investment Commitment under the Tax Abatement Agreement.",
  "constitutive", "both", "both", "none", "count same Investment toward the 312 Tax Abatement Agreement commitment",
  "Investment Commitment", "R9_definitions_scope", parent=inv, xref="Tax Abatement Agreement",
  flag="cross-document: same $800M counts toward both the 380 and the 312 agreements (no additive investment required)")
R(10, "380:4.1",
  "After the Completion Deadline during the Term, when in use, the Project Improvements must be used for a lawful use related to the support and/or operation of Company's commercial, business, retail,or industrial uses.",
  "regulative", "Company", "developer", "shall", "use Project Improvements only for lawful commercial/industrial uses",
  "use of Project Improvements", "R8_governance", beneficiary="City", cond="after Completion Deadline, when in use",
  t=T(start_event="Completion Deadline", duration="remainder of Term"))
R(10, "380:4.1",
  "Notwithstanding the terms of this Agreement, Company will have no obligation to in its sole and absolute discretion.",
  "constitutive", "Company", "developer", "none", "disclaim an (OCR-lost) obligation, left to Company's sole discretion",
  "unstated (OCR loss)", "R8_governance", beneficiary="Company",
  flag=OCR + "; the object of 'no obligation to' is illegible (likely operate/continue operating the Project)")

R(10, "380:4.2",
  "Company may develop the Land in one or more Phases extending over a period of years; and, if so, Company shall be eligible for separate Property Tax Grants for each Phase that meets either the initial Investment Commitment or the Subsequent Investment Threshold (as defined herein) as further provided herein, for up to five (5) Phases. Grant Years for separate Phases may run concurrently or sequentially.",
  "constitutive", "Company", "developer", "may", "phase development; separate grants per qualifying Phase, up to five",
  "Phases / Property Tax Grants", "R4_fiscal_cost_sharing", beneficiary="Company", payer="City",
  cond="Phase meets Investment Commitment or Subsequent Investment Threshold",
  q=Q("stated", "5", "count", "total", cap="5"), xref="380:5.1.2; 380:4.4.3")
desig = R(11, "380:4.2",
          "Company will designate separate Phases by providing notice to the City (a \"Designation Notice\"),which notice(s) may describe the Initial Project Improvements Boundary or a Subsequent Phase Boundary, as applicable,to describe what constitutes a Phase, without the necessity of further approval or signature of the Parties, with such updates being sequentially numbered.",
          "regulative", "Company", "developer", "shall", "designate Phases by Designation Notice without City approval",
          "Designation Notice", "R5_information_verification", beneficiary="City", t=T(frequency="per_phase"),
          verification="self_report")
R(11, "380:4.2",
  "Along with the Designation Notice, Company will provide the applicable property ID number(s) for the Tax Account(s) applicable to such Phase.",
  "regulative", "Company", "developer", "shall", "provide Tax Account property IDs with each Designation Notice",
  "Tax Account property ID numbers", "R5_information_verification", parent=desig, beneficiary="City",
  t=T(frequency="per_phase"), verification="self_report")
R(11, "380:4.2",
  "Company will work with EPCAD to establish one or more separate Tax Account(s) to distinguish the Land, Project Improvements and Personal Property that make up each Phase.",
  "regulative", "Company", "developer", "shall", "work with EPCAD to set up separate Tax Accounts per Phase",
  "Tax Accounts", "R5_information_verification", parent=desig, beneficiary="City", verification="third_party")
R(11, "380:4.2",
  "Phase Boundary to include additional land (and improvements/Personal Property thereon) not included in the initial boundaries of such Phase by providing notice of such boundary adjustment and updated legal description, survey map and applicable Tax Account information to the City.",
  "regulative", "Company", "developer", "may", "adjust a Phase Boundary to add land by notice with survey and Tax Account info",
  "Phase Boundary", "R9_definitions_scope", parent=desig,
  flag=OCR + "; opening words of the sentence lost (likely 'Company may adjust a Phase / Subsequent')")
R(11, "380:4.2",
  "If Company completes new Investment after submitting the Initial Completion Report, but does not designate any Subsequent Phases, then all improvements on the Land (including all Personal Property) will be considered a part of Phase 1 and will be included in the calculation of the Property Tax Grants for Phase 1 during the applicable Grant Years for Phase 1.",
  "constitutive", "none", "none", "none", "fold undesignated later Investment into Phase 1 grant base",
  "Phase 1 grant base", "R9_definitions_scope", beneficiary="Company",
  cond="new Investment after Initial Completion Report and no Subsequent Phase designated", xref="380:5.1.1")
R(11, "380:4.2",
  "Upon the City's request, Company will provide any reasonable Tax Account information needed to for such calculation.",
  "regulative", "Company", "developer", "shall", "provide reasonable Tax Account info on City request",
  "Tax Account information", "R5_information_verification", beneficiary="City", cond="City's request",
  t=T(frequency="per_event"), verification="self_report")
R(11, "380:4.2",
  "Similarly, if Company designates Subsequent Phases and then later completes or installs additional improvements on the Land (including Personal Property) that were not designated as part of a Phase, such improvements shall be considered a part of the final Phase that Company designated and will be included in the calculation of Property Tax",
  "constitutive", "none", "none", "none", "fold undesignated later improvements into the final designated Phase",
  "final Phase grant base", "R9_definitions_scope", beneficiary="Company", xref="380:4.4.3; 380:5.1.2",
  flag=OCR + "; sentence end lost")
R(11, "380:4.2",
  "request, Company will provide any reasonable Tax Account information needed for such calculation.",
  "regulative", "Company", "developer", "shall", "provide reasonable Tax Account info on City request (final Phase)",
  "Tax Account information", "R5_information_verification", beneficiary="City", cond="City's request",
  t=T(frequency="per_event"), verification="self_report", flag=OCR + "; sentence start lost")
R(11, "380:4.2",
  "There is no cap on the amount of Investment or improvements that may constitute a Phase (e.g., what constitutes a Phase is not limited by the Investment reported in the Initial applicable).",
  "constitutive", "none", "none", "none", "no cap on Investment/improvements counted in a Phase",
  "Phase size", "R9_definitions_scope", beneficiary="Company",
  flag=OCR + "; parenthetical truncated. Means grant base per Phase is uncapped - there is no overall grant dollar cap in this Agreement")
R(11, "380:4.2",
  "The Designation Notice for Phase 1 may be (but is not required to be) provided in the Initial Completion Report. A Designation Notice for a Subsequent Phase may be (but is not required to be) provided in a Subsequent Investment Report.",
  "regulative", "Company", "developer", "may", "allow Designation Notices inside completion/investment reports",
  "Designation Notice", "R5_information_verification", parent=desig, verification="self_report", xref="380:4.4.1; 380:4.4.3")
R(11, "380:4.2",
  "Notice of designation of a Phase under the Tax Abatement Agreement may also count as notice for designation of a Phase under this Agreement.",
  "regulative", "Company", "developer", "may", "let 312 Phase designation notice serve as 380 designation",
  "Designation Notice", "R7_contingent_adaptation", parent=desig, alt=desig, subtype="alternative_path",
  xref="Tax Abatement Agreement", flag="cross-document substitution of notice under the 312 agreement")
R(12, "380:4.2",
  "Notwithstanding any statement to the contrary herein, all terms, conditions and obligations of this Agreement shall apply to each Phase independently.",
  "constitutive", "both", "both", "none", "apply all terms to each Phase independently",
  "Phases", "R8_governance", xref="380:6.12")
R(12, "380:4.2",
  "The City acknowledges that as of the Effective Date, the Company cannot predict if, when or at what rate the development of the Project will occur, which will depend upon numerous factors, including factors outside of the control of the Company, such as market orientation and demand, competition, availability of qualified laborers and weather conditions.",
  "constitutive", "City", "city", "none", "acknowledge development timing is unpredictable and partly outside Company control",
  "timing of development", "R8_governance", beneficiary="Company")
R(12, "380:4.2",
  "The Company may develop the Project Improvements in such order and at such rate and times as the Company deems appropriate in its sole and absolute discretion, which the City agrees is consistent with the intent, purpose and understanding of the Parties.",
  "regulative", "Company", "developer", "may", "set order, rate and timing of development in sole discretion",
  "development of Project Improvements", "R8_governance", beneficiary="Company")
R(12, "380:4.2",
  "Nothing in this Agreement shall be construed to require the Company to proceed with developing the Project or any Phase or portion thereof; however, development of the Project Improvements (or Phase or portion thereof) in accordance with the terms of this Agreement is a condition precedent to receipt of the Property Tax Grants (for each Phase, as applicable).",
  "constitutive", "Company", "developer", "none", "no duty to develop; development is condition precedent to grants",
  "development of the Project", "R8_governance", beneficiary="Company", xref="380:5.1",
  flag="converts development into a grant condition rather than an obligation")

jobs = R(12, "380:4.3",
         "Within four (4) years following the Completion Deadline (\"Employment Commitment Date\"), Company will provide or cause to be provided at least fifty (50) Full-Time Jobs (the \"Employment Commitment\").",
         "regulative", "Company", "developer", "shall", "provide at least 50 Full-Time Jobs within 4 years after Completion Deadline",
         "Full-Time Jobs", "R2_performance_limit", beneficiary="Regional Residents / City",
         q=Q("stated", "50", "jobs", "total", value2="4", value2_meaning="years after Completion Deadline to reach the commitment"),
         t=T(start_event="Completion Deadline", deadline_complete="within four (4) years following the Completion Deadline", frequency="one_time"),
         verification="self_report", enforcer="City",
         remedy="see 6.3: 180-day cure, then grant cut 8 points per missing job (41-49), no grant at 40 or fewer; no repayment",
         xref="380:2(Full-Time Job); 380:4.4.2; 380:6.3",
         flag="'will provide' is written as shall, but 4.3 later says nothing requires Company to achieve it; it operates as a grant condition")
jobs_m = R(12, "380:4.3",
           "Thereafter, Company will maintain at least fifty (50) Full-Time Jobs during any remaining Grant Years in which one or more Phase(s) is receiving Property Tax Grant(s).",
           "regulative", "Company", "developer", "shall", "maintain 50 Full-Time Jobs during remaining Grant Years",
           "Full-Time Jobs", "R2_performance_limit", parent=jobs, beneficiary="Regional Residents / City",
           cond="any Phase receiving Property Tax Grants", q=Q("stated", "50", "jobs", "total"),
           t=T(start_event="Employment Commitment Date", duration="remaining Grant Years", frequency="annual"),
           verification="self_report", enforcer="City", remedy="see 6.3, 6.3.1, 6.3.2", xref="380:6.3")
R(12, "380:4.3",
  "The Full-Time Jobs that are counted for the Employment Commitment are cumulative and may include Full-Time Jobs for any Phase. Otherwise stated, the fifty (50) Full-Time Jobs required herein is a total of at least fifty (50) Full-Time Jobs for all Phases combined (and it is not required to have fifty (50) Full-Time Jobs for each separate Phase).",
  "constitutive", "none", "none", "none", "count 50 jobs across all Phases combined, not per Phase",
  "Employment Commitment", "R9_definitions_scope", parent=jobs, q=Q("stated", "50", "jobs", "total"))
R(12, "380:4.3",
  "Jobs as of December 31 of the year they were created may be included for reporting purposes if they otherwise meet the requirements of being a Full-Time Job.",
  "constitutive", "Company", "developer", "may", "count jobs as of Dec 31 of creation year",
  "Full-Time Jobs", "R9_definitions_scope", parent=jobs, verification="self_report")
R(12, "380:4.3",
  "Full-Time Jobs counted for purposes of measuring attainment of the Employment Commitment under this Agreement will also be counted for purposes of measuring attainment of the Employment Commitment under the Tax Abatement Agreement.",
  "constitutive", "both", "both", "none", "count same jobs toward the 312 Tax Abatement Agreement commitment",
  "Employment Commitment", "R9_definitions_scope", parent=jobs, xref="Tax Abatement Agreement",
  flag="cross-document: the same 50 jobs satisfy both the 380 and the 312 agreements")
R(12, "380:4.3",
  "Nothing in this Agreement shall be construed to require the Company to achieve the Employment Commitment; however, after the Employment Commitment Date, the Employment Commitment is a condition to receipt of the full Property Tax Grants (for each Phase, as applicable).",
  "constitutive", "Company", "developer", "none", "make jobs a condition of full grants, not a duty",
  "Employment Commitment", "R8_governance", parent=jobs, xref="380:6.3")
R(12, "380:4.3",
  "Failure to S already provided prior to the Employment Commitment Date, if any.",
  "constitutive", "Company", "developer", "none", "(OCR-garbled) consequence of missing jobs for grants already provided",
  "Property Tax Grants already provided", "R6_security_remedy", parent=jobs, xref="380:6.10",
  flag=OCR + "; a whole line is garbled ('S'); likely states that failure to meet the Employment Commitment does not require repayment of grants already provided (consistent with 6.10) - not verifiable")

icr = R(12, "380:4.4.1",
        "Provided that the Completion Date occurred on or before the following the calendar year in which the Completion Deadline occurs, Company must provide a written report to the City, substantially in the form attached hereto as Exhibit \"B\", that confirms Company achieved the",
        "regulative", "Company", "developer", "shall", "submit Initial Completion Report (Exhibit B) confirming Investment Commitment",
        "Initial Completion Report", "R5_information_verification", beneficiary="City",
        cond="Completion Date occurred on or before the Completion Deadline",
        t=T(start_event="Completion Deadline", deadline_complete="in/after the calendar year following the Completion Deadline year (date garbled by OCR)", frequency="one_time"),
        verification="self_report", enforcer="City", remedy="see 6.6: two notices, then City may delay Phase 1 First Grant Year; not a default",
        xref="380:Exh.B; 380:6.6", flag=OCR + "; the filing deadline and the end of the sentence are illegible")
R(13, "380:4.4.1",
  "avoidance of doubt, in order to satisfy the reporting requirement for receipt of the Property Tax Grants for the Initial Project Improvements, Company is only required to submit sufficient documentation in the Initial Completion Report to show that at least $800,000,000.00 in Investment l m documentation for any Investment that exceeds $800,000,000.o0).",
  "constitutive", "Company", "developer", "none", "limit documentation to proving $800M Investment",
  "Initial Completion Report documentation", "R5_information_verification", parent=icr,
  q=Q("stated", "800000000", "USD", "total"), verification="self_report", flag=OCR)
R(13, "380:4.4.1",
  "Provision of the Initial Completion Report under the Tax Abatement Agreement will also constitute provision of the Initial Completion Report",
  "constitutive", "Company", "developer", "none", "let 312 completion report satisfy 380 reporting",
  "Initial Completion Report", "R7_contingent_adaptation", parent=icr, alt=icr, subtype="alternative_path",
  xref="Tax Abatement Agreement", flag="cross-document substitution; sentence end lost (OCR)")
R(13, "380:4.4.1",
  "year of the Completion Deadline, Company may submit the Initial Completion Report in an earlier year, in its sole discretion.",
  "regulative", "Company", "developer", "may", "submit Initial Completion Report early at its discretion",
  "Initial Completion Report", "R5_information_verification", parent=icr, flag=OCR + "; sentence start lost")

er = R(13, "380:4.4.2",
       "On or before April 30 of the first full calendar year following the year in which the Employment Commitment Date occurs, Company must provide the City with a report that sets forth the total number of individuals who held Full-Time Jobs as of December 31 of the previous year, in the form attached hereto as Exhibit \"C\" (the \"Employment Report\").",
       "regulative", "Company", "developer", "shall", "file Employment Report (Exhibit C) by April 30 after Employment Commitment Date",
       "Employment Report", "R5_information_verification", beneficiary="City",
       t=T(start_event="Employment Commitment Date", deadline_complete="on or before April 30 of the first full calendar year following", frequency="one_time"),
       verification="self_report", enforcer="City", remedy="see 6.6: after second notice + 30 days City may delay that year's grant; not a default",
       xref="380:Exh.C; 380:6.6",
       flag="written as a single report; 6.3 (annual employment test) and 6.6 ('the year in which the Employment Report was due') imply recurring reports but no annual filing duty is stated")
R(13, "380:4.4.2",
  "Company may redact employee identification numbers and in other nonpublic personal information about the employees.",
  "regulative", "Company", "developer", "may", "redact employee IDs and nonpublic personal information",
  "Employment Report", "R5_information_verification", parent=er)
R(13, "380:4.4.2",
  "If the Employment Commitment was not met, Company must include an explanation as to why Company believes the Employment Commitment was not met and the efforts that were utilized to meet the Employment Commitment.",
  "regulative", "Company", "developer", "shall", "explain shortfall and efforts if jobs commitment missed",
  "Employment Report explanation", "R5_information_verification", parent=er, beneficiary="City",
  cond="Employment Commitment not met", verification="self_report")
R(13, "380:4.4.2",
  "Provision of the employment report under the Tax Abatement Agreement will also constitute provision of the Employment Report provided under this Agreement.",
  "constitutive", "Company", "developer", "none", "let 312 employment report satisfy 380 reporting",
  "Employment Report", "R7_contingent_adaptation", parent=er, alt=er, subtype="alternative_path", xref="Tax Abatement Agreement")

sir = R(13, "380:4.4.3",
        "At any time prior to expiration of the Term, Company may (but is not required to) file one or more \"Subsequent Investment Reports\" with the City substantially in the form attached hereto as Exhibit \"D\".",
        "regulative", "Company", "developer", "may", "optionally file Subsequent Investment Reports (Exhibit D)",
        "Subsequent Investment Report", "R5_information_verification", beneficiary="City",
        t=T(deadline_complete="prior to expiration of the Term", frequency="per_phase"), verification="self_report", xref="380:Exh.D")
sit = R(13, "380:4.4.3",
        "Each Subsequent Investment Report shall confirm that Company has made or caused to be made additional Investment on the Land in an aggregate amount of at least $800,000,000.00 (the \"Subsequent Investment Threshold\"), which may be comprised of additional Investment that was not outlined in the Initial Completion Report or a prior Subsequent Investment Report.",
        "regulative", "Company", "developer", "shall", "show at least $800M new Investment per Subsequent Phase",
        "Subsequent Investment Threshold", "R2_performance_limit", parent=sir, beneficiary="City",
        cond="Company elects to file a Subsequent Investment Report", q=Q("stated", "800000000", "USD", "per_phase"),
        t=T(frequency="per_phase"), verification="self_report", xref="380:5.1.2")
R(13, "380:4.4.3",
  "For the avoidance of doubt, in order to satisfy the reporting requirement for receipt of the Property Tax Grants for a Subsequent Phase, Company is only required to submit sufficient information in the Subsequent Investment Report for such Phase to show that the Subsequent Investment Threshold was achieved (and shall not be required to submit additional documentation for any Investment that exceeds $800,000,000.00).",
  "constitutive", "Company", "developer", "none", "limit documentation to proving the $800M threshold",
  "Subsequent Investment Report documentation", "R5_information_verification", parent=sit,
  q=Q("stated", "800000000", "USD", "per_phase"), verification="self_report")
R(14, "380:4.4.3",
  "The Subsequent Investment Report may include solely new real property improvements, solely Personal Property or a combination of both real property improvements and Personal Property that constitutes a Subsequent Phase.",
  "constitutive", "Company", "developer", "may", "allow a Subsequent Phase of only Personal Property or only real property",
  "Subsequent Phase composition", "R9_definitions_scope", parent=sit,
  flag="a Subsequent Phase may consist solely of new Personal Property (e.g., equipment refresh), qualifying for a new 15-year grant stream")
R(14, "380:4.4.3",
  "For the avoidance of doubt, Company shall not be obligated to submit any Subsequent Investment Reports and failure to submit any such reports shall not be a default hereunder or a condition to receipt of the Property Tax Grants for the Initial Project Improvements.",
  "constitutive", "Company", "developer", "none", "no duty to file Subsequent Investment Reports; not a default",
  "Subsequent Investment Reports", "R8_governance", parent=sir)
R(14, "380:4.4.3",
  "Provision of the Subsequent Investment Report under the Tax Abatement Agreement will also constitute provision",
  "constitutive", "Company", "developer", "none", "let 312 subsequent investment report satisfy 380 reporting",
  "Subsequent Investment Report", "R7_contingent_adaptation", parent=sir, alt=sir, subtype="alternative_path",
  xref="Tax Abatement Agreement", flag="cross-document substitution; sentence end lost (OCR)")
R(14, "380:4.4.3",
  "noted in Section 4.2, the Subsequent Investment Report may serve as Company's notice to the City to designate a Subsequent Phase.",
  "regulative", "Company", "developer", "may", "use Subsequent Investment Report as Designation Notice",
  "Designation Notice", "R5_information_verification", parent=sir, xref="380:4.2", flag=OCR + "; sentence start lost")
R(14, "380:4.4.3",
  "Any improvements (including Project Improvements and Personal Property) in excess of the improvements included as part of the Subsequent Investment Threshold for the final Phase that Company designates will be considered a part of such final Phase and shall be included in the calculation of the Property Tax Grants for any remaining Grant Years for the final Phase. The \"final\" Phase may be Phase 1 if Company only designates one Phase.",
  "constitutive", "none", "none", "none", "fold excess improvements into final Phase grant base",
  "final Phase grant base", "R9_definitions_scope", beneficiary="Company", xref="380:4.2; 380:5.1.2")

mwbe = R(14, "380:4.5",
         "cause the expenditure of a portion of the Construction Costs with El Paso Companies and El Paso Certified M/WBE Companies in the construction of the Project Improvements, in Company's discretion.",
         "regulative", "Company", "developer", "may", "spend a portion of Construction Costs with El Paso and M/WBE firms, at discretion",
         "Construction Costs spent with local and M/WBE firms", "R3_community_investment", beneficiary="El Paso Companies and El Paso Certified M/WBE Companies",
         payer="Company", q=Q("absent"),
         flag=OCR + "; opening words (and any verb such as 'endeavor to') lost; no amount or percentage stated; expressly discretionary")
R(14, "380:4.5",
  "For the avoidance of doubt, Company's failure to expend or cause the expenditure of a portion of the Construction Costs with El Paso Companies and/or El Paso Certified M/WBE Companies shall not be considered a default hereunder and such expenditures shall be within Company's sole discretion.",
  "constitutive", "Company", "developer", "none", "make local/M/WBE spending non-binding; no default",
  "local/M/WBE spending", "R8_governance", parent=mwbe)

road = R(14, "380:4.6.1",
         "from the Texas Department of Transportation (\"TxDOT\") and subject to extension for events of Force Majeure, the Parties agree that the Company Roberts Sr. Avenue Improvements within five (5) years of the Effective Date.",
         "regulative", "Company", "developer", "shall", "complete Stan Roberts Sr. Avenue Improvements within 5 years",
         "Stan Roberts Sr. Avenue Improvements", "R1_physical_mitigation", beneficiary="City / public",
         cond="receipt of TxDOT approvals (partly illegible); subject to Force Majeure",
         q=Q("stated", "5", "years", "total"), t=T(start_event="Effective Date", deadline_complete="within five (5) years of the Effective Date", frequency="one_time"),
         enforcer="City", remedy="see 6.8: 90-day (extendable) cure, then City may cut Phase 1 grant years; other remedies under Contract of Sale",
         xref="380:6.8; 380:23; Stan Roberts road Development Agreement",
         flag=OCR + "; section number 4.6.1 and the verb ('will construct/complete the Stan') are lost - locator 4.6.1 inferred from cross-references in 4.6.2 and 6.8")
R(15, "380:4.6.1",
  "The Stan Roberts Sr. Avenue Improvements may be constructed,",
  "regulative", "Company", "developer", "may", "(OCR-truncated) flexibility in how/when road is constructed",
  "Stan Roberts Sr. Avenue Improvements", "R7_contingent_adaptation", parent=road, subtype="other",
  flag=OCR + "; remainder of sentence lost (the road DA's parallel clause allows construction/acceptance in phases)")
R(15, "380:4.6.1",
  "Company agrees to initially fund when due the cost of the Stan Roberts Sr. Avenue Improvements",
  "regulative", "Company", "developer", "shall", "front-fund road construction costs when due",
  "cost of Stan Roberts Sr. Avenue Improvements", "R4_fiscal_cost_sharing", parent=road, beneficiary="City",
  payer="Company", t=T(deadline_complete="when due", frequency="per_event"))
mra = R(15, "380:4.6.1",
        "and the City agrees to reimburse the Company for all Construction Costs associated with the Stan Roberts Sr. Avenue amount not to exceed $7,500,000.00, (subject to adjustment as described herein, the \"Maximum Reimbursement Amount\") (collectively,the \"City's Proportionate Share\").",
        "regulative", "City", "city", "shall", "reimburse road Construction Costs up to $7.5M Maximum Reimbursement Amount",
        "Construction Costs of Stan Roberts Sr. Avenue Improvements", "R4_fiscal_cost_sharing", parent=road,
        beneficiary="Company", payer="City", cond="Disbursement Request and City acceptance of improvements",
        q=Q("stated", "7500000", "USD", "total", cap="7500000"),
        t=T(start_event="City acceptance and Disbursement Request", frequency="one_time"), enforcer="Company",
        remedy="see 6.9 general breach: Company may terminate, seek specific performance or other remedies",
        xref="380:4.6.2; 380:2(Company's Proportionate Share); Stan Roberts road Development Agreement",
        flag=OCR + "; words between 'Stan Roberts Sr. Avenue' and 'amount not to exceed' lost (likely 'Improvements in excess of Company's Proportionate Share, in an'). Cap $7,500,000 'subject to adjustment'. Cross-document: the road DA (elpaso-726) says its Reimbursement is outside this Maximum Reimbursement Amount")
R(15, "380:4.6.1",
  "The Maximum Reimbursement Amount ( n Costs incurred for the Stan Roberts Sr. Avenue Improvements exceed the City's construction cost estimates shared with Company as of the Effective Date, subject to approval by the City's engineer which shall not beunreasonablywithheld.",
  "regulative", "City", "city", "shall", "raise reimbursement cap if costs exceed City estimates, engineer approval",
  "Maximum Reimbursement Amount", "R7_contingent_adaptation", parent=mra, beneficiary="Company", payer="City",
  cond="Construction Costs exceed the City's cost estimates shared as of the Effective Date",
  constraint="approval by City's engineer, not unreasonably withheld", q=Q("ambiguous", None, "USD", "total"),
  verification="city_inspection", subtype="other",
  flag=OCR + "; adjustment mechanism partly illegible - appears to increase the $7.5M cap by the overrun above City estimates; amount of adjustment not determinable")

dr = R(15, "380:4.6.2",
       "As a condition to receipt of the reimbursement set forth in Section 4.6.1, Company agrees to provide a written disbursement request to the Construction 1Costs paid or incurred for the Stan Roberts Sr. be limited to, invoices or affidavits of payment/affidavits as to debts and liens (\"Disbursement Request\").",
       "regulative", "Company", "developer", "shall", "submit Disbursement Request with invoices/affidavits for road costs",
       "Disbursement Request", "R5_information_verification", parent=mra, beneficiary="City",
       cond="to receive reimbursement under 4.6.1", t=T(frequency="one_time"), verification="self_report",
       xref="380:4.6.1", flag=OCR + "; two partial lines lost")
acc = R(15, "380:4.6.2",
        "Upon completion of the Stan Roberts Sr. Avenue Improvements, the City will accept such improvements (which acceptance will not be unreasonably withheld,conditioned, or delayed)",
        "regulative", "City", "city", "shall", "accept completed road improvements without unreasonable delay",
        "Stan Roberts Sr. Avenue Improvements", "R8_governance", beneficiary="Company", cond="completion of improvements",
        t=T(start_event="completion of the improvements", frequency="one_time"))
R(15, "380:4.6.2",
  "and from and after such acceptance, the City will own the Stan Roberts Sr. Avenue Improvements and be responsible for all maintenance and operation related thereto, except for any maintenance required of the abutting property owner for sidewalks, gutters, and curbs pursuant to Section 13.04.050 of the El Paso, Texas Code of Ordinances.",
  "regulative", "City", "city", "shall", "own and maintain road after acceptance, except owner sidewalk/curb duties",
  "Stan Roberts Sr. Avenue Improvements", "R4_fiscal_cost_sharing", parent=acc, beneficiary="Company / public", payer="City",
  cond="City acceptance", exception="abutting-owner maintenance of sidewalks, gutters and curbs",
  t=T(start_event="acceptance", duration="from and after acceptance"), legal="El Paso Code of Ordinances Sec. 13.04.050")
R(15, "380:4.6.2",
  "Otherwise stated, the City will accept the Stan Roberts Sr. Avenue Improvements if the improvements are constructed to City standards set forth in applicable City ordinances, as confirmed by Company's engineer.",
  "regulative", "City", "city", "shall", "accept road built to City standards as certified by Company's engineer",
  "Stan Roberts Sr. Avenue Improvements", "R5_information_verification", parent=acc, beneficiary="Company",
  cond="improvements constructed to City standards", verification="self_report", legal="applicable City ordinances (construction standards)",
  flag="compliance confirmed by the developer's own engineer rather than City inspection")
R(15, "380:4.6.2",
  "The City will disburse the City's Proportionate Share to the Company upon the City's acceptance of the Stan Roberts Sr. Avenue Improvements and within 90 calendar days following the City's receipt of the Disbursement Request.",
  "regulative", "City", "city", "shall", "pay City's Proportionate Share within 90 days of Disbursement Request",
  "City's Proportionate Share", "R4_fiscal_cost_sharing", parent=mra, beneficiary="Company", payer="City",
  cond="City acceptance and receipt of Disbursement Request", q=Q("stated", "90", "days", "per_event", cap="7500000"),
  t=T(start_event="receipt of Disbursement Request", deadline_complete="within 90 calendar days", frequency="one_time"),
  enforcer="Company", xref="380:4.6.1")

R(15, "380:4.6.3",
  "Company agrees to coordinate construction of the Stan Roberts Sr. Avenue Improvements with TxDOT, if required by TxDOT.",
  "regulative", "Company", "developer", "shall", "coordinate road construction with TxDOT if required",
  "coordination with TxDOT", "R8_governance", parent=road, cond="if required by TxDOT")
R(15, "380:4.6.3",
  "The City for the Stan Roberts Sr. Avenue Improvements (if any such approvals are construction of any related water, sanitary sewer and storm improvements.",
  "regulative", "City", "city", "none", "(OCR-truncated) City role on TxDOT approvals and related utility work",
  "TxDOT approvals; water, sanitary sewer and storm improvements", "R8_governance", parent=road,
  flag=OCR + "; the City's operative verb and object are lost (two lines); deontic left 'none' because not legible. The road DA has the City obtain TxDOT approvals")
R(16, "380:4.6.4",
  "The City agrees that Company's construction of the Stan Roberts Sr. Avenue Improvements will not be subject to competitive or public bidding requirements under applicable law.",
  "constitutive", "City", "city", "none", "exempt road construction from public bidding",
  "bidding requirements", "R8_governance", parent=road, beneficiary="Company", legal="applicable law (public bidding requirements)")
R(16, "380:4.6.5",
  "For the avoidance of doubt, the City agrees that completion of the Stan Roberts Sr. Avenue Improvements (or any portion thereof) shall not approval of construction plans, building permits, certificates of occupancy, acceptance of on-site public improvements, or any other approval required for the Company to begin construction on the Land and complete the Project Improvements (or portion thereof).",
  "regulative", "City", "city", "shall_not", "not condition Project approvals/permits/COs on road completion",
  "City approvals for Project", "R8_governance", parent=road, beneficiary="Company", flag=OCR + "; one line lost ('be a condition to ...')")
R(16, "380:4.6.6",
  "The City agrees to obtain any third-party rights-of-way, consents, oreasementsneededfor theconstructionand/oruseoftheStanRoberts Sr. Avenue Improvements (if any are required for such construction and/or use), which the City may obtain through the use of its power of eminent domain or through other means, in the City's discretion.",
  "regulative", "City", "city", "shall", "obtain needed third-party rights-of-way and easements, eminent domain optional",
  "rights-of-way, consents, easements", "R1_physical_mitigation", parent=road, beneficiary="Company",
  cond="if any are required", constraint="eminent domain or other means, in City's discretion")
R(16, "380:4.6.6",
  "Any reasonable and necessary costs paid or incurred in obtaining such third-party rights-of-way, consents, or easements shall be considered Construction Costs for the Stan Roberts Sr. Avenue Improvements.",
  "constitutive", "none", "none", "none", "count right-of-way acquisition costs as road Construction Costs",
  "right-of-way acquisition costs", "R4_fiscal_cost_sharing", parent=mra, xref="380:4.6.1",
  flag="ROW costs fall into the shared cost pool (half Company, City reimbursement within the cap); contrast road DA where City bears ROW costs")
R(16, "380:4.6.6",
  "Nothing in this subsection is intended to constitute a delegation of the police powers or governmental authority of the City, and the City reserves the right, at all times, to control in any future amendments to this Agreement needed to enable Company to construct the Stan Roberts Sr. Avenue Improvements.",
  "constitutive", "City", "city", "none", "no delegation of police powers; (lost) cooperation on amendments",
  "police powers; future amendments", "R8_governance", parent=road,
  flag=OCR + "; one line lost between 'to control' and 'in any future amendments' (likely an agreement to cooperate)")

insp = R(16, "380:4.7",
         "From and after the date that Company submits any Reports, at a time scheduled by Company during Company's normal business hours and following at least thirty (30) calendar days' prior written notice to Company, but no more than once per calendar year, the City will have the right, in the remaining months of the calendar year in which Company submits any Reports, for up to two City in order for the City to ensure that the Project Improvements are made according to the terms and conditions of this Agreement.",
         "regulative", "City", "city", "may", "inspect Land/Project once a year, 30 days' notice, up to two City staff",
         "inspection of Land and Project Improvements", "R5_information_verification", beneficiary="City",
         cond="Company has submitted Reports; 30 days' prior written notice", constraint="time scheduled by Company, business hours, max once per calendar year, up to two City representatives",
         q=Q("stated", "30", "days", "per_event", value2="1", value2_meaning="max inspections per calendar year"),
         t=T(start_event="submission of any Reports", frequency="annual"), verification="city_inspection",
         flag=OCR + "; one line lost after 'up to two City'")
R(16, "380:4.7",
  "Notwithstanding the foregoing, Company shall have the right to require that any representative of the City be escorted by a representative or security personnel of Company during any such",
  "regulative", "Company", "developer", "may", "require City inspectors be escorted by Company personnel",
  "inspection escort", "R5_information_verification", parent=insp, beneficiary="Company", flag=OCR + "; sentence end lost")
R(16, "380:4.7",
  "shall be able to exercise its sole, reasonable discretion in scheduling a requested",
  "regulative", "Company", "developer", "may", "schedule requested inspections in its sole reasonable discretion",
  "inspection scheduling", "R5_information_verification", parent=insp, beneficiary="Company",
  flag=OCR + "; fragment - subject presumed Company (surrounding lines garbled)")
R(16, "380:4.7",
  "Company may require that any and all individuals inspecting the Land or the Project Improvements must first sign a confidentiality agreement under which they agree to not discuss or publicize any information they observe during an inspection.",
  "regulative", "Company", "developer", "may", "require inspectors to sign confidentiality agreements",
  "confidentiality agreement", "R5_information_verification", parent=insp, beneficiary="Company")
R(17, "380:4.7",
  "Further, Company may require that any information or documents that Improvements.",
  "regulative", "Company", "developer", "may", "(OCR-truncated) restrict handling of inspection information/documents",
  "inspection information", "R5_information_verification", parent=insp, beneficiary="Company", flag=OCR + "; most of sentence lost")

# ============================ 5. PROPERTY TAX GRANTS; WAIVER OF FEES (p17-19) ============================
g1 = R(17, "380:5.1.1",
       "Subject to the terms and conditions of this Agreement, provided that Company achieves the Investment Commitment by the Completion Deadline, subject to all extensions of time allowed by this Agreement, the City agrees to provide Company with annual grants on each Annual Payment Date in an amount equal to eighty percent (80%) of the aggregate Property Tax Revenue attributable to the Initial Project Improvements for the Twelve-Month Period ending in the same Grant Year (for each Grant Year, as applicable) (the \"Initial Property Tax Grants\"), beginning in the First Grant Year for the Initial Project Improvements, and continuing for 14 additional consecutive Grant Years thereafter, for a total of 15 consecutive Initial Property Tax Grants for the Initial Project Improvements;",
       "regulative", "City", "city", "shall", "pay annual grant of 80% of Phase 1 City property tax for 15 years",
       "Initial Property Tax Grants", "R4_fiscal_cost_sharing", parent=inv, beneficiary="Company", payer="City",
       cond="Company achieves Investment Commitment by the Completion Deadline",
       q=Q("stated", "80% x Property Tax Revenue attributable to Initial Project Improvements (Twelve-Month Period)", "percent", "per_year",
           value2="15", value2_meaning="number of consecutive annual grants (Grant Years)"),
       t=T(start_event="First Grant Year (12th calendar year after Initial Completion Report)", deadline_complete="each Annual Payment Date (July 1)", duration="15 consecutive Grant Years", frequency="annual"),
       enforcer="Company", remedy="5.2: Company may pursue all legal remedies; Term extends one year per unappropriated year",
       xref="380:2(Property Tax Revenues); 380:2(First Grant Year); 380:4.1",
       flag="no dollar cap on the grants; amount set by formula on actual City ad valorem taxes paid")
R(17, "380:5.1.1",
  "provided, however that (i) the City has received, prior to the applicable Annual Payment Date, the City ad valorem taxes assessed against the Initial Project Improvements (including any Personal Property located thereon) in full for the respective Grant Year (i.e., the Tax Year n Year is used to determine the amount of the annual Initial Property Tax Grant;",
  "constitutive", "City", "city", "none", "pay grant only after City receives that year's taxes in full",
  "Initial Property Tax Grants", "R7_contingent_adaptation", parent=g1, beneficiary="City",
  cond="City has received Phase 1 ad valorem taxes in full before Annual Payment Date", subtype="other", flag=OCR)
R(17, "380:5.1.1",
  "and (ii) Company shall not be entitled to receive Initial Property Tax Grants after the expiration of the Term.",
  "constitutive", "Company", "developer", "none", "no Phase 1 grants after the Term expires",
  "Initial Property Tax Grants", "R8_governance", parent=g1, xref="380:3; 380:5.2")
g2 = R(17, "380:5.1.2",
       "Subject to the terms and conditions of this Agreement, for each Subsequent Phase that meets the Subsequent Investment Threshold, the City agrees to provide Company with annual grants on each Annual of Property Tax Revenue attributable to each eligible Subsequent Phase, as applicable, for the Twelve-Month Period ending in the same Grant Year in which the Property Tax Grant(s) for that Grant Year are payable (collectively with the Initial Property Tax Grants, the \"Property Tax Grants\").",
       "regulative", "City", "city", "shall", "pay annual grants on each qualifying Subsequent Phase's City property tax",
       "Property Tax Grants for Subsequent Phases", "R4_fiscal_cost_sharing", parent=sit, beneficiary="Company", payer="City",
       cond="Subsequent Phase meets the $800M Subsequent Investment Threshold",
       q=Q("ambiguous", "[percentage illegible] x Property Tax Revenue attributable to each Subsequent Phase", "percent", "per_year",
           value2="15", value2_meaning="annual grants per Subsequent Phase (from following row)"),
       t=T(start_event="First Grant Year for each Subsequent Phase", deadline_complete="each Annual Payment Date", frequency="annual"),
       enforcer="Company", xref="380:4.4.3; 380:5.1.1",
       flag=OCR + "; the grant percentage for Subsequent Phases is on a lost line (likely 80% as for Phase 1, per 6.3.1 example) - quote as-is")
R(18, "380:5.1.2",
  "A Subsequent Phase shall be eligible for and receive Property Tax Grants if such Phase meets the Subsequent Investment Threshold (as confirmed in a Subsequent Investment Report).",
  "constitutive", "City", "city", "none", "Subsequent Phase qualifies on reported $800M threshold",
  "Subsequent Phase eligibility", "R9_definitions_scope", parent=g2, beneficiary="Company",
  cond="Subsequent Investment Threshold confirmed in Subsequent Investment Report", verification="self_report", xref="380:4.4.3")
R(18, "380:5.1.2",
  "Property Tax Grants for a as First Grant Year for each Subsequent Phase, as applicable, and continuing for 14 additional consecutive Grant Years thereafter, for a total of 15",
  "constitutive", "City", "city", "none", "15 consecutive annual grants per Subsequent Phase",
  "Property Tax Grants for Subsequent Phases", "R4_fiscal_cost_sharing", parent=g2, beneficiary="Company", payer="City",
  q=Q("stated", "15", "count", "per_phase"), t=T(start_event="First Grant Year for each Subsequent Phase", duration="15 consecutive Grant Years", frequency="annual"),
  flag=OCR)
R(18, "380:5.1.2",
  "provided, however that (i) the City has received, prior to the applicable Annual Payment Date, the City ad valorem taxes assessed against the applicable Subsequent Phase, if applicable (including any Personal Property located thereon) in full for the respective Grant Year (i.e., the Tax Year immediately preceding the year in which an annual Property Tax Grant is to be made), with it being understood that the immediately preceding Tax Year is used to determine the amount of the annual Property Tax Grants after the expiration of the Term.",
  "constitutive", "City", "city", "none", "pay only after taxes received in full; none after Term",
  "Property Tax Grants for Subsequent Phases", "R7_contingent_adaptation", parent=g2, beneficiary="City",
  cond="City has received Subsequent Phase ad valorem taxes in full before Annual Payment Date", subtype="other",
  xref="380:3", flag=OCR + "; one line lost - span merges proviso (i) with the end of proviso (ii) (no grants after expiration of the Term)")
R(18, "380:5.1.2",
  "For the avoidance of doubt, the Property Tax Grant (and respective Property Tax Revenues attributable to each Phase) shall be calculated separately for each Phase that is eligible to receive a Property Tax Grant in any applicable year.",
  "regulative", "City", "city", "shall", "calculate grants separately per eligible Phase",
  "Property Tax Grants", "R4_fiscal_cost_sharing", parent=g2, beneficiary="Company", payer="City", t=T(frequency="annual"))
R(18, "380:5.1.2",
  "By way of example, if Company completes four Phases (in its discretion) and then Company will be entitled to fifteen (15) annual Property Tax Grants for Phase 2, fifteen (15) annual Property Tax Grants for Phase 3, and fifteen (15) annual Property Tax Grants for Phase 4 (in addition to the may be paid concurrently or sequentially depending on when the First Year of Property Tax Grant begins for each Phase.",
  "constitutive", "none", "none", "none", "illustrate 15 grants per Phase, concurrent or sequential",
  "Property Tax Grants", "R9_definitions_scope", parent=g2, beneficiary="Company",
  q=Q("stated", "15", "count", "per_phase"), flag=OCR + "; illustrative example; up to 5 Phases x 15 grants")
R(18, "380:5.1.2",
  "For the avoidance of doubt, if Company designates a final Phase and then later completes or installs additional improvements on the Land (including Personal Property) that were not designated as part of a Phase, then all such Property used to meet a Subsequent Investment Threshold and all Project Improvements and Personal Property in excess of the Subsequent Investment Threshold) will be considered a part of the final Phase and included in the calculation of any remaining Property Tax Grants for the final Phase.",
  "constitutive", "none", "none", "none", "fold later undesignated improvements into final Phase grants",
  "final Phase grant base", "R9_definitions_scope", parent=g2, beneficiary="Company", xref="380:4.2; 380:4.4.3",
  flag=OCR + "; restates 4.2 / 4.4.3 rule")

R(18, "380:5.2",
  "It is acknowledged that all Property Tax Grants paid pursuant to this Agreement shall come from currently available revenues of the City and may, but are not required to, come directly from Property Tax Revenues.",
  "constitutive", "City", "city", "none", "fund grants from currently available City revenues",
  "source of Property Tax Grant funds", "R4_fiscal_cost_sharing", parent=g1, beneficiary="Company", payer="City")
R(18, "380:5.2",
  "In the event that the City does not appropriate funds for a Property Tax Grant payable pursuant to the terms of this Agreement, Company shall have the right to pursue all available rights and remedies under the law.",
  "regulative", "Company", "developer", "may", "pursue legal remedies if City fails to appropriate grant funds",
  "remedies for non-appropriation", "R6_security_remedy", parent=g1, beneficiary="Company",
  cond="City does not appropriate funds for a Property Tax Grant", enforcer="Company")
R(19, "380:5.2",
  "Therefore, the Term of this Agreement shall automatically be extended by one year for every year in which the City does not appropriate funds for a Property Tax Grant payable pursuant to the terms of this Agreement.",
  "constitutive", "both", "both", "none", "extend Term one year per year of non-appropriation",
  "Term", "R7_contingent_adaptation", parent=g1, beneficiary="Company",
  cond="City does not appropriate funds for a Property Tax Grant", q=Q("stated", "1", "years", "per_event"),
  subtype="other", xref="380:3")

fees = R(19, "380:5.3",
         "Except as expressly provided in this Section 5.3, the City hereby waives, or shall cause to be waived, any and all impact fees and any and all other City fees, including but not limited to fees in lieu of parkland dedication, park fees, filing fees, development fees, application fees, review fees, inspection fees and permit fees, related to the Land and the Project (or portion thereof) or the design,development, construction or occupancy of the Project Improvements (or portion thereof).",
         "regulative", "City", "city", "shall", "waive all impact and City fees for Land and Project",
         "impact fees and City fees", "R4_fiscal_cost_sharing", beneficiary="Company", payer="City",
         exception="reinspection/penalty fees; qualifying water and wastewater impact fees", q=Q("absent"),
         flag="value of waived fees not stated")
R(19, "380:5.3",
  "Further, by way of clarification, the City confirms regulation since the Project is non-residential.",
  "constitutive", "City", "city", "none", "confirm no parkland dedication required (non-residential)",
  "parkland dedication", "R4_fiscal_cost_sharing", parent=fees, beneficiary="Company", flag=OCR + "; one line lost")
R(19, "380:5.3",
  "Notwithstanding the foregoing, the City does not waive and Company agrees to pay: (a) reinspection fees (i.e., fee(s) for reinspection after failing an initial inspection)or other penalty fees incurred by the Company related to the Land and the Project (or portion thereof) or the design, development, construction or occupancy of the Project Improvements (or portion thereof);",
  "regulative", "Company", "developer", "shall", "pay reinspection and penalty fees",
  "reinspection and penalty fees", "R4_fiscal_cost_sharing", parent=fees, beneficiary="City", payer="Company",
  cond="failed inspection or penalty incurred", t=T(frequency="per_event"))
R(19, "380:5.3",
  "and (b) water and wastewater impact fees to the extent such fees are (i) duly adopted by the City Council of the Cityin accordance with Chapter 395 of the Texas Local Government Code and other applicable law; and (ii) generally applicable on a City-widebasis.",
  "regulative", "Company", "developer", "shall", "pay duly adopted, city-wide water and wastewater impact fees",
  "water and wastewater impact fees", "R4_fiscal_cost_sharing", parent=fees, beneficiary="City / EPWater", payer="Company",
  cond="fees duly adopted under Ch. 395 and generally applicable City-wide", legal="Texas Local Government Code Chapter 395")

# ============================ 6. DEFAULT, TERMINATION (p19-24) ============================
R(19, "380:6.1",
  "If the Completion Date does not occur on or before the Completion Deadline,or if the Investment Commitment is not met by the Completion Deadline, the City shall have the right to terminate this Agreement by providing written notice to Company without further obligation to Company, as its sole and exclusiveremedy.",
  "regulative", "City", "city", "may", "terminate if completion or $800M investment missed (sole remedy)",
  "termination", "R6_security_remedy", parent=inv, beneficiary="City",
  cond="Completion Date or Investment Commitment not met by Completion Deadline", t=T(frequency="one_time"),
  enforcer="City", xref="380:4.1", flag="no clawback; sole and exclusive remedy")
R(20, "380:6.2",
  "If Commencement of Construction does not occur within five (5) years of the Effective Date, the City shall notify Company in writing and Company shall have ninety (9o) calendar days from receipt of the City's notice of such failure to cure such failure.",
  "regulative", "City", "city", "shall", "notify Company and allow 90-day cure for late construction start",
  "notice and cure period", "R6_security_remedy", parent=inv_cc, beneficiary="Company",
  cond="Commencement of Construction not within 5 years", q=Q("stated", "90", "days", "per_event"),
  t=T(start_event="receipt of City's notice", deadline_complete="ninety (9o) calendar days", frequency="per_event"), enforcer="City")
R(20, "380:6.2",
  "If Company does not cure the failure within such ninety-day period, then as the City's sole and exclusive remedy under this Agreement, the City may reduce the number of Grant Years that Company is entitled to receive a Commencement of Construction is delayed beyond the initial five (5) years. By way of example, if the Commencement of Construction occurs more than five (5) years after the Effective Date but on or prior to the sixth anniversary of the Effective Date, then the City may reduce the number of Property Tax Grants from fifteen (15) to fourteen (14) consecutive years of Property Tax Grants for Phase 1.",
  "regulative", "City", "city", "may", "cut one Phase 1 grant year per year of late construction start",
  "number of Phase 1 Grant Years", "R6_security_remedy", parent=inv_cc, beneficiary="City",
  cond="failure uncured after 90 days", q=Q("stated", "1", "years", "per_year", value2="15 -> 14", value2_meaning="example: grants reduced by one for delay into year 6"),
  enforcer="City", flag=OCR + "; one line lost; sole and exclusive remedy")
R(20, "380:6.2",
  "Failure to cause the timely Commencement of Construction shall only impact the number of Property Tax Grants for Phase 1.",
  "constitutive", "City", "city", "none", "limit late-start penalty to Phase 1 grants",
  "scope of remedy", "R6_security_remedy", parent=inv_cc)
R(20, "380:6.3",
  "In any year after the Employment Commitment Date in which Company is eligible to receive Property Tax Grant(s), if the employment level does not meet the Employment Commitment set forth in Section 4.3, the City shall notify one-hundred eighty (180) calendar days from receipt of the City's notice of such failure to cure such failure.",
  "regulative", "City", "city", "shall", "notify Company and allow 180-day cure for jobs shortfall",
  "notice and cure period", "R6_security_remedy", parent=jobs_m, beneficiary="Company",
  cond="employment below Employment Commitment in a grant-eligible year", q=Q("stated", "180", "days", "per_event"),
  t=T(start_event="receipt of City's notice", deadline_complete="one-hundred eighty (180) calendar days", frequency="annual"),
  enforcer="City", xref="380:4.3", flag=OCR + "; one line lost")
jr = R(20, "380:6.3",
       "If Company does not cure the failure within such one-hundred eighty day period, then the City may reduce the amount of any Property Tax Grant(s) Company is eligible to receive for that year as set forth herein, as its sole and exclusive remedy.",
       "regulative", "City", "city", "may", "reduce that year's grants for uncured jobs shortfall (sole remedy)",
       "Property Tax Grant amount", "R6_security_remedy", parent=jobs_m, beneficiary="City",
       cond="jobs shortfall uncured after 180 days", t=T(frequency="annual"), enforcer="City", xref="380:6.3.1; 380:6.3.2")
R(20, "380:6.3",
  "Notwithstanding the foregoing, if Company meets the Employment Commitment in the following years, Company shall be entitled to the full amount of the Property Tax Grant(s) for such years.",
  "constitutive", "City", "city", "none", "restore full grants in years jobs commitment is met",
  "Property Tax Grant amount", "R7_contingent_adaptation", parent=jr, beneficiary="Company",
  cond="Employment Commitment met in following years", subtype="other")
R(20, "380:6.3.1",
  "After the Employment Commitment Date and subject to the notice and cure period set forth above, if the number of Full-Time Jobs falls below the Employment Commitment of fifty (50) Full-Time Jobs, but does not fall below forty-one (41) Full-Time Jobs (i.e., the number of Full-Time Jobs provided is between 41-49), any Property Tax Grant(s) for that year will be reduced by eight percent (8%) for each one Full-Time Job deficiency for that year. By way of example, a total of forty-five (45) Full-Time Jobs would be a deficiency of five (5) Full-Time Jobs, which would mean a forty percent (40%) reduction in the percentage of Property Tax Revenue that makes-up the Property Tax Grant from eighty percent (80%) to forty percent (40%).",
  "regulative", "City", "city", "shall", "reduce grant 8 points per missing job when jobs are 41-49",
  "Property Tax Grant amount", "R6_security_remedy", parent=jr, beneficiary="City",
  cond="Full-Time Jobs between 41 and 49 after notice and cure", q=Q("stated", "8", "percent", "other", value2="41-49", value2_meaning="job band in which the sliding reduction applies"),
  t=T(frequency="annual"), enforcer="City",
  flag="'reduced by eight percent (8%)' per missing job; the example shows percentage points off the 80% grant rate (5 jobs short -> 80% becomes 40%), not 8% of the grant")
R(20, "380:6.3.2",
  "After the Employment Commitment Date and subject to the notice and cure period set forth above,if the number of Full-Time Jobs falls below forty-one (41) Full-Time Jobs (i.e., 40 or less), the Company will not be eligible to receive a Property Tax Grant in that year.",
  "constitutive", "City", "city", "none", "no grant in a year with 40 or fewer jobs",
  "Property Tax Grant eligibility", "R6_security_remedy", parent=jr, beneficiary="City",
  cond="Full-Time Jobs of 40 or less after notice and cure", q=Q("stated", "41", "jobs", "total"), t=T(frequency="annual"), enforcer="City")
R(21, "380:6.3.2",
  "Company will meets the Employment Commitment in future years.",
  "constitutive", "City", "city", "none", "(OCR-truncated) grant eligibility resumes when jobs met later",
  "Property Tax Grant eligibility", "R7_contingent_adaptation", parent=jr, beneficiary="Company", subtype="other",
  flag=OCR + "; middle of sentence lost - apparently Company regains eligibility if it meets the Employment Commitment in future years")
tax = R(21, "380:6.4",
        "A default shall occur if any City taxes owed on the Land or on Personal Property owned by Company, become delinquent and Company does not pay such taxes, cause such taxes to be paid or properly follow the legal procedures for protest and/or contest of any such taxes within the cure period specified herein.",
        "regulative", "Company", "developer", "shall", "pay City taxes on Land/Personal Property or properly protest them",
        "City taxes on Land and Personal Property", "R4_fiscal_cost_sharing", beneficiary="City", payer="Company",
        cond="taxes become delinquent", enforcer="City", remedy="60-day cure, then City may terminate as to the affected Phase and collect taxes",
        flag="obligation to pay taxes is expressed through a default definition")
R(21, "380:6.4",
  "If any City taxes owed on the Land or on the Personal Property owned by Company become delinquent, the City shall notify Company in writing and Company shall have sixty (6o) calendar days to cure such default.",
  "regulative", "City", "city", "shall", "notify Company and allow 60-day cure of tax delinquency",
  "notice and cure period", "R6_security_remedy", parent=tax, beneficiary="Company", cond="City taxes delinquent",
  q=Q("stated", "60", "days", "per_event"), t=T(start_event="City's written notice", deadline_complete="sixty (6o) calendar days", frequency="per_event"), enforcer="City")
R(21, "380:6.4",
  "If the default has not been cured by such time, the City shall have the right to terminate this Agreement (limited to and solely with respect to the applicable Phase that has delinquent City taxes) immediately by providing written notice to Company and shall have all other rights and remedies that may be available to it under the law or in equity necessary to collect such delinquent taxes, as the City's sole and exclusive remedies.",
  "regulative", "City", "city", "may", "terminate for affected Phase and collect delinquent taxes",
  "termination; tax collection", "R6_security_remedy", parent=tax, beneficiary="City", cond="default uncured after 60 days", enforcer="City")
R(21, "380:6.4",
  "Either payment of such taxes or initiation of and ongoing engagement in legal proceedings for protest and/or contest of such taxes shall constitute a full cure.",
  "constitutive", "Company", "developer", "none", "treat payment or ongoing protest as full cure",
  "cure of tax default", "R7_contingent_adaptation", parent=tax, alt=tax, beneficiary="Company", subtype="alternative_path")
R(21, "380:6.4",
  "Notwithstanding anything to the contrary herein, Company shall have the right, to the extent permitted by law, to protest, oppose and vote against any and all Taxes, and to contest the appraised value of the Land and any improvements or Personal Property located thereon.",
  "regulative", "Company", "developer", "may", "protest taxes and contest appraised values",
  "Taxes; appraised value", "R8_governance", parent=tax, beneficiary="Company", legal="to the extent permitted by law")
R(21, "380:6.5",
  "Subject to any rights of a Mortgagee hereunder, upon the occurrence of any of the following events, the City will have the right to terminate this Agreement (with respect to the applicable Phase(s) for which the event occurs), as its sole and exclusive remedy, immediately upon provision of written notice to Company of: (i) the completion of an action to foreclose or otherwise enforce a lien, Mortgage or deed of trust on the Land or improvements located on the Land; (ii) the involuntary conveyance to a third party of the Land or improvements located on the Land; or (ii) the appointment of a trustee or receiver for the Land or improvements located on the Land.",
  "regulative", "City", "city", "may", "terminate affected Phase on foreclosure, involuntary conveyance or receivership",
  "termination", "R6_security_remedy", beneficiary="City", cond="foreclosure completed, involuntary conveyance, or trustee/receiver appointed",
  exception="subject to Mortgagee rights (17.3)", enforcer="City", xref="380:17.3")
R(22, "380:6.6",
  "If Company fails to submit the Initial Completion Report in accordance the City shall provide written notice to Company.",
  "regulative", "City", "city", "shall", "notify Company of missing Initial Completion Report",
  "first notice", "R6_security_remedy", parent=icr, beneficiary="Company", cond="Initial Completion Report not submitted",
  t=T(frequency="per_event"), flag=OCR + "; one line lost")
R(22, "380:6.6",
  "If Company fails to provide notice, the City will provide a second written notice to Company.",
  "regulative", "City", "city", "shall", "send second notice if report still missing",
  "second notice", "R6_security_remedy", parent=icr, beneficiary="Company", cond="report still not provided after first notice",
  t=T(frequency="per_event"), flag=OCR + "; words lost (period after first notice)")
R(22, "380:6.6",
  "If Company fails to provide the Initial Completion Report within thirty (30) calendar days following receipt of this second written notice, as its sole and exclusive remedy, the City may (but is not required to) delay the First Grant Year for Phase 1 until the calendar year following the year in which Company provides the City with the Initial Completion Report.",
  "regulative", "City", "city", "may", "delay Phase 1 First Grant Year until report provided",
  "First Grant Year for Phase 1", "R6_security_remedy", parent=icr, beneficiary="City",
  cond="report not provided 30 days after second notice", q=Q("stated", "30", "days", "per_event"),
  t=T(start_event="receipt of second written notice", deadline_complete="thirty (30) calendar days", frequency="per_event"), enforcer="City")
R(22, "380:6.6",
  "If Company fails to provide the Employment Report within thirty (30) calendar days following receipt of this second written notice, as its sole and exclusive remedy, the City may (but is not required to) delay the Property Tax Grant for the year in which the Employment Report was due but not submitted (for any applicable Phase(s) otherwise eligible to receive a Property Tax Grant) until Company provides the City with the Employment Report.",
  "regulative", "City", "city", "may", "delay that year's grants until Employment Report provided",
  "Property Tax Grant timing", "R6_security_remedy", parent=er, beneficiary="City",
  cond="Employment Report not provided 30 days after second notice", q=Q("stated", "30", "days", "per_event"),
  t=T(start_event="receipt of second written notice", deadline_complete="thirty (30) calendar days", frequency="per_event"), enforcer="City")
R(22, "380:6.6",
  "For the avoidance of doubt, failure to submit the Initial Completion Report or the Employment Report shall not be a default hereunder, but the City may withhold the Property Tax Grants in such a year until the City receives such reports.",
  "regulative", "City", "city", "may", "withhold grants until reports received; not a default",
  "Property Tax Grants", "R6_security_remedy", parent=icr, beneficiary="City", cond="reports not submitted", enforcer="City")
undoc = R(22, "380:6.7",
          "Company hereby certifies that Company, and any branches, divisions, or departments of Company, does not and will not knowingly employ an undocumented worker, as that term is defined by Section 2264.001(4) of the Texas Government Code.",
          "regulative", "Company", "developer", "shall_not", "not knowingly employ undocumented workers",
          "employment of undocumented workers", "R8_governance", beneficiary="City",
          verification="self_report", enforcer="City", remedy="repay all grants plus 4% simple interest on conviction",
          legal="Texas Government Code Chapter 2264 (HB 1196); 8 U.S.C. 1324a(f)")
R(22, "380:6.7",
  "In the event that Company, or any branch, division, or department of Company, is convicted of a violation under 8 U.S.C. Section 1324a(f) (relating to federal criminal penalties and injunctions for a pattern or lawfully be available to and exercised by Company, Company shall repay, within one hundred twenty (120) calendar days following receipt of written demand from the City, the aggregate amount of the value of any Property Tax Grant(s) received by Company hereunder, if any, plus Simple Interest at a rate of four percent (4%) per annum.",
  "regulative", "Company", "developer", "shall", "repay all grants plus 4% simple interest within 120 days if convicted",
  "Property Tax Grants received", "R6_security_remedy", parent=undoc, beneficiary="City", payer="Company",
  cond="conviction under 8 U.S.C. 1324a(f) (after exhaustion of appeals, per lost text)",
  q=Q("stated", "aggregate Property Tax Grants received + 4% simple interest per annum", "USD", "total", value2="120", value2_meaning="days after written demand to repay"),
  t=T(start_event="receipt of written demand from the City", deadline_complete="within one hundred twenty (120) calendar days", frequency="one_time"),
  enforcer="City", legal="8 U.S.C. 1324a(f); Texas Government Code Chapter 2264",
  flag=OCR + "; one line lost. This is the only clawback/recapture in the Agreement (see 6.10)")
R(22, "380:6.7",
  "For the purposes of this Section 6.7, \"Simple Interest\" is defined as a rate of interest applied only to an original value, in this case the aggregate value of any Property Tax Grant(s) received by Company pursuant to this Agreement. This rate of interest can be applied each year, but will only apply to the amount of the Property Tax Grant(s) received hereunder and is not applied to interest calculated.",
  "constitutive", "none", "none", "none", "define Simple Interest on repaid grants (no compounding)",
  "Simple Interest", "R9_definitions_scope", parent=undoc, q=Q("stated", "4", "percent", "per_year"),
  flag="followed by a worked example ($10,000 -> $12,000 after five years) not coded separately")
R(23, "380:6.7",
  "This Section 6.7 does not apply to violations of any subsidiary or other Affiliate of Company, any franchisees of Company, or any person or entity with whom Company contracts.",
  "constitutive", "none", "none", "none", "exclude Affiliates, franchisees and contractors from 6.7",
  "scope of 6.7", "R9_definitions_scope", parent=undoc, beneficiary="Company",
  exception="subsidiaries, Affiliates, franchisees, contractors")
R(23, "380:6.8",
  "If Company does not timely complete construction of the Stan Roberts Sr. Avenue Improvements in accordance with Section 4.6.1 herein, the City shall notify Company in writing and Company shall have ninety (9o) calendar days (or, if Company is diligently and continuously attempting to cure following receipt of such written notice but reasonably requires more than ninety (9o) calendar days to cure, then such additional amount of time as is reasonably necessary to effect cure) from receipt of the City's notice of such failure to cure such failure.",
  "regulative", "City", "city", "shall", "notify Company and allow 90-day (extendable) cure for late road",
  "notice and cure period", "R6_security_remedy", parent=road, beneficiary="Company",
  cond="road not completed within 5 years", q=Q("stated", "90", "days", "per_event"),
  t=T(start_event="receipt of City's notice", deadline_complete="ninety (9o) calendar days, extendable if diligently curing", frequency="per_event"), enforcer="City")
R(23, "380:6.8",
  "If Company does not cure the failure within the aforementioned cure period, then as the City's sole and exclusive remedy under this Agreement, the City may reduce the number of Grant Years that Company is entitled to receive a Property Tax Grant for Phase 1 for each year or portion of a year that the completion of construction of the Stan Roberts Sr. Avenue Improvements is delayed beyond the initial five (5) years. By way of example, if the completion of construction of the Stan Roberts Sr. Avenue Improvements (as evidenced by Company's dedication of the same to the City) occurs more than five (5) years after the Effective Date but on or prior to the sixth anniversary of the Effective Date, then the City may reduce the number of Property Tax Grants from fifteen (15) to fourteen (14) consecutive years of Property Tax Grants for Phase 1.",
  "regulative", "City", "city", "may", "cut one Phase 1 grant year per year of late road completion",
  "number of Phase 1 Grant Years", "R6_security_remedy", parent=road, beneficiary="City",
  cond="late road completion uncured after cure period", q=Q("stated", "1", "years", "per_year", value2="15 -> 14", value2_meaning="example: delay into year 6"),
  enforcer="City")
R(23, "380:6.8",
  "Failure to cause the timely completion of construction of the Stan Roberts Sr. Avenue Improvements shall only impact the number of Property Tax Grants for Phase 1.",
  "constitutive", "City", "city", "none", "limit late-road penalty to Phase 1 grants",
  "scope of remedy", "R6_security_remedy", parent=road)
R(23, "380:6.8",
  "For the avoidance of doubt, the City may have other, separate remedies for failure to timely complete construction of the Stan Roberts Sr. Avenue Improvements under the Contract of SalefortheLand.",
  "regulative", "City", "city", "may", "preserve City remedies under the Contract of Sale for late road",
  "remedies under Contract of Sale", "R6_security_remedy", parent=road, beneficiary="City", enforcer="City",
  xref="Contract of Sale for the Land", flag="cross-document: Contract of Sale not in this dataset's elpaso documents")
gb = R(23, "380:6.9",
       "Unless and to the extent stated elsewhere in this Agreement, a Party will be in default under this Agreement if such Party breaches any material term or condition of this Agreement and such breach remains uncured after sixty (60) calendar days following receipt of written notice from the other Party referencing this Agreement and identifying the default and curative action required to cure the same (or, if the Party in breach has diligently and continuously attempted to cure following receipt of such written notice but reasonably requires more than sixty (60) calendar days to cure, then such additional amount of time as is reasonably this Agreement (with respect to the applicable Phase(s) in which an uncured breach occurred) immediately by providing written notice to the other Party.",
       "regulative", "either Party", "both", "shall", "cure material breach within 60 days (extendable); else termination per Phase",
       "cure of material breach", "R6_security_remedy", beneficiary="non-breaching Party",
       cond="written notice of material breach", q=Q("stated", "60", "days", "per_event"),
       t=T(start_event="receipt of written notice", deadline_complete="sixty (60) calendar days, extendable if diligently curing", frequency="per_event"),
       enforcer="non-breaching Party", flag=OCR + "; one line lost before the termination right")
R(24, "380:6.9",
  "Notwithstanding the foregoing, the aforementioned cure period shall not be applicable to any monetary obligations of a Party hereunder.",
  "constitutive", "both", "both", "none", "no cure period for monetary obligations",
  "cure period", "R6_security_remedy", parent=gb)
R(24, "380:6.9",
  "For the avoidance of doubt, a Party shall not be considered in default unless and until such Party receives a notice of default and fails to cure such failure within the cure period stated herein.",
  "constitutive", "both", "both", "none", "require notice and failed cure before default",
  "default", "R6_security_remedy", parent=gb)
R(24, "380:6.9",
  "In the event of City's default that is not cured within any applicable cure period, Company may terminate this Agreement, pursue an action for specific performance, or seek any other remedy allowable at law or in equity, except as limited by Section 6.11 herein.",
  "regulative", "Company", "developer", "may", "terminate, seek specific performance or other remedies on City default",
  "remedies against City", "R6_security_remedy", parent=gb, beneficiary="Company", cond="uncured City default",
  enforcer="Company", xref="380:6.11")
R(24, "380:6.10",
  "Except as otherwise specifically provided herein, the City's sole remedy in Agreement will be the City's right to terminate this Agreement(with respect to the applicable Phase(s) in which an uncured breach occurred), after expiration of the applicable notice and cure period, upon written notice to Company of such",
  "regulative", "City", "city", "may", "limit City's remedy for Company breach to per-Phase termination",
  "remedies against Company", "R6_security_remedy", parent=gb, beneficiary="Company", enforcer="City",
  flag=OCR + "; words lost ('the event of Company's breach of this')")
R(24, "380:6.10",
  "In addition, except as required by Section 6.7 of this Agreement, Company will not be required to repay any Property Tax Grants received in the event of a default.",
  "regulative", "Company", "developer", "shall_not", "no repayment of grants on default except 6.7",
  "repayment of Property Tax Grants", "R6_security_remedy", parent=gb, beneficiary="Company",
  exception="Section 6.7 (undocumented workers)", xref="380:6.7", flag="no general clawback/recapture of grants")
R(24, "380:6.11",
  "Except in the case of gross negligence, bad faith or willful misconduct, for each Party hereby waives all claims against the other Party for any consequential or indirect damages that may arise out of or relate to this Agreement.",
  "regulative", "both", "both", "shall_not", "waive consequential and indirect damages claims",
  "consequential damages claims", "R6_security_remedy", exception="gross negligence, bad faith or willful misconduct")
R(24, "380:6.12",
  "Notwithstanding any statement to the contrary in this Agreement, all terms, conditions and obligations of this Agreement shall apply to each Phase independently. By way of example and for the avoidance of doubt, in the event of a default with respect to Phase 3 (if Company chooses, in its sole discretion, to develop Phase 3, or any Subsequent Phases), such default would have no impact on the Property Tax Grants, or Company's obligations with respect to the Initial Project Improvements, Phase 2, Phase 4 or any other Phase, as applicable (if such Phases exist), except Phase 3.",
  "constitutive", "both", "both", "none", "bar cross-defaults between Phases",
  "Phase defaults", "R6_security_remedy", beneficiary="Company", xref="380:4.2")
R(24, "380:6.12",
  "Further, all terms, conditions and obligations of this Agreement shall apply independent of all terms, conditions, and obligations under the Tax Abatement Agreement. A default or termination under this Agreement does not constitute a default under the Tax Abatement Agreement, or vice versa.",
  "constitutive", "both", "both", "none", "bar cross-default with the 312 Tax Abatement Agreement",
  "cross-default", "R6_security_remedy", beneficiary="Company", xref="Tax Abatement Agreement",
  flag="cross-document: 380 and 312 agreements are independent for default purposes")

# ============================ 7-13 ============================
R(24, "380:7",
  "It is expressly understood and agreed that Company shall operate as an agent, representative or employee of the City.",
  "constitutive", "Company", "developer", "none", "Company is independent contractor, not City agent",
  "independent contractor status", "R9_definitions_scope",
  flag=OCR + "; words lost at page break (presumably 'independent contractor and not as an'); literal quote reads the opposite")
R(25, "380:7",
  "Company shall have the exclusive right to control all details and day-to-day operations relative to the Land and any improvements thereon and shall be solely responsible for the acts and omissions of its officers, agents, servants, employees, contractors, subcontractors, licensees and invitees.",
  "regulative", "Company", "developer", "shall", "control operations and bear responsibility for its personnel",
  "operations; responsibility for acts", "R6_security_remedy", beneficiary="City")
R(25, "380:7",
  "Company acknowledges that the doctrine of respondeat superior will not apply as between the City licensees, and invitees.The Parties agree that nothing in this Agreement will be construed as the creation of a partnership or joint enterprise between the City and Company.",
  "constitutive", "both", "both", "none", "disclaim respondeat superior, partnership and joint enterprise",
  "legal relationship", "R9_definitions_scope", flag=OCR + "; one line lost")
ind = R(25, "380:8",
        "CITY,ITS OFFICERS,AGENTSSERVANTSANDEMPLOYEES, HARMLESSAGAINSTANYANDALLCLAIMS,LAWSUITS,ACTIONS, COSTSANDEXPENSESOFANYKIND,INCLUDING,BUTNOTLIMITED TO,THOSEFORPROPERTYDAMAGEORLOSSAND/ORPERSONAL INJURY,INCLUDINGDEATH,THATMAYARISEOUTOFORBE OCCASIONEDBY(i)COMPANY'SBREACHOFANYOFTHETERMSOR OMISSIONORINTENTIONALMISCONDUCTOFCOMPANY,ITS OFFICERS,AGENTS,ASSOCIATES,EMPLOYEES,CONTRACTORSOR SUBCONTRACTORS,RELATEDTOTHELAND,IMPROVEMENTSON THELAND,INCLUDINGTHEPROJECTIMPROVEMENTS,ANDANY PERFORMANCEOFTHISAGREEMENT.",
        "regulative", "Company", "developer", "shall", "indemnify and hold City harmless for breach, negligence, misconduct",
        "indemnity", "R6_security_remedy", beneficiary="City", enforcer="City",
        flag=OCR + "; opening ('COMPANY ... SHALL ... DEFEND, INDEMNIFY AND HOLD THE') and several lines lost; deontic inferred from the parallel City clause")
R(25, "380:8",
  "NOTWITHSTANDINGTHE FOREGOING,THECOMPANYSHALLNOT,HOWEVER,BEREQUIRED TOINDEMNIFYTHECITYAGAINSTCLAIMSCAUSEDBYTHECITY'S SOLENEGLIGENCEORWILLFULMISCONDUCT,ANDIFTHECITY INCURSCLAIMSTHATARECAUSEDBYTHECONCURRENTFAULT ORNEGLIGENCEOFCOMPANYANDTHECITY,THECOMPANY'S TOTALCLAIMSEQUIVALENTTOTHECOMPANY'SOWN LAWSOFTHESTATEOFTEXAS.",
  "regulative", "Company", "developer", "shall_not", "exclude City sole fault; limit to Company's share of fault",
  "indemnity limits", "R6_security_remedy", parent=ind, flag=OCR)
cind = R(25, "380:8",
         "TOTHEEXTENTALLOWABLEBYTEXASLAW;CITYHEREBY OFFICERS,AGENTS,AFFILIATESANDEMPLOYEES,FROMAND AGAINSTANYANDALLCLAIMS,LAWSUITS,ACTIONS,COSTSAND EXPENSESOFANYKIND,INCLUDING,BUTNOTLIMITEDTOTHOSE FORPROPERTYDAMAGEORLOSSAND/ORPERSONALINJURY, INCLUDINGDEATH,THATMAYRELATETO,ARISEOUTOFORBE OCCASIONEDBYi)THECITY'SBREACHOFANYOFTHETERMSOR PROVISIONSOFTHISAGREEMENTOR(ii)ANYNEGLIGENTACTOR OFFICERS,SERVANTS,AGENTS,ASSOCIATES,EMPLOYEES, IMPROVEMENTSONTHELAND,INCLUDINGTHEPROJECT THEREON,OROTHERWISETOTHEPERFORMANCEOFTHIS AGREEMENT.",
         "regulative", "City", "city", "shall", "release/hold Company harmless for City breach or negligence, to extent Texas law allows",
         "release / indemnity", "R6_security_remedy", beneficiary="Company", legal="to the extent allowable by Texas law",
         flag=OCR + "; operative verb lost ('RELEASES ... AND HOLDS HARMLESS COMPANY' presumed)")
R(26, "380:8",
  "NOTWITHSTANDINGTHEFOREGOING,THECITY SHALL NOT,HOWEVER,BE REQUIRED TO INDEMNIFY THE COMPANYAGAINSTCLAIMSCAUSEDBYTHECOMPANY'SSOLE NEGLIGENCEORWILLFULMISCONDUCT,ANDIFTHECITYINCURS NEGLIGENCEOFCOMPANYANDTHECITY,THECITY'SOBLIGATION EQUIVALENTTOTHECITY'SOWNPERCENTAGEOF RESPONSIBILITYINACCORDANCEWITHTHELAWSOFTHESTATE OF TEXAS.",
  "regulative", "City", "city", "shall_not", "exclude Company sole fault; limit to City's share of fault",
  "indemnity limits", "R6_security_remedy", parent=cind, flag=OCR)

a101 = R(27, "380:10.1",
         "rights or obligations under this Agreement, in whole or in part, to an Affiliate, future owner of all or a portion of the Land or lessee of all or a portion of the Land or Project Improvements without the consent of the City, but upon written notice to the City",
         "regulative", "Company", "developer", "may", "assign to Affiliates, future owners or lessees without City consent, on notice",
         "assignment", "R8_governance", beneficiary="Company", cond="written notice to the City", flag=OCR + "; opening words garbled ('Company may assign ... its')")
R(27, "380:10.1",
  "(and upon such assignment the assigning entity shall be relieved of its covenants, commitments and obligations hereunder to the extent of the rights and obligations so assigned).",
  "constitutive", "Company", "developer", "none", "release assignor from assigned obligations",
  "assignor release", "R8_governance", parent=a101, beneficiary="Company")
R(27, "380:10.2",
  "whole or in part, to a financial institution or other lender for purposes of granting a Mortgage in the Land and/or improvements thereon without the consent of the City, but upon written notice to the City.",
  "regulative", "Company", "developer", "may", "collaterally assign to lenders without City consent, on notice",
  "collateral assignment", "R8_governance", beneficiary="Company / lender", cond="written notice to the City",
  flag=OCR + "; opening words lost")
R(27, "380:10.3",
  "assigned remains a lessee, or its substantial equivalent, Company may transfer fee simple title to the Land to a third party and continue to exercise its rights and obligations under this Agreement, including but not limited to the rights to receive Property Tax Grants hereunder, and may choose to retain its rights and obligations under this Agreement (in lieu of an assignment).",
  "regulative", "Company", "developer", "may", "sell-leaseback Land yet keep rights incl. grants",
  "sale/leaseback", "R8_governance", beneficiary="Company", cond="Company or assignee remains lessee",
  flag=OCR + "; opening words lost")
a104 = R(27, "380:10.4",
         "Except as otherwise provided by Sections 10.1, 10.2 and 10.3 herein, s obligations under this Agreement to any other person or entity without the consent of the City Council, which consent shall not be unreasonably withheld, conditioned or delayed, but conditioned on: (i) the prior approval of the assignee or successor and finding by the City Council that the proposed assignee or successor is financially capable of meeting the terms and conditions of this Agreement and (i) prior execution by the proposed assignee or successor of a written agreement with the City under which the proposed assignee or successor agrees to assume and be bound by all covenants and obligations of Company under this Agreement.",
         "regulative", "Company", "developer", "shall_not", "not assign to others without City Council consent",
         "assignment", "R8_governance", beneficiary="City",
         cond="City Council finding of financial capability; assumption agreement",
         constraint="consent not unreasonably withheld, conditioned or delayed",
         remedy="termination 10 days after notice, following failure to cure", flag=OCR + "; opening words garbled ('Company may not assign its rights or')")
R(27, "380:10.4",
  "10.3 without the City Council's prior consent shall constitute grounds for termination of this Agreement following ten (1o) calendar days after receipt of written notice from the City to Company (provided that the City shall only be entitled to send such termination notice after Company's failure to cure within the deemed \"Company\" for all purposes under this Agreement.",
  "regulative", "City", "city", "may", "terminate for unauthorized assignment after cure failure and 10-day notice",
  "termination", "R6_security_remedy", parent=a104, beneficiary="City", cond="unconsented assignment, uncured",
  q=Q("stated", "10", "days", "per_event"), t=T(start_event="receipt of written termination notice", deadline_complete="ten (1o) calendar days", frequency="per_event"),
  enforcer="City", flag=OCR + "; one line lost; the final words ('...deemed Company') belong to the successor clause")

est = R(28, "380:11",
        "Upon written request by Company to the City, the City will provide Company with a certificate stating, as of the date of the certificate, (i) whether this Agreement is in full force and effect and, if Company is in breach of this Agreement, the nature of the breach and the curative action required to cure the same; (ii) a statement as to whether this Agreement has been amended and, if so, the identity of each amendment; and (ii) any other factual matters reasonably requested that relate to this Agreement.",
        "regulative", "City", "city", "shall", "issue estoppel certificate on Company request",
        "estoppel certificate", "R5_information_verification", beneficiary="Company", cond="written request by Company",
        t=T(frequency="per_event"))
R(28, "380:11",
  "The City Manager or its authorized designee may execute, after review as to form by the City Attorney's Office, on behalf of the City, any estoppel certificate requested by the Company that is consistent with this Section 11.",
  "regulative", "City Manager", "city", "may", "authorize City Manager to sign estoppel certificates",
  "estoppel certificate", "R5_information_verification", parent=est, constraint="City Attorney review as to form")
R(28, "380:11",
  "The City acknowledges that an estoppel certificate may be relied upon by transferees or successors in interest to the Company and by Mortgagees holding an interest in the Land.",
  "constitutive", "City", "city", "none", "allow successors and Mortgagees to rely on estoppels",
  "estoppel certificate", "R9_definitions_scope", parent=est, beneficiary="transferees, successors, Mortgagees")
R(28, "380:12",
  "This Agreement will be subject to all applicable federal, state and local laws, ordinances, rules and regulations.",
  "constitutive", "both", "both", "none", "Agreement subject to applicable laws",
  "legal compliance", "R8_governance", legal="applicable federal, state and local law")
imm = R(28, "380:13",
        "Consequently, the City unconditionally and irrevocably waives all claims of sovereign and governmental immunity which it may have (including, but not limited to, immunity from suit and immunity to liability), if any, to the extent, but only to the extent, that a waiver is necessary to enforce specific performance of this Agreement (including all of the remedies provided under this Agreement) and to give full effect to the intent of the Parties under this Agreement.",
        "regulative", "City", "city", "shall", "waive immunity to extent needed to enforce Agreement",
        "sovereign and governmental immunity", "R6_security_remedy", beneficiary="Company",
        flag="section number '13.' lost in OCR (heading 'LIMITED WAIVER OF IMMUNITY' sits between 12 and 14)")
R(28, "380:13",
  "Notwithstanding the foregoing, the waiver contained herein shall not waive any immunities that the City may have with respect to claims of injury to persons or property, which claims shall be subject to all of their respective immunities and to the provisions of the Texas Tort Claims Act.",
  "constitutive", "City", "city", "none", "preserve City tort immunities",
  "tort immunity", "R6_security_remedy", parent=imm, legal="Texas Tort Claims Act")
R(28, "380:13",
  "Further, the waiver of immunity herein is not enforceable by any party not a Party to this Agreement.",
  "constitutive", "City", "city", "none", "limit immunity waiver to the Parties",
  "immunity waiver", "R6_security_remedy", parent=imm)

# ============================ 14. ADDITIONAL PROVISIONS (p28-31) ============================
R(29, "380:14.1",
  "The City acknowledges that as of the Effective Date Company's proposed land use is consistent with and allowed pursuant to the C-4 (Commercial District) zoning classification of the Land. Moreover, the current Comprehensive Plan provides that uses consistent with this zoning classification are the most appropriate for the Land.",
  "constitutive", "City", "city", "none", "acknowledge data center use allowed under C-4 zoning and Plan",
  "zoning consistency", "R8_governance", beneficiary="Company", legal="Title 20 (Zoning), C-4; Plan El Paso Comprehensive Plan")
R(29, "380:14.1",
  "In the event that the City receives any request for a residential zoning classification within 250 feet of the Land, the City will",
  "regulative", "City", "city", "shall", "(OCR-truncated) act on residential rezoning requests within 250 ft of Land",
  "residential rezoning requests near the Land", "R8_governance", beneficiary="Company",
  cond="request for residential zoning within 250 feet of the Land", q=Q("stated", "250", "feet", "other"),
  t=T(frequency="per_event"), flag=OCR + "; the City's promised action is lost (likely notify Company / oppose) - buffer protects the data center from residential encroachment")
R(29, "380:14.2",
  "The City represents to the Company that no Applicable City Rule conflicts with the provisions of this Agreement.",
  "constitutive", "City", "city", "none", "represent no City rule conflicts with Agreement",
  "Applicable City Rules", "R8_governance", beneficiary="Company")
R(29, "380:14.2",
  "The City shall not add or modify any Applicable City Rule, including any zoning, land use or building regulation, with Land, the Company or the data center industry or in a manner that adversely affects the Project, the Land or the data center industry.",
  "regulative", "City", "city", "shall_not", "not adopt rules targeting or adversely affecting Project or data centers",
  "Applicable City Rules", "R8_governance", beneficiary="Company", flag=OCR + "; one line lost")
R(29, "380:14.3",
  "During the Term, the City shall expedite the review and any response to the permits, approvals, maps, plans, inspections, applications and other requests in connection with the Land and Project Improvements (including staff review processing and actions by any boards and commissions).",
  "regulative", "City", "city", "shall", "expedite all Project permit reviews and inspections",
  "permit review", "R8_governance", beneficiary="Company", t=T(duration="Term"))
R(29, "380:14.3",
  "The City shall appoint an appropriate staff member with knowledge and experience in the relevant subject area dedicated to the prompt review of any and all plans and the prompt performance of any and all inspections required for the design, construction, development and occupancy of the Project Improvements (or portion thereof), and",
  "regulative", "City", "city", "shall", "appoint dedicated staff member for prompt reviews and inspections",
  "dedicated staff member", "R8_governance", beneficiary="Company", flag=OCR + "; sentence end lost")
R(29, "380:14.4",
  "City staff shall not during the Term recommend or support any new Taxes that are applicable solely to the Project, the Company, the Land, operators of intent to specifically or inequitably target the Project, the Company, the Land or the data center industry.",
  "regulative", "City staff", "city", "shall_not", "not recommend or support new Taxes targeting Project or data centers",
  "new Taxes", "R4_fiscal_cost_sharing", beneficiary="Company", t=T(duration="Term"), flag=OCR + "; one line lost")
R(29, "380:14.5",
  "The City represents to the Company that as of the Effective Date: (i) the Existing Zoning applies to the Property pursuant to Ordinance No. 019573 approved by the City Council on December 5, 2023, an ordinance validly adopted by the City Council in accordance with applicable law; and (i) electronic data management businesses, corporate campuses, offices, and research and development uses are permitted uses under the Existing Zoning.",
  "constitutive", "City", "city", "none", "represent data center uses permitted under existing zoning",
  "Existing Zoning", "R8_governance", beneficiary="Company", legal="Ordinance No. 019573")
R(29, "380:14.5",
  "The Company has the vested right to develop and operate the Project pursuant to Chapter 245 of the Texas Local Government Code, including the right to maintain, remodel, thereof (including any equipment used in operating the Project) throughout the Term for any reason, including in the event of damage, destruction or obsolescence of the Project or any portion thereof (including any equipment used in operating the Project).",
  "constitutive", "City", "city", "none", "confirm Company's vested rights to develop, rebuild and replace",
  "vested rights", "R8_governance", beneficiary="Company", legal="Texas Local Government Code Chapter 245", flag=OCR + "; one line lost")
R(30, "380:14.5",
  "To the extent that the Project or any portion thereof (including any equipment used in operating the Project) is remodeled, renovated, rehabilitated, rebuilt, replenished or replaced, the Company may locate the Project or any portion thereof (including any equipment used in operating the Project) anywhere on the Land and still be eligible for the Property Tax Grants hereunder.",
  "regulative", "Company", "developer", "may", "relocate rebuilt/replaced Project anywhere on Land, keep grants",
  "Project location", "R8_governance", beneficiary="Company")
R(30, "380:14.7",
  "The City acknowledges that the Company is exploring (but shall not be obligated to pursue) options to use alternative energy sources, including solar panels, geothermal cooling and wind energy, to operate the Project or a portion thereof.",
  "constitutive", "Company", "developer", "none", "note optional exploration of solar, geothermal, wind; no obligation",
  "alternative energy", "R1_physical_mitigation", beneficiary="unstated",
  flag="expressly non-binding - no renewable energy or cooling commitment in this Agreement")
R(30, "380:14.7",
  "The City represents to the Company that such alternative energy sources are permitted uses on the Land under the Applicable City Rules.",
  "constitutive", "City", "city", "none", "represent alternative energy uses permitted on Land",
  "alternative energy permissibility", "R8_governance", beneficiary="Company")
R(30, "380:14.8",
  "The City has taken all required actions with respect to the Project Approvals indicated on Exhibit \"E\".",
  "constitutive", "City", "city", "none", "confirm Project Approvals completed",
  "Project Approvals", "R8_governance", beneficiary="Company", xref="380:Exh.E")
pa = R(30, "380:14.8",
       "The City shall assist and cooperate in good faith with the Company in connection with obtaining any other City approvals, permits, and similar documents, as may be necessary or desirable in connection with the development or operation of the Project.",
       "regulative", "City", "city", "reasonable_efforts", "cooperate in good faith on other City approvals",
       "City approvals and permits", "R8_governance", beneficiary="Company")
R(30, "380:14.8",
  "If City action is required in connection with obtaining any such approvals, permits, or other documents, the City shall take final action within ten (1o) Business Days following its receipt of each such request; provided that such period shall be tolled for any period during which the City is awaiting revisions or additional information from the Company that are necessary to complete the City process.",
  "regulative", "City", "city", "shall", "take final action on City approvals within 10 Business Days",
  "final action on requests", "R8_governance", parent=pa, beneficiary="Company", cond="City action required",
  exception="tolled while awaiting Company revisions/information", q=Q("stated", "10", "days", "per_event"),
  t=T(start_event="receipt of request", deadline_complete="ten (1o) Business Days", frequency="per_event"),
  flag="unit is Business Days")
R(30, "380:14.9",
  "No ordinance, resolution, policy or other measure enacted after the Effective Date that relates directly or indirectly to the Project or to fees associated with or the timing, sequencing or phasing of the development or construction of the Project shall apply to the Property or this Agreement, unless it is (i) reasonably found by the City to be necessary to the public health and safety of the residents of the City and (i) generally applicable on a City-wide basis (except to the extent necessary in the event of a natural disaster).",
  "constitutive", "City", "city", "shall_not", "shield Project from later ordinances, moratoria or fee changes",
  "later-enacted measures", "R8_governance", beneficiary="Company",
  exception="measures necessary for public health and safety and generally applicable City-wide")
oa = R(31, "380:14.10",
       "The City shall assist and cooperate in good faith with the Company in connection with obtaining any (i) approvals and permits from other governmental or quasi-governmental agencies having jurisdiction over the Land or the Project, and (i) similar documents and instruments from third parties, as may be Project.",
       "regulative", "City", "city", "reasonable_efforts", "cooperate in good faith on other agency and third-party approvals",
       "other approvals", "R8_governance", beneficiary="Company", flag=OCR + "; one line lost")
R(31, "380:14.10",
  "If City action is required in connection with obtaining any such approvals, permits, documents or instruments, the City shall take final action within ten (1o) Business Days following its receipt of each such request; provided that such period shall be tolled for any period during which the City is awaiting revisions or additional information from the Company that are necessary to complete the City process.",
  "regulative", "City", "city", "shall", "take final action on other approvals within 10 Business Days",
  "final action on requests", "R8_governance", parent=oa, beneficiary="Company", cond="City action required",
  exception="tolled while awaiting Company revisions/information", q=Q("stated", "10", "days", "per_event"),
  t=T(start_event="receipt of request", deadline_complete="ten (1o) Business Days", frequency="per_event"), flag="unit is Business Days")
R(31, "380:14.11",
  "City represents and warrants that it has complied and covenants that it shall comply with all Applicable City Rules and applicable laws, including without limitation anti-corruption legislation, and that it has used and shall use only legitimate and ethical business practices.",
  "regulative", "City", "city", "shall", "comply with laws and use ethical business practices",
  "legal and ethical compliance", "R8_governance", beneficiary="Company")
R(31, "380:14.11",
  "The performance of any obligations under this Agreement does not require the Company to submit any bid or other obligations required by procurement laws and regulations of the City or other applicable law.",
  "constitutive", "none", "none", "none", "exempt Company from City procurement processes",
  "procurement", "R8_governance", beneficiary="Company", flag=OCR + "; one line lost")

# ============================ 16-30 ============================
R(32, "380:16",
  "In the event any action is brought by either Party hereto against the other Party, relating to or arising out of this Agreement, the transaction described herein or the enforcement hereof, the prevailing Party shall be entitled to recover from the other Party the reasonable attorneys' fees, costs and expenses incurred in connection with the prosecution or defense of such action, including, without limitation, the costs and fees incurred in connection with the enforcement or collection of any judgment obtained in any such proceeding.",
  "regulative", "non-prevailing Party", "both", "shall", "pay prevailing party's attorneys' fees and costs",
  "attorneys' fees", "R6_security_remedy", beneficiary="prevailing Party", payer="non-prevailing Party",
  cond="action between the Parties", t=T(frequency="per_event"))
R(32, "380:16",
  "The provisions of this Section 16 shall survive the termination of this Agreement and the judgment.",
  "constitutive", "both", "both", "none", "Section 16 survives termination and judgment",
  "survival", "R8_governance", flag=OCR + "; one line blank")
mtg = R(32, "380:17.1",
        "This Agreement shall not prevent or limit the Company from encumbering thereon, in any manner whatsoever by one or more Mortgages with respect to the construction, development, use or operation of the Project or any portion thereof.",
        "constitutive", "Company", "developer", "may", "allow Company to mortgage Land/improvements freely",
        "Mortgages", "R8_governance", beneficiary="Company", flag=OCR + "; one line lost")
R(32, "380:17.1",
  "The City acknowledges that Mortgagees may require certain interpretations and modifications of this Agreement. Upon the Company's request from time to time, the City shall meet with the Company and such Mortgagees to negotiate in good faith any such requests for interpretation or modification.",
  "regulative", "City", "city", "reasonable_efforts", "negotiate in good faith Mortgagee-requested modifications",
  "Agreement modifications", "R8_governance", parent=mtg, beneficiary="Company / Mortgagees", cond="Company request")
R(32, "380:17.1",
  "The City shall not consistent with the intent and purposes of this Agreement.",
  "regulative", "City", "city", "shall_not", "(OCR-truncated) not unreasonably refuse consistent Mortgagee modifications",
  "Agreement modifications", "R8_governance", parent=mtg, beneficiary="Company / Mortgagees", flag=OCR + "; middle of sentence lost")
R(32, "380:17.2",
  "A Mortgagee shall not have any obligation or duty to perform pursuant to the terms set forth in this Agreement.",
  "constitutive", "Mortgagee", "third_party", "none", "Mortgagees have no performance duties",
  "Mortgagee obligations", "R8_governance", beneficiary="Mortgagee")
mn = R(32, "380:17.3",
       "If requested in writing by a Mortgagee, the City shall deliver to such Mortgagee any notice of default delivered to the Company hereunder.",
       "regulative", "City", "city", "shall", "copy default notices to requesting Mortgagees",
       "notice of default", "R5_information_verification", beneficiary="Mortgagee", cond="written request by Mortgagee", t=T(frequency="per_event"))
R(32, "380:17.3",
  "Notwithstanding any statement to the contrary herein, a Mortgagee shall have the right, but not the obligation, to cure such default within one hundred twenty (120) days after such Mortgagee receives such notice, during which period the City shall not exercise any remedies hereunder.",
  "regulative", "Mortgagee", "third_party", "may", "Mortgagee may cure within 120 days; City remedies stayed",
  "cure of default", "R6_security_remedy", parent=mn, beneficiary="Mortgagee / Company",
  q=Q("stated", "120", "days", "per_event"), t=T(start_event="Mortgagee receives notice", deadline_complete="one hundred twenty (120) days", frequency="per_event"))
na = R(33, "380:17.4",
       "If this Agreement is terminated with respect to a portion of the Land by reason of any default by the Company or as a result of a bankruptcy proceeding of the Company, or if this Agreement is disaffirmed by a receiver, liquidator or trustee for the Company or its property, then the City, if requested by a Mortgagee, shall negotiate in good faith, with the most senior requesting Mortgagee, a new agreement for the Project as to such portion of the Land.",
       "regulative", "City", "city", "reasonable_efforts", "negotiate new agreement with senior Mortgagee after termination",
       "new agreement", "R8_governance", beneficiary="Mortgagee", cond="termination for default/bankruptcy or disaffirmance, and Mortgagee request")
R(33, "380:17.4",
  "This Agreement does not require any Mortgagee or the City to enter into a new agreement pursuant to this Section 17.4.",
  "constitutive", "both", "both", "none", "no duty to conclude new agreement",
  "new agreement", "R8_governance", parent=na)
R(34, "380:18",
  "If any law is enacted after the Effective Date that prohibits either Party from materially performing its duties and obligations under this Agreement or that affects the ability of Company to receive the Property Tax Grants hereunder, the Parties agree to meet and confer in good faith for a period of no less than thirty (30) and no more than ninety (9o) days to seek to effectuate an amendment to this Agreement that preserves, to the extent reasonably possible, the original intentions of the Parties under this Agreement, with the understanding that this Agreement cannot be amended without the approval of the City Council.",
  "regulative", "both", "both", "reasonable_efforts", "meet and confer 30-90 days to amend after adverse change in law",
  "amendment after change in law", "R7_contingent_adaptation", beneficiary="Company",
  cond="new law prohibits performance or affects Company's receipt of grants",
  q=Q("stated", "30", "days", "per_event", value2="90", value2_meaning="maximum days of meet-and-confer"),
  t=T(start_event="enactment of conflicting law", duration="30 to 90 days", frequency="per_event"),
  subtype="other", flag="first sentence of Section 18 (severability) is boilerplate and not coded")
R(35, "380:19",
  "Company may designate any trade secrets or confidential business information included in any report or other writing delivered to City pursuant to or in connection with thisAgreement by any method intended to clearly set apart the specific material that Company claims to be either its trade secrets or confidential business information that, if released, would give an advantage to competitors or result in unfair competitive injury to Company (such information, whether specifically designated by Company or not, collectively, \"Confidential Business Information\").",
  "regulative", "Company", "developer", "may", "designate trade secrets and confidential business information",
  "Confidential Business Information", "R8_governance", beneficiary="Company",
  flag="'whether specifically designated by Company or not' - protection is not limited to designated material")
R(35, "380:19",
  "Unless or until the Texas Attorney General renders a final decision indicating that all or part of the information must be disclosed (after City opposes the release as described below), City shall redact or delete any Confidential Business Information from any records it makes available for inspection or of which it provides copies.",
  "regulative", "City", "city", "shall", "redact Confidential Business Information from released records",
  "Confidential Business Information", "R8_governance", beneficiary="Company", legal="Texas Public Information Act")
R(35, "380:19",
  "Project, City shall provide written notice of the same to Company, which notice shall include a copy of such request. Such notice shall also include instructions and deadline(s) for Company to make its argument of confidentiality to the Texas Attorney General.",
  "regulative", "City", "city", "shall", "notify Company of records requests within 2 Business Days, with copy",
  "notice of records request", "R8_governance", beneficiary="Company", cond="receipt of public records request",
  q=Q("stated", "2", "days", "per_event"), t=T(start_event="City's receipt of request", deadline_complete="within two (2) Business Days", frequency="per_event"),
  flag=OCR + "; the 'Within two (2) Business Days following City's receipt of' lead-in sits on the line above and one line is lost; quote starts after the gap")
R(35, "380:19",
  "City shall not allow inspection or provide copies of any such requested records until Company shall have had not less than 10 Business Days (following and excluding the day on which Company receives such notice) to determine whether to contest the right of any party to inspect or receive copies of such records.",
  "regulative", "City", "city", "shall_not", "withhold requested records at least 10 Business Days",
  "release of records", "R8_governance", beneficiary="Company", q=Q("stated", "10", "days", "per_event"),
  t=T(start_event="Company receives notice", duration="not less than 10 Business Days", frequency="per_event"))
R(35, "380:19",
  "Additionally, upon such a request for public records and within the time periods required pursuant to the Texas Public Information Act (\"TPIA\"), City shall submit a brief to the Texas Attorney General's Office opposing the release of any Confidential Business Information and identifying the basis for any claimed exceptions under the TPIA;",
  "regulative", "City", "city", "shall", "brief Attorney General opposing release of Company information",
  "brief to Attorney General", "R8_governance", beneficiary="Company", t=T(deadline_complete="within TPIA time periods", frequency="per_event"),
  legal="Texas Public Information Act")
R(35, "380:19",
  "provided, however, nothing herein shall prevent or limit Company's right to claim any exemption from disclosure it believes applicable directly to the Texas Attorney General.",
  "regulative", "Company", "developer", "may", "claim disclosure exemptions directly with Attorney General",
  "disclosure exemptions", "R8_governance", beneficiary="Company", legal="Texas Public Information Act")
R(35, "380:19",
  "City shall not allow inspection or provide copies of any Confidential Business Information unless and until the Texas Attorney General renders a final decision indicating that all or part of the information must be disclosed (after opposing the release of such information as described above and pursuant to the processes outlined in the TPIA).",
  "regulative", "City", "city", "shall_not", "withhold Confidential Business Information absent AG final decision",
  "Confidential Business Information", "R8_governance", beneficiary="Company", legal="Texas Public Information Act")
R(35, "380:19",
  "Any such action to enjoin the release of Confidential Business Information may be brought in the name of Company or City.",
  "regulative", "both", "both", "may", "sue to enjoin release in Company's or City's name",
  "injunction against release", "R6_security_remedy", beneficiary="Company")
R(35, "380:19",
  "The costs, damages, if any, and attorneys' fees in any proceeding commenced by Company or at its request by City to prevent or enjoin the release of Confidential Business Information in any public records relating to this Agreement or the Project shall be borne by Company.",
  "regulative", "Company", "developer", "shall", "bear costs of proceedings to block disclosure",
  "costs of confidentiality proceedings", "R6_security_remedy", beneficiary="City", payer="Company", t=T(frequency="per_event"))
R(35, "380:20",
  "The Parties will do all things reasonably necessary or appropriate to carry out the objectives, terms and provisions of this Agreement and to aid and assist each other in carrying out such objectives, terms and provisions, including without limitation, the City facilitating approval of City permits, documents, and other instruments as may be reasonably necessary in carrying out such objectives.",
  "regulative", "both", "both", "reasonable_efforts", "assist each other; City facilitates City permits",
  "mutual assistance", "R8_governance", beneficiary="both")
dn = R(35, "380:20",
       "through good faith negotiations between authorized representatives of both Parties.",
       "regulative", "both", "both", "reasonable_efforts", "negotiate disputes in good faith",
       "dispute resolution", "R6_security_remedy", flag=OCR + "; opening of sentence ('In case of any disputes arising ... the Parties will first attempt to resolve') partly lost")
R(35, "380:20",
  "If necessary, both Parties agree to submit a dispute to a non-binding mediation.",
  "regulative", "both", "both", "shall", "submit unresolved disputes to non-binding mediation",
  "mediation", "R6_security_remedy", parent=dn, cond="if necessary", t=T(frequency="per_event"))
R(35, "380:20",
  "If a dispute cannot be resolved through non-binding mediation, either Party may pursue any available legal remedies in any court of competent jurisdiction that satisfies the requirements of Section 16, or, if both Parties mutually agree, the dispute may be submitted to binding arbitration in accordance with procedures to which both Parties agree.",
  "regulative", "both", "both", "may", "litigate or, by agreement, arbitrate after mediation fails",
  "litigation / arbitration", "R6_security_remedy", parent=dn, cond="mediation fails", xref="380:16")
R(36, "380:21",
  "The City Council, after conducting a duly-noticed public meeting, adopted a resolution on December 4, 2023, effective immediately upon adoption, which resolution (i) confirmed the City Council's approval of this Agreement and the City Council's finding that the provisions of this Agreement are consistent with the Comprehensive Plan and the Applicable City Rules and (ii) authorized the execution of this Agreement.",
  "constitutive", "City Council", "city", "none", "record Council resolution approving and authorizing Agreement",
  "City Council resolution (Dec 4, 2023)", "R8_governance", xref="380:Exh.E(2)",
  flag="resolution itself is not bundled in this document")
R(36, "380:21",
  "The City represents and warrants to the Company that (a) the City has the full power and authority to enter into this Agreement and to perform its obligations hereunder, (b) this Agreement is a valid and binding obligation, enforceable against the City in accordance with the terms hereof and (c) the execution and delivery of this Agreement has been validly authorized by all necessary governmental or other action and does not conflict",
  "constitutive", "City", "city", "none", "warrant City authority, enforceability and authorization",
  "City authority", "R8_governance", beneficiary="Company", flag=OCR + "; sentence end lost")
R(36, "380:22",
  "The provisions and conditions of this Agreement are solely for the benefit of the Parties, including any successor or permitted assign of Company, and are not intended to create any rights, contractual or otherwise, to any other person or entity.",
  "constitutive", "both", "both", "none", "deny third-party rights under Agreement",
  "third-party rights", "R6_security_remedy")
fmr = R(36, "380:23",
        "It is expressly understood and agreed by the Parties to this Agreement that, except for payments of Property Tax Grants rightfully due hereunder, if the performance of any obligations hereunder is delayed by reason of Force Majeure, the Party so obligated or permitted shall be excused from doing or performing the same during such period of delay, so that the time period applicable to such design or construction requirement and the completion deadline shall be extended for a period of time equal to the period such Party was delayed;",
        "constitutive", "both", "both", "none", "excuse and extend deadlines for Force Majeure delay (not grant payments)",
        "performance deadlines", "R7_contingent_adaptation", cond="performance delayed by Force Majeure",
        exception="payments of Property Tax Grants rightfully due", t=T(duration="equal to the period of delay", frequency="per_event"),
        subtype="force_majeure", xref="380:2(Force Majeure)")
R(36, "380:23",
  "provided, however, in all cases, only to the extent that the Party claiming Force Majeure (1) did not cause such Force Majeure condition, and (2) throughout the pendency of such Force Majeure condition, utilizes commercially reasonable efforts to minimize the impact and delays caused by such Force Majeure condition.",
  "regulative", "Party claiming Force Majeure", "both", "reasonable_efforts", "mitigate Force Majeure delay; no relief if self-caused",
  "Force Majeure mitigation", "R7_contingent_adaptation", parent=fmr, subtype="force_majeure")
R(37, "380:26",
  "Notwithstanding anything to the contrary herein, this Agreement shall not be amended unless executed in writing by both Parties and approved by the City Council.",
  "regulative", "both", "both", "shall_not", "amend only in writing with City Council approval",
  "amendments", "R8_governance", flag="entire-agreement sentences of Section 26 are boilerplate and not coded")
R(37, "380:27",
  "EACH PARTYHEREBYWAIVES,TOTHE FULLEST EXTENT DEMAND,ACTION OR CAUSE OF ACTION (I) ARISING UNDER THIS AGREEMENT OR (II)IN ANY WAY CONNECTED WITH OR RELATED OR",
  "regulative", "both", "both", "shall_not", "waive jury trial for Agreement claims",
  "jury trial", "R6_security_remedy", flag=OCR + "; lines lost; coded for consistency with road DA (elpaso-806)")
R(38, "380:29",
  "Neither the Land nor any improvements thereon are owned or leased by any member of the City Council or any member of the City Planning and Zoning Commission.",
  "constitutive", "none", "none", "none", "represent no Council/Commission member owns or leases the Land",
  "conflicts of interest", "R8_governance")
R(38, "380:30",
  "This Agreement does not abrogate any rights established or preserved by any applicable law, or by the Water and Wastewater Agreement or by any other agreement or contract executed by the City and the Company or an Affiliate in connection with the Project, or that have vested or may vest pursuant to common law or otherwise.",
  "constitutive", "both", "both", "none", "preserve rights under Water and Wastewater Agreement and other contracts",
  "other vested rights", "R8_governance", beneficiary="Company", xref="Water and Wastewater Agreement (EPWater)",
  flag="water/wastewater service and infrastructure terms live in a separate EPWater agreement not in this document; no water-use limits here")

# ============================ Exhibits ============================
R(45, "380:Exh.B(1)",
  "Initial Completion Report to be accompanied by invoices and proof of payment for dollars reported necessary to properly document the above referenced totals.",
  "regulative", "Company", "developer", "shall", "attach invoices and proof of payment to Initial Completion Report",
  "supporting documentation", "R5_information_verification", parent=icr, beneficiary="City",
  verification="self_report", xref="380:4.4.1", flag="form note; 'to be accompanied' coded as shall")
R(49, "380:Exh.D(1)",
  "Subsequent Investment Report to be accompanied by invoices and proof of payment for any dollars reported necessary toproperly document the above referenced totals.",
  "regulative", "Company", "developer", "shall", "attach invoices and proof of payment to Subsequent Investment Report",
  "supporting documentation", "R5_information_verification", parent=sir, beneficiary="City",
  verification="self_report", xref="380:4.4.3", flag="form note; 'to be accompanied' coded as shall")

# ============================ write ============================
with open(OUT / "elpaso_380.jsonl", "w", encoding="utf-8") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")

TITLES = {
    "380:2(Annual Area Median Wage)": "Definitions - Annual Area Median Wage", "380:2(Annual Payment Date)": "Definitions - Annual Payment Date",
    "380:2(Commencement of Construction)": "Definitions - Commencement of Construction",
    "380:2(Commencement of Vertical Construction)": "Definitions - Commencement of Vertical Construction (head lost)",
    "380:2(Company's Proportionate Share)": "Definitions - Company's Proportionate Share", "380:2(Completion Date)": "Definitions - Completion Date",
    "380:2(Completion Deadline)": "Definitions - Completion Deadline", "380:2(Construction Costs)": "Definitions - Construction Costs",
    "380:2(First Grant Year)": "Definitions - First Grant Year", "380:2(Force Majeure)": "Definitions - Force Majeure",
    "380:2(Full-Time Job)": "Definitions - Full-Time Job", "380:2(Initial Project Improvements)": "Definitions - Initial Project Improvements",
    "380:2(Investment)": "Definitions - Investment", "380:2(Land)": "Definitions - Land", "380:2(Personal Property)": "Definitions - Personal Property",
    "380:2(Phase)": "Definitions - Phase (max 5)", "380:2(Property Tax Revenues)": "Definitions - Property Tax Revenues",
    "380:2(Regional Resident(s))": "Definitions - Regional Resident(s)",
    "380:2(Stan Roberts Sr. Avenue Improvements)": "Definitions - Stan Roberts Sr. Avenue Improvements",
    "380:2(Subsequent Phase)": "Definitions - Subsequent Phase", "380:2(Twelve-Month Period)": "Definitions - Twelve-Month Period",
    "380:3": "Term", "380:4.1": "Investment Commitment and Use", "380:4.2": "Phasing; Timing of Development",
    "380:4.3": "Employment Commitment", "380:4.4.1": "Initial Completion Report", "380:4.4.2": "Employment Report",
    "380:4.4.3": "Subsequent Investment Report", "380:4.5": "El Paso Companies and M/WBE Companies",
    "380:4.6.1": "Stan Roberts Sr. Avenue Improvements - construction and Maximum Reimbursement Amount",
    "380:4.6.2": "Road - Disbursement Request, acceptance, payment", "380:4.6.3": "Road - TxDOT coordination",
    "380:4.6.4": "Road - no public bidding", "380:4.6.5": "Road - no condition on Project approvals",
    "380:4.6.6": "Road - rights-of-way", "380:4.7": "Inspections of Land and Project Improvements",
    "380:5.1.1": "Property Tax Grants - Initial Project Improvements", "380:5.1.2": "Property Tax Grants - Subsequent Phases",
    "380:5.2": "Appropriation of Funds", "380:5.3": "Waiver of Fees; No Parkland Dedication",
    "380:6.1": "Failure to Meet Investment Commitment", "380:6.2": "Failure to Timely Commence Construction",
    "380:6.3": "Failure to Meet Employment Commitment", "380:6.3.1": "Jobs 41-49: sliding grant reduction",
    "380:6.3.2": "Jobs 40 or fewer: no grant", "380:6.4": "Failure to Pay City Taxes", "380:6.5": "Foreclosure",
    "380:6.6": "Failure to Submit Reports", "380:6.7": "Knowing Employment of Undocumented Workers (clawback)",
    "380:6.8": "Failure to Construct Stan Roberts Sr. Avenue Improvements", "380:6.9": "General Breach",
    "380:6.10": "City's Sole Remedy", "380:6.11": "Mutual Waiver of Consequential Damages", "380:6.12": "No Cross-Defaults",
    "380:7": "Independent Contractor", "380:8": "Indemnification and Release", "380:10.1": "Assignment - Affiliates, owners, lessees",
    "380:10.2": "Collateral Assignment", "380:10.3": "Sale/Leaseback", "380:10.4": "Other Assignment",
    "380:11": "Estoppel Certificate", "380:12": "Compliance with Laws", "380:13": "Limited Waiver of Immunity",
    "380:14.1": "Future Land Uses and Zoning", "380:14.2": "Changes in Applicable City Rules", "380:14.3": "Expedited Permitting",
    "380:14.4": "New Taxes", "380:14.5": "Entitlement to Develop", "380:14.7": "Alternative Energy", "380:14.8": "Project Approvals",
    "380:14.9": "Moratoria or Interim Control Ordinances", "380:14.10": "Other Approvals",
    "380:14.11": "Ethical Business Practices; No Procurement Process", "380:16": "Venue; Attorneys' Fees (fees and survival coded)",
    "380:17.1": "Mortgages", "380:17.2": "Mortgagee Not Obligated", "380:17.3": "Mortgagee Notice and Cure Rights",
    "380:17.4": "Disaffirmation", "380:18": "Severability; Conflicting Law (change-in-law coded)", "380:19": "Confidential Information",
    "380:20": "Mutual Assistance; Dispute Resolution", "380:21": "City Procedures and Actions", "380:22": "No Third Party Rights",
    "380:23": "Force Majeure", "380:26": "Entirety of Agreement (amendment clause coded)", "380:27": "Waiver of Jury Trial",
    "380:29": "Conflicts of Interest", "380:30": "Effect on Other Vested Rights",
    "380:Exh.B(1)": "Exhibit B - Initial Completion Report form, note (1)", "380:Exh.D(1)": "Exhibit D - Subsequent Investment Report form, note (1)",
}
sections = []
for r in rows:
    loc = r["locator"]
    if not sections or sections[-1]["locator"] != loc:
        if any(s["locator"] == loc for s in sections):
            next(s for s in sections if s["locator"] == loc)["rows"].append(r["stmt_id"])
            continue
        sections.append({"locator": loc, "title": TITLES.get(loc, loc), "rows": []})
    sections[-1]["rows"].append(r["stmt_id"])

DWT = "definition_without_threshold"
skipped = [
    {"locator": "380:title-preamble", "reason": DWT},
    {"locator": "380:Recital A", "reason": "recital"}, {"locator": "380:Recital B", "reason": "recital"},
    {"locator": "380:Recital C", "reason": "recital"}, {"locator": "380:Recital D", "reason": "recital"},
    {"locator": "380:Recital E", "reason": "recital"}, {"locator": "380:Recital F", "reason": "recital"},
    {"locator": "380:Recital G", "reason": "recital"}, {"locator": "380:NOW-THEREFORE", "reason": "boilerplate"},
    {"locator": "380:1", "reason": "boilerplate"}, {"locator": "380:2(intro)", "reason": DWT},
]
for term in ["380 Program", "Affiliate", "Applicable City Rules", "Business Day", "City Council", "City's Proportionate Share",
             "Comprehensive Plan", "Confidential Business Information", "Contract of Sale for the Land", "Data Center",
             "Effective Date", "El Paso Certified M/WBE Company", "El Paso Company(ies)", "Employment Commitment",
             "Employment Commitment Date", "Employment Report", "EPCAD", "Existing Zoning", "Grant Year",
             "Initial Completion Report", "Initial Project Improvements Boundary", "Mortgage", "Mortgagee", "Phase 1", "Project",
             "Project Approvals", "Project Improvements", "Property Tax Grants", "Reports", "State",
             "Subsequent Investment Report", "Subsequent Investment Threshold", "Subsequent Phase Boundary",
             "Tax Abatement Agreement", "Tax Account", "Tax Year", "Taxes", "Term", "TPIA", "Water and Wastewater Agreement"]:
    skipped.append({"locator": f"380:2({term})", "reason": DWT})
skipped += [
    {"locator": "380:4", "reason": "other:article heading only; content coded at 380:4.1-4.7"},
    {"locator": "380:4.4", "reason": "other:subsection heading only; content coded at 380:4.4.1-4.4.3"},
    {"locator": "380:4.6", "reason": "other:subsection heading only; content coded at 380:4.6.1-4.6.6"},
    {"locator": "380:5", "reason": "other:article heading only; content coded at 380:5.1.1-5.3"},
    {"locator": "380:5.1", "reason": "other:subsection heading only; content coded at 380:5.1.1-5.1.2"},
    {"locator": "380:6", "reason": "other:article heading only (number lost in OCR); content coded at 380:6.1-6.12"},
    {"locator": "380:9", "reason": "boilerplate"},
    {"locator": "380:10", "reason": "other:article heading only; content coded at 380:10.1-10.4"},
    {"locator": "380:14", "reason": "other:article heading only; content coded at 380:14.1-14.11"},
    {"locator": "380:14.6", "reason": "boilerplate"},
    {"locator": "380:15", "reason": "boilerplate"},
    {"locator": "380:17", "reason": "other:article heading only; content coded at 380:17.1-17.4"},
    {"locator": "380:24", "reason": "boilerplate"}, {"locator": "380:25", "reason": "boilerplate"},
    {"locator": "380:28", "reason": "boilerplate"}, {"locator": "380:signatures", "reason": "boilerplate"},
    {"locator": "380:Exh.index", "reason": "other:exhibit index page"},
    {"locator": "380:Exh.A", "reason": "other:legal description"},
    {"locator": "380:Exh.B", "reason": "other:blank report form (columns: calendar year, Construction Costs, Personal Property, total Investment); note (1) coded at 380:Exh.B(1)"},
    {"locator": "380:Exh.C", "reason": "other:blank employment report form (redacted employee no., start date, full-time Y/N, meets wage requirement Y/N; 50 lines); no additional obligation"},
    {"locator": "380:Exh.D", "reason": "other:blank report form (same columns as Exh.B for applicable Phase); note (1) coded at 380:Exh.D(1)"},
    {"locator": "380:Exh.E", "reason": "other:list of Project Approvals already taken (zoning Ord. 019573; Council resolutions Dec 4 and Dec 5, 2023); referenced by elpaso rows at 380:14.8 and 380:21"},
    {"locator": "380:Exh.F", "reason": "other:map and street cross-section drawing; no extractable obligations (referenced by 380:2(Stan Roberts Sr. Avenue Improvements) rows)"},
]
ledger = {
    "note": "elpaso_380.txt: Chapter 380 Economic Development Program Agreement, City of El Paso - Wurldwide LLC d/b/a Statue LLC (Project Seafox), executed Dec 2023, with Exhibits A-F (p1-53). No MOU, resolution or memo is bundled in this file. Row page = source page (no offset). Codebook v1.3. Heavy OCR line loss: many rows carry uncertainty_flag. Partial sections: 380:16 venue/governing-law sentences, 380:18 severability sentence and 380:26 entire-agreement sentences are boilerplate within coded sections. Section numbers 4.6.1, 6 and 13 are lost in OCR and inferred from cross-references/position.",
    "codebook_version": "v1.3",
    "sections": sections,
    "skipped": skipped,
}
listed = [s["locator"] for s in sections] + [s["locator"] for s in skipped]
dups = {x for x in listed if listed.count(x) > 1}
if dups:
    print("WARN ledger duplicates:", dups)
(OUT / "elpaso_380.ledger.json").write_text(json.dumps(ledger, indent=2, ensure_ascii=False), encoding="utf-8")
print("rows:", len(rows), "sections:", len(sections), "skipped:", len(skipped))
