# Builder for elpaso_312.jsonl / elpaso_312.ledger.json (Chapter 312 Tax Abatement Agreement, El Paso / Wurldwide LLC)
# Usage: python build_elpaso_312.py [offset]   (offset 0 = local pages for validation; 53 = final)
import json, re, sys
from pathlib import Path

SRC = Path(r"E:\DDid\sources\pdftext\elpaso_312.txt")
OUT = Path(__file__).parent
OFFSET = int(sys.argv[1]) if len(sys.argv) > 1 else 0
PID = "elpaso"

X380 = "cross-document reference to the Chapter 380 Program Agreement (coded separately in project elpaso); effect depends on that agreement"


def norm(s):
    s = s.replace("\u201c", '"').replace("\u201d", '"').replace("\u2019", "'").replace("\u2018", "'")
    s = s.replace("\u2013", "-").replace("\u2014", "-").replace("\u00a0", " ")
    s = re.sub(r"\s+", " ", s)
    return s.strip().lower()


def squash(s):
    return re.sub(r"[^a-z0-9$%]", "", s)


raw = SRC.read_text(encoding="utf-8", errors="ignore")
parts = re.split(r"=====PAGE (\d+)=====", raw)
page_sq, starts = "", []
for i in range(1, len(parts), 2):
    starts.append((len(page_sq), int(parts[i])))
    page_sq += squash(norm(parts[i + 1]))


def find_page(text):
    n = squash(norm(text))
    i = page_sq.find(n)
    if i < 0:
        return None
    pg = None
    for st, p in starts:
        if st <= i:
            pg = p
    return pg


OT = {"Company": "developer", "City": "city", "Parties": "both", "either Party": "both", "none": "none",
      "Mortgagee": "third_party", "City and Company": "both"}

ROWS = []


def q(status="absent", value=None, unit=None, denom=None, cap=None, v2=None, v2m=None):
    return {"status": status, "value": value, "unit": unit, "denominator": denom, "cap": cap, "value2": v2, "value2_meaning": v2m}


def t(start=None, ds=None, dc=None, dur=None, freq=None):
    return {"start_event": start, "deadline_start": ds, "deadline_complete": dc, "duration": dur, "frequency": freq}


def R(key, loc, text, role, aim, obligor="Company", deontic="shall", **kw):
    ot = kw.pop("obligor_type", OT.get(obligor, "none"))
    ben = kw.pop("beneficiary", "City" if ot == "developer" else ("Company" if ot == "city" else "unstated"))
    row = {
        "_key": key, "_parent": kw.pop("parent", None), "_alt": kw.pop("alt", None),
        "locator": "312:" + loc, "statement_text": text,
        "ig_type": kw.pop("ig", "constitutive" if deontic == "none" else "regulative"),
        "obligor": obligor, "obligor_type": ot, "deontic": deontic, "aim": aim,
        "object_direct": kw.pop("obj", None), "beneficiary": ben, "payer": kw.pop("payer", None),
        "activation_condition": kw.pop("act", "none stated"), "execution_constraint": kw.pop("ex", None),
        "exception": kw.pop("exc", None), "quantity": kw.pop("q", q()), "time": kw.pop("t", t()),
        "verification": kw.pop("ver", "none_stated"), "enforcer": kw.pop("enf", None),
        "remedy": kw.pop("rem", "none stated"), "legal_basis": kw.pop("lb", None), "role_L1": role,
        "adaptation_subtype": kw.pop("sub", None), "cross_reference": kw.pop("xr", None),
        "uncertainty_flag": kw.pop("uf", None),
    }
    assert not kw, (key, kw)
    ROWS.append(row)


# ---------------- Recitals ----------------
R("recJ", "Recital J", '''The abatement granted under this Agreement is in conjunction with a broader economic development program governed by that certain 380 Economic Development Agreement between the City and Company pursuant to Chapter 380 of the''',
  "R9_definitions_scope", "link the tax abatement to the companion Chapter 380 economic development program", obligor="none", deontic="none",
  obj="relationship to 380 Program Agreement", xr="380 Program Agreement", lb="Chapter 380 of the Texas Local Government Code (statute name cut off by OCR)",
  uf="recital coded because it ties this agreement to the 380 Program Agreement; " + X380 + "; OCR drops the end of the sentence (statute name and 'substantially concurrent' clause partly lost)")

# ---------------- Definitions (Section 2) ----------------
R("defAbR", "2(Abatement)", '''Abatement means (i) the abatement of eighty percent (80%) of the City's incremental ad valorem real property taxes on the Land and all improvements located on the Land, based on the increase in values of the Land and all improvements located on the Land over their values for the 2023 tax year''',
  "R4_fiscal_cost_sharing", "abate 80% of City incremental real property taxes over 2023 base value", obligor="City", deontic="none",
  obj="City ad valorem real property taxes on Land and improvements", payer=None,
  q=q("stated", "80", "percent", "per_year", None, "2023", "base tax year for measuring incremental value"),
  xr="5.1; 5.2; 5.4", uf="definition carries the abatement rate; the grant itself is in 5.1/5.2")
R("defAbP", "2(Abatement)", '''(ii) the abatement of eighty percent (80%) of the City's ad valorem taxes on Personal Property, based on the Taxable Value of the Personal Property.''',
  "R4_fiscal_cost_sharing", "abate 80% of City ad valorem taxes on Personal Property", obligor="City", deontic="none",
  obj="City ad valorem taxes on Personal Property", q=q("stated", "80", "percent", "per_year"), xr="5.1; 5.2; 5.4",
  uf="personal property abatement is on full Taxable Value (not incremental)")
R("defAbPer", "2(Abatement Period)", '''calendar years beginning in the First Year of Abatement for each Phase, as applicable.''',
  "R4_fiscal_cost_sharing", "set abatement period length in calendar years from First Year of Abatement per Phase", obligor="none", deontic="none",
  obj="Abatement Period", q=q("ambiguous", None, "years", "per_phase", "10"),
  t=t("First Year of Abatement for each Phase", None, None, None, "annual"), xr="5.3; 6.2",
  uf="OCR drops the opening of the definition including the number of years; 5.3 caps any Phase period at ten (10) years and the 6.2 example assumes a ten-year Phase 1 period")
R("defAAMW", "2(Annual Area Median Wage)", '''all occupations within the El Paso Metropolitan Statistical Area, as adjusted on January 1" of each applicable calendar year, and multiplied by 2,080 hours; provided, however that in no event shall the applicable median hourly wage used to calculate the Annual Area Median Wage be less than the 2022 median hourly wage as currently established for the El Paso Metropolitan Statistical Area, which is $16.43.''',
  "R9_definitions_scope", "define wage floor for jobs: MSA median hourly wage x 2,080, not below $16.43/hour", obligor="none", deontic="none",
  obj="Annual Area Median Wage", q=q("stated", "16.43", "USD", "other", None, "2080", "hours per year multiplier (hourly wage x 2,080)"),
  t=t("January 1 of each calendar year", None, None, None, "annual"), xr="2(Full-Time Job)",
  uf="OCR drops the start of the definition (source of the median wage, likely a state/federal wage survey); $16.43 is a per-hour floor")
R("defCVC", "2(Commencement of Vertical Construction)", '''Commencement of Vertical Construction shall mean when Company or an Affiliate has executed a construction contract and commenced or caused the''',
  "R9_definitions_scope", "define start of vertical construction (starts 7-year Completion Deadline clock)", obligor="none", deontic="none",
  obj="Commencement of Vertical Construction", xr="2(Completion Deadline)",
  uf="definition truncated by OCR; the preceding definition 'Commencement of Construction' is lost except its last words ('land has commenced.')")
R("defCD", "2(Completion Date)", '''Completion Date means the date as of which Company receives a temporary or permanent certificate of occupancy for one or more buildings or portion of a building on the Land. The Completion Date must occur on or before the Completion Deadline.''',
  "R9_definitions_scope", "define Completion Date as first certificate of occupancy; must precede Completion Deadline", obligor="Company", deontic="none",
  obj="Completion Date", xr="4.1; 6.1", uf="the 'must' sentence restates condition (ii) of 4.1 (coded there as an R2 row)")
R("defCDL", "2(Completion Deadline)", '''Completion Deadline means seven (7） years from the Commencement of Vertical Construction, subject to extension on account of Force Majeure, as provided in Section 23.''',
  "R9_definitions_scope", "set Completion Deadline at 7 years after vertical construction starts", obligor="none", deontic="none",
  obj="Completion Deadline", q=q("stated", "7", "years", "total"),
  t=t("Commencement of Vertical Construction", None, "seven (7) years from the Commencement of Vertical Construction", None, "one_time"),
  xr="23", exc="extension for Force Majeure")
R("defCC", "2(Construction Costs)", '''Construction Costs means the aggregate of the following costs expended or caused to be expended by or on behalf of Company or an Affiliate relating to construction and installation of Project Improvements and related infrastructure, including costs such as land acquisition; site development and construction costs; general contractor and subcontractor fees; the costs of supplies, materials and construction labor; buildings (foundation, interior, and exterior improvements); structures; utilities; paving; grading; demolition; environmental remediation; lighting;  signage;  landscaping; engineering fees and costs; surveying costs; fees of consultants; architectural and design fees; legal fees; financing costs and fees; zoning fees; building permit, development, and other city fees (if applicable); sewer basin fees; water and sewer tap fees; water, wastewater and thoroughfare impact fees (if applicable); insurance and taxes directly related to the construction of the Project Improvements; and other costs and fees for the''',
  "R9_definitions_scope", "define Construction Costs counting toward Investment, incl. land acquisition and soft costs", obligor="none", deontic="none",
  obj="Construction Costs", xr="2(Investment); 4.1",
  uf="broad definition: land acquisition, financing, legal fees and city fees count toward the $800M Investment Commitment; tail truncated by OCR")
R("defFY", "2(First Year of Abatement)", '''First Year of Abatement (i) for the Initial Project Improvements, shall mean the calendar year following the year in which Company provides the City with the Initial following the year in which the Company provides the City with the Subsequent Investment Report for such Subsequent Phase, as applicable.''',
  "R9_definitions_scope", "start abatement in calendar year after the Initial Completion / Subsequent Investment Report", obligor="none", deontic="none",
  obj="First Year of Abatement", t=t("submission of Initial Completion Report or Subsequent Investment Report", None, None, None, "one_time"),
  xr="4.4.1; 4.4.3; 6.6", uf="OCR drops a line between clause (i) and (ii); abatement start is controlled by Company's report timing")
R("defFM1", "2(Force Majeure)", '''Force Majeure shall mean any delay due to any of the following acts or events: (i) transportation disasters, whether by sea, rail, air or land; (ii) strikes, lockouts, work stoppage or slowdown or other labor disputes or material shortages; (i) actions or failures to act of a governmental authority, including any changes to the plans and specifications required as a condition to issuance of any permits or any changes in laws or codes not reasonably foreseeable, and any delay in issuance of necessary permits by any governmental authority having jurisdiction, including unreasonable delays by the City (based on the then-current workload of the City department(s) responsible for undertaking the activity in question) in issuing any permits, consents, or certificates of''',
  "R9_definitions_scope", "define Force Majeure events incl. governmental and City permitting delays", obligor="none", deontic="none",
  obj="Force Majeure events", xr="23", uf="long definition split into two rows (items i-iii here, catch-all xvi in next row); items iv-xv (weather, pandemics, labor shortages, utility delays, etc.) not separately quoted")
R("defFM2", "2(Force Majeure)", '''(xvi) any other causes of any kind whatsoever, whether similar to those enumerated or not, which are beyond the control of such Party in the performance of its obligations hereunder.''',
  "R9_definitions_scope", "include catch-all: any cause beyond the Party's control is Force Majeure", obligor="none", deontic="none",
  obj="Force Majeure catch-all", xr="23", uf="second part of split Force Majeure definition; very broad catch-all")
R("defFTJ", "2(Full-Time Job)", '''Full-Time Job means a job located at or based out of the Project Improvements that: (i) is filled by an individual for (a) forty (4o) hours per week or (b) less than forty (40) hours per week if such other measurement is used by Company or an Affiliate to define full-time employment in accordance with its then current personnel policies and regulations (including paid time off); and (ii) pays at least the Annual Area Median Wage. For example, if Company or an Affiliate has a company-wide policy that Company or an Affiliate for at least thirty-five (35) hours per week shall be considered a Full-Time Job.''',
  "R9_definitions_scope", "define Full-Time Job: 40 hrs/week (or company full-time policy) paying area median wage", obligor="none", deontic="none",
  obj="Full-Time Job", q=q("stated", "40", "hours", "other", None, "35", "hours per week accepted under a company-wide full-time policy (example)"),
  xr="2(Annual Area Median Wage); 4.3", uf="hours threshold is per week; Company's own personnel policy can lower it; OCR drops part of the example")
R("defFTJ2", "2(Full-Time Job)", '''A Full-Time Job is considered “based out of" the Project Improvements if the Full-Time Job is on the payroll at such location. A Full-Time Job may include remote employees so long as the remote employees are Regional Residents.''',
  "R9_definitions_scope", "count payroll-based and remote Regional Resident employees as Full-Time Jobs", obligor="none", deontic="none",
  obj="Full-Time Job location rule", xr="2(Regional Resident(s))")
R("defIPI", "2(Initial Project Improvements)", '''Initial Project Improvements means the first building, portion of a building, or group of buildings to be constructed and completed on the Land (including any Personal Property located therein） which meets the Investment Commitment, and may be''',
  "R9_definitions_scope", "define Phase 1 as first building(s) meeting the Investment Commitment", obligor="none", deontic="none",
  obj="Initial Project Improvements", xr="4.1; 4.2", uf="designation language truncated by OCR")
R("defInv", "2(Investment)", '''Investment shall mean costs expended by or on behalf of Company or an Affiliate for (i) Construction Costs, and/or (ii) Personal Property.''',
  "R9_definitions_scope", "count Construction Costs and Personal Property spending as Investment", obligor="none", deontic="none",
  obj="Investment", xr="2(Construction Costs); 4.1; 4.4.3")
R("defLand", "2(Land)", '''Land means the real property described on Exhibit “A" which is attached hereto and incorporated herein by reference for all purposes under this Agreement, plus any additional land within a half-mile radius of the real property boundaries referenced on Exhibit “A" (i) located within the Zone or another reinvestment zone, and (ii) that is acquired by Company or an Affiliate subsequent to the Effective Date.''',
  "R9_definitions_scope", "include later-acquired land within half-mile in a reinvestment zone in the Land", obligor="none", deontic="none",
  obj="Land", q=q("stated", "0.5", "miles", "other"), xr="Exh.A")
R("defLand2", "2(Land)", '''Agreement shall automatically apply with respect thereto, and the definition of “Land" hereunder shall include such additional property regardless of whether the legal description of such additional property is attached hereto.''',
  "R9_definitions_scope", "extend agreement automatically to added land upon notice to City", obligor="none", deontic="none",
  obj="additional land", act="Company or an Affiliate acquires additional qualifying land and gives notice to the City",
  uf="sentence begins on the previous page ('If Company or an Affiliate acquires any such additional land, upon notice thereof to the City, this'); no City approval needed")
R("defPP", "2(Personal Property)", '''Personal Property means any personal property that (i) is subject to ad valorem taxation and is rendered for that purpose to the appraisal district having jurisdiction over the Land; (i) is located on the Land (or within improvements on the Land); and (ii) was not located in the City prior to the Effective Date.''',
  "R9_definitions_scope", "limit abatable Personal Property to new property located on the Land", obligor="none", deontic="none", obj="Personal Property")
R("defPh", "2(Phase)", '''Phase means the Initial Project Improvements and any Subsequent Phase, as applicable. The total number of Phases eligible for Abatement as described hereunder''',
  "R9_definitions_scope", "define Phase and cap number of Phases eligible for Abatement", obligor="none", deontic="none",
  obj="Phase", q=q("ambiguous", None, "count", "total"), xr="4.2",
  uf="OCR garbles the number of Phases eligible for Abatement; 4.2 states 'up to five (5) Phases'")
R("defRR", "2(Regional Resident(s))", '''Regional Resident(s) means individuals who reside (1) within El Paso County, Texas and/or (2) at any location within fifty (50) miles of the Land.''',
  "R9_definitions_scope", "define Regional Residents as El Paso County or within 50 miles", obligor="none", deontic="none",
  obj="Regional Resident", q=q("stated", "50", "miles", "other"))
R("defSP", "2(Subsequent Phase)", '''Subsequent Phase means any building, portion of a building, or group of the Land subsequent to the Initial Project Improvements which meets the Subsequent Investment Threshold, and may be designated by Company or otherwise considered part of a Subsequent Phase in accordance with the terms of this Agreement, including but not''',
  "R9_definitions_scope", "define Subsequent Phase as later building(s) meeting the Subsequent Investment Threshold", obligor="none", deontic="none",
  obj="Subsequent Phase", xr="4.2; 4.4.3", uf="OCR drops part of a line")
R("defSP2", "2(Subsequent Phase)", '''Any Subsequent Phase(s) will be numbered in sequential order of development by Company in its discretion. By way of example, the second Phase shall be “Phase 2,” the third Phase shall be “Phase 3,” and so on and so forth. There is not a limit on the number of Phases.''',
  "R9_definitions_scope", "number Phases sequentially at Company discretion; no limit on number of Phases", obligor="none", deontic="none",
  obj="Phase numbering", xr="4.2",
  uf="'no limit on the number of Phases' vs. 4.2 'for up to five (5) Phases': read as unlimited Phases but Abatement for at most five")

# ---------------- 3 Term ----------------
R("term", "3", '''This Agreement will take effect on the last date of execution of this Agreement by all Parties (the “Effective Date") and, unless terminated earlier in accordance with its terms and conditions, will expire thirty-five (35) years from the Effective Date (the "Term").''',
  "R8_governance", "set agreement term at 35 years from Effective Date", obligor="none", deontic="none",
  obj="Term", q=q("stated", "35", "years", "total"), t=t("Effective Date", None, None, "thirty-five (35) years", None))
R("termCo", "3", '''The Company may at any time and for any reason terminate this Agreement automatically upon notice thereof to the City, and upon such termination this Agreement shall be null and void and the Parties shall have no further rights or obligations with respect hereto.''',
  "R6_security_remedy", "Company may terminate agreement at will on notice", obligor="Company", deontic="may", beneficiary="Company",
  obj="termination of the Agreement", act="Company notice to the City", enf="Company",
  uf="termination for convenience by the developer, with no stated repayment of prior abatement")

# ---------------- 4.1 Investment Commitment ----------------
R("i41a", "4.1", '''As conditions to receipt of the Abatement,subject to Force Majeure in accordance with Section 23 herein, (i) the Commencement of Construction must occur within five (5) years of the Effective Date;''',
  "R2_performance_limit", "commence construction within 5 years of Effective Date", obj="Commencement of Construction",
  act="condition to receipt of the Abatement", exc="Force Majeure (Section 23)", q=q("stated", "5", "years", "total"),
  t=t("Effective Date", "within five (5) years of the Effective Date", None, None, "one_time"),
  ver="self_report", enf="City", rem="see 6.2: 90-day cure, then reduction of Phase 1 Abatement Period", xr="23; 6.2")
R("i41b", "4.1", '''(ii) the Completion Date must occur on or before the Completion Deadline''',
  "R2_performance_limit", "obtain first certificate of occupancy by the Completion Deadline", obj="Completion Date",
  act="condition to receipt of the Abatement", exc="Force Majeure (Section 23)",
  t=t("Commencement of Vertical Construction", None, "Completion Deadline (7 years from Commencement of Vertical Construction)", None, "one_time"),
  ver="self_report", enf="City", rem="see 6.1 (termination) and 6.10 (repayment of abated taxes)", xr="2(Completion Deadline); 6.1; 6.10")
R("i41c", "4.1", '''Company must expend or cause the expenditure by the Completion Deadline of an Investment of at least EightHundredMillionDollars($800,00o,000.o0)(the“Investment Commitment").''',
  "R2_performance_limit", "invest at least $800 million by the Completion Deadline", obj="Investment", payer="Company",
  act="condition to receipt of the Abatement", exc="Force Majeure (Section 23)",
  q=q("stated", "800000000", "USD", "total"), t=t("Effective Date", None, "Completion Deadline", None, "one_time"),
  ver="self_report", enf="City", rem="see 6.1 (termination) and 6.10 (repayment of abated taxes)", xr="2(Investment); 4.4.1; 6.1; 6.10",
  uf="OCR renders the figure as '$800,00o,000.o0'; read as $800,000,000.00 (confirmed by 4.4.1 '$800,000,000.00')")
R("i41d", "4.1", '''For the avoidance of doubt, the same Investment counted and reported for purposes of measuring attainment of the Investment Commitment under this Agreement will also be counted for purposes of measuring attainment of the Investment Commitment under the 380 Program Agreement.''',
  "R9_definitions_scope", "count same Investment toward both 312 and 380 Investment Commitments", obligor="none", deontic="none",
  obj="Investment counting", parent="i41c", xr="380 Program Agreement", uf=X380)

# ---------------- 4.2 Phasing ----------------
R("p42a", "4.2", '''Company may develop the Land in one or more Phases extending over a each Phase as provided herein, for up to five (5) Phases.''',
  "R4_fiscal_cost_sharing", "develop in Phases; Abatement available for up to five Phases", deontic="may", beneficiary="Company",
  obj="phased development / Abatement per Phase", q=q("stated", "5", "count", "total", "5"), xr="2(Phase); 2(Subsequent Phase)",
  uf="OCR drops the middle of the sentence (likely 'period of years and receive the Abatement for'); five-Phase cap conflicts on its face with 'There is not a limit on the number of Phases' in the Subsequent Phase definition")
R("p42b", "4.2", '''Each Phase shall have a separate Abatement Period. Abatement Periods for separate Phases may run''',
  "R4_fiscal_cost_sharing", "give each Phase its own Abatement Period", obligor="none", deontic="none",
  obj="Abatement Period per Phase", xr="5.3", uf="sentence truncated by OCR; 5.3 says periods may run concurrently or successively")
R("p42c", "4.2", '''providing notice to the City (a “Designation Notice"), which notice(s) may describe the Initial Project Improvements Boundary or a Subsequent Phase Boundary, as applicable,to describe what constitutes a Phase,without the necessity of further approval or signature of the Parties, with such updates being sequentially numbered.''',
  "R8_governance", "designate Phase boundaries by notice without City approval", deontic="may", beneficiary="Company",
  obj="Designation Notice", act="Company elects to designate a Phase", ver="self_report",
  uf="start of sentence lost in OCR (subject is Company, per context)")
R("p42d", "4.2", '''Along with the Designation Notice, Company will provide the applicable property ID number(s) for the Tax Account(s) applicable to such Phase.''',
  "R5_information_verification", "provide Tax Account property ID numbers with each Designation Notice", obj="Tax Account property ID numbers",
  act="Company delivers a Designation Notice", ver="self_report", parent="p42c", t=t("Designation Notice", None, None, None, "per_event"))
R("p42e", "4.2", '''Company will work with EPCAD to establish one or more separate Tax Account(s) to distinguish the Land, Project Improvements and Personal Property that make up each Phase.''',
  "R5_information_verification", "work with appraisal district to set up separate Tax Accounts per Phase", obj="separate Tax Accounts",
  ver="third_party", t=t(None, None, None, None, "per_phase"))
R("p42f", "4.2", '''Company may adjust the Initial Project Improvements Boundary or a Subsequent Phase Boundary to include additional land (and improvements/Personal Property thereon) not included in the initial boundaries of such Phase by providing notice of such boundary adjustment and updated legal description, survey map and applicable Tax Account information to the City.''',
  "R8_governance", "adjust Phase boundaries unilaterally by notice with updated description", deontic="may", beneficiary="Company",
  obj="Phase boundaries", act="Company gives notice with legal description, survey map and Tax Account information", ver="self_report")
R("p42g", "4.2", '''If Company completes new Investment after submitting the Initial Completion Report, but does not designate any Subsequent Phases, then all improvements on the Land (including all Personal Property) will be considered a information needed to determine the amount of the Abatement.''',
  "R7_contingent_adaptation", "treat undesignated later improvements as part of Phase 1", obligor="none", deontic="none", sub="other",
  obj="undesignated improvements", act="new Investment after Initial Completion Report with no Subsequent Phase designated",
  uf="OCR drops the end of the first sentence and start of the next ('part of Phase 1 ... Company will provide reasonable Tax Account'); meaning inferred from the parallel sentence that follows")
R("p42h", "4.2", '''Similarly,if Company designates Subsequent Phases and then later completes or installs additional improvements on the Land (including Personal Property) that were not designated as part of a Phase, such improvements shall be considered a part of the final Phase that Company designated and will receive the Abatement for the remainder of the Abatement Period for such final Phase.''',
  "R7_contingent_adaptation", "add undesignated later improvements to the final designated Phase's Abatement", obligor="none", deontic="none", sub="other",
  obj="undesignated improvements", act="additional improvements not designated as part of a Phase", beneficiary="Company")
R("p42i", "4.2", '''Upon the City's request, Company will provide reasonable Tax Account information needed to determine the amount of the Abatement.''',
  "R5_information_verification", "provide Tax Account information on City request", obj="Tax Account information",
  act="City's request", ver="self_report", t=t("City's request", None, None, None, "per_event"))
R("p42j", "4.2", '''There is no cap on the amount of Investment or improvements that may constitute a Phase''',
  "R9_definitions_scope", "no cap on Investment or improvements within a Phase", obligor="none", deontic="none", obj="Phase size")
R("p42k", "4.2", '''The Designation Notice for Phase 1 may be (but is not required to be) provided in the Initial Completion Report. A Designation Notice for a Subsequent Phase may be (but is not required to be) provided in a Subsequent Investment Report.''',
  "R5_information_verification", "allow Designation Notice inside the completion/investment report", deontic="may", beneficiary="Company",
  obj="Designation Notice", ver="self_report", parent="p42c", xr="4.4.1; 4.4.3")
R("p42l", "4.2", '''Notice of designation of a Phase under the 380 Program Agreement may also count as notice for designation of a Phase under this Agreement.''',
  "R7_contingent_adaptation", "380-agreement Phase designation notice counts as Designation Notice here", deontic="may", beneficiary="Company",
  sub="alternative_path", alt="p42c", obj="Designation Notice", xr="380 Program Agreement", uf=X380)
R("p42m", "4.2", '''The City acknowledges that as of the Effective Date, the Company cannot predict if, when or at what rate the development of the Project will occur, which will depend upon numerous factors, including factors outside of the control of the Company, such as market orientation and demand, competition, availability of qualified laborers and weather conditions. The Company may develop the Project Improvements in such order and at such rate and times as the Company deems appropriate in its sole and absolute discretion, which the City agrees is consistent with the intent, purpose and understanding of the Parties.''',
  "R8_governance", "Company controls order, rate and timing of development in sole discretion", deontic="may", beneficiary="Company",
  obj="pace and order of development", uf="preceding sentence ('Notwithstanding any statement to the contrary herein, all terms, conditions and ...') is cut off by OCR and not coded")
R("p42n", "4.2", '''Nothing in this Agreement shall be construed to require the Company to proceed with developing of the Project Improvements (or Phase or portion thereof) in accordance with the terms of this Agreement is a condition precedent to receipt of the Abatement (for each Phase, as applicable).''',
  "R9_definitions_scope", "no duty to develop; completion per agreement is only a condition precedent to Abatement", obligor="Company", deontic="none",
  obj="development obligation", uf="OCR drops a line mid-sentence; reads as: Company not required to develop, but completing the Project Improvements per the Agreement is a condition precedent to the Abatement")

# ---------------- 4.3 Employment ----------------
R("e43a", "4.3", '''Within four (4) years following the Completion Deadline (*Employment Commitment Date"), Company will provide or cause to be provided at least fifty (50) Full-Time Jobs (the “Employment Commitment").''',
  "R2_performance_limit", "provide at least 50 Full-Time Jobs within 4 years after Completion Deadline", obj="Full-Time Jobs",
  act="condition to receipt of full Abatement after the Employment Commitment Date",
  q=q("stated", "50", "jobs", "per_campus", None, "4", "years after Completion Deadline to reach the commitment"),
  t=t("Completion Deadline", None, "four (4) years following the Completion Deadline", None, "one_time"),
  ver="self_report", enf="City", rem="see 6.3-6.3.2: 180-day cure, then proportional reduction or loss of that year's Abatement",
  xr="2(Full-Time Job); 4.4.2; 6.3", uf="4.3 later says the Company is not required to achieve this; it operates as a condition to the full Abatement")
R("e43b", "4.3", '''Thereafter, Company will maintain at least fifty (5o) Full-Time Jobs during any remaining Abatement Period in which a Phase is receiving the Abatement.''',
  "R2_performance_limit", "maintain at least 50 Full-Time Jobs during remaining Abatement Periods", obj="Full-Time Jobs",
  q=q("stated", "50", "jobs", "per_campus"), t=t("Employment Commitment Date", None, None, "any remaining Abatement Period", "annual"),
  ver="self_report", enf="City", rem="see 6.3-6.3.2", parent="e43a", xr="6.3", uf="OCR renders fifty as '(5o)'")
R("e43c", "4.3", '''The Full-Time Jobs that are counted for the Employment Commitment are cumulative and may include Full-Time Jobs for any Phase. Otherwise stated, the fifty (50) Full-Time Jobs required herein is a total of at least fifty (50) Full-Time Jobs for all Phases combined (and it is not required to have fifty (50) Full-Time Jobs for each separate Phase).''',
  "R9_definitions_scope", "count 50 jobs across all Phases combined, not per Phase", obligor="none", deontic="none",
  obj="job counting", q=q("stated", "50", "jobs", "per_campus"), parent="e43a")
R("e43d", "4.3", '''Jobs as of December 31 of the year they were created may be included for reporting purposes if they otherwise meet the requirements of being a Full-Time Job.''',
  "R9_definitions_scope", "count jobs existing at December 31 of year created for reporting", obligor="none", deontic="none",
  obj="job counting date", parent="e43a", xr="4.4.2")
R("e43e", "4.3", '''Full-Time Jobs counted for purposes of measuring attainment of the Employment measuring attainment of the Employment Commitment under the 380 Program Agreement.''',
  "R9_definitions_scope", "count same Full-Time Jobs toward the 380 Employment Commitment", obligor="none", deontic="none",
  obj="job counting across agreements", parent="e43a", xr="380 Program Agreement", uf="OCR drops a line mid-sentence; " + X380)
R("e43f", "4.3", '''Nothing in this Agreement shall be construed to require the Company to achieve the Employment Commitment; however, after the Employment Commitment Date, the Employment Commitment is a condition to receipt of the''',
  "R9_definitions_scope", "jobs are not mandatory but condition the full Abatement after Commitment Date", obligor="Company", deontic="none",
  obj="Employment Commitment", parent="e43a", xr="6.3",
  uf="sentence continues on next page ('full Abatement (for each Phase, as applicable).'); converts the jobs 'will' into a condition, not a duty")
R("e43g", "4.3", '''Failure to meet the Employment Commitment will have no effect on Abatement(s) already provided prior to the Employment Commitment Date, if any.''',
  "R6_security_remedy", "no clawback of Abatement received before Employment Commitment Date", obligor="City", deontic="none",
  obj="prior Abatement", parent="e43a", uf="limitation on remedy: job shortfall is prospective only")

# ---------------- 4.4 Reports ----------------
R("r441a", "4.4.1", '''Completion Deadline, on or before April 30 of the first full calendar year following the calendar year in which the Completion Deadline occurs, Company must provide a written report to the City, substantially in the form attached hereto as Exhibit “B", that confirms Company achieved the Investment Commitment (the “Initial Completion Report").''',
  "R5_information_verification", "submit Initial Completion Report confirming $800M Investment by April 30", obj="Initial Completion Report",
  t=t("Completion Deadline", None, "on or before April 30 of the first full calendar year following the calendar year in which the Completion Deadline occurs", None, "one_time"),
  ver="self_report", enf="City", rem="see 6.6: two notices, then City may delay First Year of Abatement for Phase 1; not a default",
  xr="Exh.B; 4.1; 6.6", uf="first line of 4.4.1 lost in OCR (likely 'Within ... after the Completion Date, but no later than ... the'); deadline as printed")
R("r441b", "4.4.1", '''For the avoidance of doubt, in order to satisfy the reporting requirement for receipt of the Abatement for the Initial Project Improvements, Company is only required to submit sufficient documentation in the Initial Completion Report to show that at least $800,000,000.00 in Investment was achieved (and shall not be required to submit additional documentation for any Investment that exceeds $800,000,000.o0).''',
  "R5_information_verification", "limit completion documentation to proving $800M", obligor="Company", deontic="none",
  obj="Initial Completion Report documentation", q=q("stated", "800000000", "USD", "total"), parent="r441a", ver="self_report",
  uf="limits verification depth; documentation beyond $800M not required")
R("r441c", "4.4.1", '''Provision of the Initial Completion Report under the 380 Program Agreement will also constitute provision of the Initial Completion Report under this Agreement.''',
  "R7_contingent_adaptation", "380-agreement completion report satisfies this report duty", obligor="Company", deontic="none",
  sub="alternative_path", alt="r441a", obj="Initial Completion Report", ver="self_report", xr="380 Program Agreement", uf=X380)
R("r441d", "4.4.1", '''If the Completion Date occurs in a year prior to the year of the Completion Deadline, Company may submit the Initial Completion Report in an earlier year, in its sole discretion.''',
  "R5_information_verification", "Company may file completion report early (accelerating Abatement start)", deontic="may", beneficiary="Company",
  obj="Initial Completion Report timing", act="Completion Date occurs before the Completion Deadline year", parent="r441a", ver="self_report",
  xr="2(First Year of Abatement)")
R("r442a", "4.4.2", '''On or before April 30 of the first full calendar year following the year in which the Employment Commitment Date occurs, Company must provide the City with a report that sets forth the total number of individuals who held Full-Time Jobs as of December 31 of the previous year, in the form attached hereto as Exhibit “C" (the “Employment Report").''',
  "R5_information_verification", "submit Employment Report of Full-Time Jobs at Dec 31 by April 30", obj="Employment Report",
  t=t("Employment Commitment Date", None, "on or before April 30 of the first full calendar year following the year in which the Employment Commitment Date occurs", None, "one_time"),
  ver="self_report", enf="City", rem="see 6.6: two notices, then City may delay that year's Abatement; not a default", xr="Exh.C; 4.3; 6.6",
  uf="text states a single post-Commitment-Date report; 6.6 and Exh.C imply it may recur, but no annual frequency is written")
R("r442b", "4.4.2", '''Company may redact employee identification numbers and in other nonpublic personal information about the employees.''',
  "R5_information_verification", "Company may redact employee IDs and nonpublic personal information", deontic="may", beneficiary="Company",
  obj="employee personal information", parent="r442a", ver="self_report", uf="OCR drops words after 'and'")
R("r442c", "4.4.2", '''If the Employment Commitment was not met, Company must include an explanation as to why Company believes the Employment Commitment was not met and the efforts that were utilized to meet the Employment''',
  "R5_information_verification", "explain shortfall and efforts if Employment Commitment not met", obj="shortfall explanation",
  act="Employment Commitment not met", parent="r442a", ver="self_report", uf="sentence end lost in OCR")
R("r442d", "4.4.2", '''Agreement will also constitute provision of the Employment Report provided under this Agreement.''',
  "R7_contingent_adaptation", "380-agreement Employment Report satisfies this report duty", obligor="Company", deontic="none",
  sub="alternative_path", alt="r442a", obj="Employment Report", ver="self_report", xr="380 Program Agreement",
  uf="start of sentence lost in OCR (by parallel with 4.4.1/4.4.3: 'Provision of the Employment Report under the 380 Program'); " + X380)
R("r443a", "4.4.3", '''the City substantially in the form attached hereto as Exhibit “D".''',
  "R5_information_verification", "submit Subsequent Investment Report per Exhibit D for each Subsequent Phase", obj="Subsequent Investment Report",
  act="Company seeks Abatement for a Subsequent Phase", ver="self_report", t=t(None, None, None, None, "per_phase"), xr="Exh.D",
  uf="first line of 4.4.3 lost in OCR (subject/verb and timing unknown); 4.4.3 later states Company is not obligated to submit these reports")
R("r443b", "4.4.3", '''Each Subsequent Investment Report shall confirm that Company has made or caused to be made additional Investment on the Land in an aggregate amount of at least $800,000,000.o0 (the “Subsequent Investment Threshold"), which may be comprised of additional Investment that was not outlined in the Initial Completion Report or a prior Subsequent Investment Report.''',
  "R2_performance_limit", "invest at least additional $800 million for each Subsequent Phase", obj="additional Investment", payer="Company",
  act="condition to Abatement for a Subsequent Phase", q=q("stated", "800000000", "USD", "per_phase"), ver="self_report",
  parent="r443a", xr="5.2", uf="OCR renders the figure as '$800,000,000.o0'")
R("r443c", "4.4.3", '''Company is only required to submit sufficient information in the Subsequent Investment Report for such Phase to show that the Subsequent Investment Threshold was achieved (and shall not be required to submit additional  documentation    for  any  Investment  that    exceeds $800,0oo,0o0.oo).''',
  "R5_information_verification", "limit subsequent-phase documentation to proving $800M", obligor="Company", deontic="none",
  obj="Subsequent Investment Report documentation", q=q("stated", "800000000", "USD", "per_phase"), parent="r443a", ver="self_report",
  uf="preceding words ('For the avoidance of doubt, in order to satisfy the ...') partly lost in OCR")
R("r443d", "4.4.3", '''The Subsequent Investment Report may include solely newrealproperty improvements, solely Personal Property or a combination of both real property improvements and Personal Property that constitutes a Subsequent Phase.''',
  "R9_definitions_scope", "Subsequent Phase may be real property, personal property, or both", obligor="none", deontic="none",
  obj="Subsequent Phase composition", parent="r443a")
R("r443e", "4.4.3", '''For the avoidance of doubt, Company shall not be obligated to submit any Subsequent Investment Reports and failure to submit any such reports shall not be a default hereunder or a condition to receipt of any Abatement for the Initial Project Improvements.''',
  "R6_security_remedy", "no duty and no default for not filing Subsequent Investment Reports", obligor="Company", deontic="none",
  obj="Subsequent Investment Reports", parent="r443a", uf="makes Subsequent Phases optional; limitation on City remedies")
R("r443f", "4.4.3", '''Provision of the Subsequent Investment Report under the 380 Program Agreement will also constitute provision of the Subsequent Investment Report provided under this Agreement.''',
  "R7_contingent_adaptation", "380-agreement subsequent report satisfies this report", obligor="Company", deontic="none",
  sub="alternative_path", alt="r443a", obj="Subsequent Investment Report", ver="self_report", xr="380 Program Agreement", uf=X380)
R("r443g", "4.4.3", '''designates will be considered a part of such final Phase and shall receive the Abatement for any remaining Abatement Period of the final Phase. The “final" Phase may be Phase 1 if Company only designates one Phase.''',
  "R7_contingent_adaptation", "excess improvements join final designated Phase for its remaining Abatement Period", obligor="none", deontic="none",
  sub="other", obj="excess improvements", parent="p42h", xr="4.2", uf="start of sentence lost in OCR; restates 4.2 (row p42h)")
R("r444a", "4.4.4", '''Pursuant to the Code, Company is required to certify annually to taxing units that it is in compliance with the terms of the Agreement.''',
  "R5_information_verification", "certify compliance annually to taxing units as required by the Code", obj="annual compliance certification",
  ver="self_report", t=t(None, None, None, None, "annual"), lb="Chapter 312, Texas Tax Code", enf="City")
R("r444b", "4.4.4", '''Company will complete and certify annually to the City, during each year in which Company receives Abatement hereunder for any Phase, a certificate of compliance substantially in the form attached hereto as Exhibit “E" (the “Annual Compliance Certificate"), to be due not later than April 30 of each year of an Abatement Period, as applicable.''',
  "R5_information_verification", "file Annual Compliance Certificate by April 30 each abatement year", obj="Annual Compliance Certificate",
  act="each year in which Company receives Abatement", t=t("each year of an Abatement Period", None, "not later than April 30 of each year of an Abatement Period", None, "annual"),
  ver="self_report", enf="City", rem="see 6.6: two notices, then City may delay that year's Abatement; not a default", xr="Exh.E; 6.6", parent="r444a")

# ---------------- 4.5 Local spend ----------------
R("l45a", "4.5", '''Company intends to use commercially reasonable efforts to expend or cause the expenditure of a portion of the Construction Costs with El Paso Companies and El Paso Certified M/WBE Companies in the construction of the Project Improvements, in Company's discretion.''',
  "R3_community_investment", "use commercially reasonable efforts to spend some construction costs with local and M/WBE firms", deontic="reasonable_efforts",
  obj="Construction Costs spent with El Paso and M/WBE companies", beneficiary="El Paso Companies and El Paso Certified M/WBE Companies", payer="Company",
  ex="in Company's discretion", q=q("absent", None, "USD", None), uf="'intends to' plus 'commercially reasonable efforts' plus discretion; no amount or share stated")
R("l45b", "4.5", '''For the avoidance of doubt, Company's failure to expend or cause the expenditure of a portion of the Construction Costs with El Paso Companies and/or El Paso Certified M/WBE Companies shall not be considered a default hereunder and such expenditures shall be within Company's sole discretion.''',
  "R6_security_remedy", "local spending shortfall is not a default; within Company's sole discretion", obligor="Company", deontic="none",
  obj="local spend commitment", parent="l45a")

# ---------------- 4.7 Inspections ----------------
R("n47a", "4.7", '''From and after the date that Company submits any Reports, at a time scheduled by Company during Company's normal business hours and following at least thirty (30) calendar days’ prior written notice to Company, but no more than once per calendar year, the City will have the right, in the remaining months of the calendar year in which Company submits any Reports, for up to two City employees to inspect and evaluate the Land and the Project Improvements solely in order for the City to ensure that the Project Improvements are made according to the terms and conditions of this Agreement.''',
  "R5_information_verification", "City may inspect Land and improvements once a year after 30 days' notice", obligor="City", deontic="may", beneficiary="City",
  obj="inspection of Land and Project Improvements", act="Company has submitted a Report in that calendar year",
  ex="time scheduled by Company during business hours; at most two City employees; solely to verify Project Improvements",
  q=q("stated", "30", "days", "per_event", "once per calendar year", "2", "maximum City employees per inspection"),
  t=t("City written notice", "at least thirty (30) calendar days' prior written notice", None, None, "annual"), ver="city_inspection", enf="City")
R("n47b", "4.7", '''Notwithstanding the foregoing, inspection and evaluation, and that any such City representatives follow all shall be able to exercise its sole, reasonable discretion in scheduling a requested inspection so as not to interfere with its operations or activity on the Land.''',
  "R5_information_verification", "Company controls inspection scheduling; inspectors follow Company rules", deontic="may", beneficiary="Company",
  obj="inspection scheduling and conduct", parent="n47a", ver="city_inspection",
  uf="OCR drops two partial lines (likely Company may require escort/safety and security rules); Company's scheduling discretion is the legible operative part")
R("n47c", "4.7", '''they agree to not discuss or publicize any information they observe during an inspection. Further, Company may require that any information or documents that Improvements.''',
  "R8_governance", "City inspectors must keep inspection observations confidential", obligor="City", deontic="shall_not",
  obj="information observed during inspection", parent="n47a",
  uf="subject and start of sentence lost in OCR (likely Company may require inspectors to sign a confidentiality agreement under which they agree ...); document-confidentiality sentence truncated")

# ---------------- 4.8 Ownership / use ----------------
R("o48a", "4.8", '''During any Abatement Period, Company or an Affiliate (or a permitted assignee in accordance with Section 10 herein) shall own or lease the Land and Project Improvements (or portion thereof） subject to Abatement.''',
  "R8_governance", "own or lease abated Land and improvements during Abatement Period", obj="Land and Project Improvements",
  t=t(None, None, None, "any Abatement Period", None), xr="10")
R("o48b", "4.8", '''After the Completion Deadline during the Term, when in use, the Project Improvements must be used for a lawful use related to the support and/or operation of Company's commercial, business, retail, or industrial uses.''',
  "R8_governance", "use improvements only for lawful commercial/industrial Company uses", obj="use of Project Improvements",
  act="after the Completion Deadline, when in use", t=t("Completion Deadline", None, None, "Term", None))
R("o48c", "4.8", '''Notwithstanding the terms of this Agreement, Company will have no obligation to construct the Project Improvements (including without limitation any Phase thereof)''',
  "R9_definitions_scope", "no obligation to construct any Project Improvements", obligor="Company", deontic="none",
  obj="construction of Project Improvements", uf="continues on next page: 'and may elect to construct or not to construct the Project Improvements in its sole and absolute discretion.'")

# ---------------- 5 Abatement ----------------
R("a51a", "5.1", '''Subject to the terms and conditions of this Agreement, provided that Company achieves the Investment Commitment by the Completion Deadline, subject to all extensions of time allowed by this Agreement, the City hereby grants and Company will be entitled to receive the Abatement for the Initial thereafter for each year of the Abatement Period; provided that, Company shall not be entitled to receive the Abatement after the expiration of the Term.''',
  "R4_fiscal_cost_sharing", "grant Abatement for Initial Project Improvements each year of Abatement Period", obligor="City", deontic="shall",
  obj="Abatement for Phase 1", act="Company achieves Investment Commitment by Completion Deadline",
  exc="no Abatement after expiration of the Term", q=q("cross_ref", None, "percent", "per_year"),
  t=t("First Year of Abatement", None, None, "Abatement Period", "annual"), xr="2(Abatement); 4.1; 5.3",
  uf="OCR drops the middle of the sentence (likely 'Project Improvements, beginning with the First Year of Abatement and continuing'); rate (80%) from the Abatement definition")
R("a51b", "5.1", '''For the avoidance of doubt, the Abatement shall apply to all Project Improvements and Personal Property that are a part of or installed in a building that is a part of the Initial Project Improvements, regardless of whether such improvements and/or Personal Property were specifically included in the notice designating the Initial Project Improvements pursuant to Section 4.2 or the Initial Completion Report.''',
  "R9_definitions_scope", "Abatement covers all improvements and property in Phase 1 buildings", obligor="none", deontic="none",
  obj="scope of Phase 1 Abatement", parent="a51a", xr="4.2; 4.4.1")
R("a52a", "5.2", '''Subject to the terms and conditions of this Agreement, for each Subsequent Phase that meets the Subsequent Investment Threshold, the City hereby grants, and Company will be entitled to receive, the Abatement for each such Subsequent Phase, beginning with the First Year of Abatement for each Subsequent Phase, as applicable, and continuing thereafter for each year of the Abatement Period for such Subsequent Phase(s), respectively; provided that, Company shall not be entitled to receive the Abatement after the expiration of the Term.''',
  "R4_fiscal_cost_sharing", "grant Abatement for each Subsequent Phase meeting the $800M threshold", obligor="City", deontic="shall",
  obj="Abatement for Subsequent Phases", act="Subsequent Phase meets the Subsequent Investment Threshold",
  exc="no Abatement after expiration of the Term", q=q("cross_ref", None, "percent", "per_year"),
  t=t("First Year of Abatement for each Subsequent Phase", None, None, "Abatement Period", "annual"), xr="2(Abatement); 4.4.3; 5.3")
R("a52b", "5.2", '''For the avoidance of doubt, the Abatement shall apply to all Project Improvements and Personal Property that are a part of or installed in a building that is a part of each Subsequent Phase, respectively, regardless of whether such improvements and/or Personal Property were specifically included in the notice designating such Subsequent Phase, as applicable, pursuant to Section 4.2 or the Subsequent Investment Report for such Phase.''',
  "R9_definitions_scope", "Abatement covers all improvements and property in Subsequent Phase buildings", obligor="none", deontic="none",
  obj="scope of Subsequent Phase Abatement", parent="a52a", xr="4.2; 4.4.3")
R("a53a", "5.3", '''City and Company agree and acknowledge that the commencement of the Abatement Period for each Phase, as applicable, is deferred to a date that is subsequent to the Effective Date of this Agreement, as authorized by Section 312.007 of the Code, but that no Abatement Period for a single Phase will exceed ten (10) years for any Phase in compliance with Section 312.007 of the Code.''',
  "R4_fiscal_cost_sharing", "defer Abatement Period start; cap each Phase's period at 10 years", obligor="none", deontic="none",
  obj="Abatement Period", q=q("stated", "10", "years", "per_phase", "10"), t=t("First Year of Abatement", None, None, "no more than ten (10) years", "annual"),
  lb="Section 312.007, Texas Tax Code")
R("a53b", "5.3", '''The Abatement Period(s) for separate Phases may run concurrently or successively.''',
  "R4_fiscal_cost_sharing", "Phase Abatement Periods may run concurrently or successively", obligor="none", deontic="none",
  obj="Abatement Periods", parent="a53a")
R("a54", "5.4", '''During any Abatement Period, Company shall be subject to all taxation not abated, including but not limited to the remaining 20 percent of the City's ad valorem taxes on the Land, the Project Improvements, and the Personal Property.''',
  "R4_fiscal_cost_sharing", "pay all unabated taxes, including remaining 20% of City ad valorem taxes", obj="unabated taxes", payer="Company",
  q=q("stated", "20", "percent", "per_year"), t=t(None, None, None, "any Abatement Period", "annual"))

# ---------------- 6 Default ----------------
R("d61", "6.1", '''If the Completion Date does not occur on or before the Completion Deadline,or if the Investment Commitment is not met by the Completion Deadline, the City shall have the right to terminate this Agreement by providing written notice to Company without further obligation to Company as its sole and exclusive remedy.''',
  "R6_security_remedy", "City may terminate if completion or $800M investment missed by deadline", obligor="City", deontic="may", beneficiary="City",
  obj="termination of the Agreement", act="Completion Date or Investment Commitment not met by the Completion Deadline", enf="City",
  rem="termination (sole and exclusive remedy); repayment under 6.10 if City terminates", parent="i41c", xr="4.1; 6.10")
R("d62a", "6.2", '''If Commencement of Construction does not occur within five (5) years of the Effective Date, the City shall notify Company in writing''',
  "R6_security_remedy", "City must give written notice of missed construction start", obligor="City", deontic="shall", beneficiary="Company",
  obj="written notice of failure", act="Commencement of Construction not within five (5) years of the Effective Date", parent="i41a", enf="City")
R("d62b", "6.2", '''Company shall have ninety (9o) calendar days from receipt of the City's notice of such failure to cure such failure.''',
  "R6_security_remedy", "Company has 90 days after notice to cure late construction start", obligor="Company", deontic="shall", beneficiary="Company",
  obj="cure period", act="receipt of City's notice", q=q("stated", "90", "days", "per_event"),
  t=t("receipt of the City's notice", None, "ninety (90) calendar days from receipt", None, "per_event"), parent="i41a", uf="OCR renders ninety as '(9o)'; coded as a cure right/period")
R("d62c", "6.2", '''If Company does not cure the failure within such ninety day period, then, as the City's sole and exclusive remedy under this Agreement, the Commencement of Construction is delayed beyond the initial five (5) years. By way of example, if the Commencement of Construction occurs more than five (5) years after the Effective Date but on or prior to the sixth anniversary of the Effective Date, then the City may reduce the Abatement Period for Phase 1 from ten (10) years to nine (9) years.''',
  "R6_security_remedy", "City may shorten Phase 1 Abatement Period for each year construction start is late", obligor="City", deontic="may", beneficiary="City",
  obj="Phase 1 Abatement Period", act="failure not cured within 90 days",
  q=q("ambiguous", "Phase 1 Abatement Period reduced for delay beyond 5 years; example: start in year 6 -> 10 years reduced to 9", "years", "per_event", None, "1", "year of reduction per year of delay (per example)"),
  enf="City", rem="reduction of Phase 1 Abatement Period (sole and exclusive remedy)", parent="i41a",
  uf="OCR drops the operative formula line; the one-year-per-year-of-delay reading rests on the example only")
R("d62d", "6.2", '''Failure to cause the timely Commencement of Construction shall only impact the Abatement Period for Phase 1.''',
  "R6_security_remedy", "late construction start affects only Phase 1 Abatement Period", obligor="City", deontic="none",
  obj="scope of remedy", parent="d62c")
R("d62e", "6.2", '''For the avoidance of doubt, the City may have other, separate remedies for failure to timelycause the Commencement of Construction under the Contract of Sale for the Land.''',
  "R6_security_remedy", "preserve City remedies for late construction under the land sale contract", obligor="City", deontic="may", beneficiary="City",
  obj="remedies under Contract of Sale", xr="Contract of Sale for the Land", enf="City",
  uf="cross-document reference to the Contract of Sale for the Land (not in this dataset); remedies there not visible")
R("d63a", "6.3", '''In any year after the Employment Commitment Date in which Company is eligible to receive the Abatement, if the employment level does not meet the Employment Commitment set forth in Section 4.3, the City shall notify Company in writing detailing the specific alleged failure''',
  "R6_security_remedy", "City must give written notice detailing a jobs shortfall", obligor="City", deontic="shall", beneficiary="Company",
  obj="written notice of jobs shortfall", act="employment level below Employment Commitment in a year after the Employment Commitment Date",
  parent="e43a", xr="4.3", t=t(None, None, None, None, "annual"), enf="City")
R("d63b", "6.3", '''Company shall have one-hundred eighty (180) calendar days from receipt of the City's notice of such failure to cure such failure.''',
  "R6_security_remedy", "Company has 180 days after notice to cure jobs shortfall", obligor="Company", deontic="shall", beneficiary="Company",
  obj="cure period", act="receipt of City's notice", q=q("stated", "180", "days", "per_event"),
  t=t("receipt of the City's notice", None, "one-hundred eighty (180) calendar days from receipt", None, "per_event"), parent="e43a")
R("d63c", "6.3", '''If Company does not cure the failure within such one-hundred eighty day period, then the City may reduce the amount of any Abatement(s) Company is eligible to receive for that year as set forth herein, as its sole and exclusive remedy.''',
  "R6_security_remedy", "City may reduce that year's Abatement if jobs shortfall uncured", obligor="City", deontic="may", beneficiary="City",
  obj="annual Abatement amount", act="jobs shortfall not cured within 180 days", q=q("cross_ref", None, "percent", "per_year"),
  enf="City", rem="reduction of Abatement for that year (sole and exclusive remedy)", parent="e43a", xr="6.3.1; 6.3.2")
R("d63d", "6.3", '''Employment Commitment in the following years, Company shall be entitled to the full amount of the Abatement for such years.''',
  "R7_contingent_adaptation", "restore full Abatement in later years when jobs commitment is met", obligor="City", deontic="shall", sub="other",
  obj="full Abatement", act="Company meets the Employment Commitment in a following year", parent="d63c",
  uf="sentence begins on previous page ('Notwithstanding the foregoing, if Company meets the')")
R("d631", "6.3.1", '''After the Employment Commitment Date and subject to the notice and cure period set forth above, if the number of Full-Time Jobs falls below the Employment Commitment of fifty (50) Full-Time Jobs, but does not fall below forty-one (41) Full-Time Jobs (i.e., the number of Full-Time Jobs provided is between 41-49), any Abatement(s) for that year will for that year. By way of example, a total of forty-five (45) Full-Time Jobs would be a deficiency of five (5) Full-Time Jobs, which would mean a forty percent (40%) reduction in the Abatement from eighty percent (80%) to forty percent (40%).''',
  "R6_security_remedy", "reduce annual Abatement proportionally when jobs are 41-49", obligor="City", deontic="shall", beneficiary="City",
  obj="annual Abatement", act="Full-Time Jobs between 41 and 49 after notice and cure period",
  q=q("ambiguous", "reduction per Full-Time Job below 50; example: 45 jobs (deficiency 5) -> 40 percentage-point reduction, 80% to 40%", "percent", "per_year", None, "41", "minimum Full-Time Jobs for partial Abatement"),
  t=t(None, None, None, None, "annual"), enf="City", parent="e43a", xr="6.3",
  uf="OCR drops the formula line; example implies 8 percentage points of the 80% Abatement lost per job below 50 (i.e., reduction proportional to deficiency); deontic taken from 'will'")
R("d632a", "6.3.2", '''After the Employment Commitment Date and subject to the notice and cure period set forth above, if the number of Full-Time Jobs falls below forty-one (41) Full-Time Jobs (i.e., 40 or less), the Company will not be eligible for the Abatement in that year.''',
  "R6_security_remedy", "no Abatement in a year with 40 or fewer Full-Time Jobs", obligor="City", deontic="none", beneficiary="City",
  obj="annual Abatement", act="Full-Time Jobs below 41 after notice and cure period", q=q("stated", "41", "jobs", "per_campus", None, "100", "percent of that year's Abatement lost"),
  t=t(None, None, None, None, "annual"), enf="City", parent="e43a", xr="6.3")
R("d632b", "6.3.2", '''Company will still be eligible in future years to receive the Abatement if Company meets the Employment Commitment in future years.''',
  "R7_contingent_adaptation", "Abatement eligibility restored in future years if jobs commitment met", obligor="City", deontic="none", sub="other",
  obj="future Abatement eligibility", act="Company meets the Employment Commitment in a future year", parent="d632a")
R("d64a", "6.4", '''Property owned by Company, become delinquent and Company does not pay such taxes, cause such taxes to be paid or properly follow the legal procedures for protest and/or contest of any such taxes within the cure period specified herein.''',
  "R4_fiscal_cost_sharing", "pay or lawfully contest City taxes before delinquency cure period ends", obj="City taxes on Land and Personal Property", payer="Company",
  rem="see 6.4: 60-day cure, then termination as to the Phase and tax collection remedies",
  uf="start of 6.4 lost in OCR (likely 'Company shall be in default if any City taxes owed on the Land or Personal Property owned by Company become delinquent'); obligation inferred from the default trigger")
R("d64b", "6.4", '''If any City taxes owed on the Land or on the Personal Property owned by Company become delinquent, the City shall notify Company in writing''',
  "R6_security_remedy", "City must give written notice of delinquent City taxes", obligor="City", deontic="shall", beneficiary="Company",
  obj="written notice of tax delinquency", act="City taxes on Land or Company-owned Personal Property become delinquent", parent="d64a", enf="City")
R("d64c", "6.4", '''Company shall have sixty (60) calendar days to cure such default.''',
  "R6_security_remedy", "Company has 60 days to cure tax delinquency", obligor="Company", deontic="shall", beneficiary="Company",
  obj="cure period", act="City's notice of delinquency", q=q("stated", "60", "days", "per_event"),
  t=t("City's written notice", None, "sixty (60) calendar days", None, "per_event"), parent="d64a")
R("d64d", "6.4", '''If the default has not been cured by such time, the City shall have the right to terminate this Agreement (limited to and solely with respect to the applicable Phase that has delinquent City taxes) immediately by providing written notice to Company and shall have all other rights and remedies that may be available to it under the law or in equity necessary to collect such delinquent taxes, as the City's sole and exclusive remedies.''',
  "R6_security_remedy", "City may terminate as to delinquent Phase and pursue tax collection", obligor="City", deontic="may", beneficiary="City",
  obj="termination as to the Phase; tax collection", act="tax default not cured within 60 days", enf="City",
  rem="Phase-specific termination and legal/equitable collection remedies (sole and exclusive)", parent="d64a")
R("d64e", "6.4", '''Either payment of such taxes or initiation of and ongoing engagement in legal proceedings for protest and/or contest of such taxes shall constitute a full cure.''',
  "R6_security_remedy", "paying or actively contesting the taxes is a full cure", obligor="Company", deontic="none",
  obj="cure of tax default", parent="d64c")
R("d64f", "6.4", '''Notwithstanding anything to the contrary herein, Company shall have the right, to the extent permitted by law, to protest, oppose and vote against any and all Taxes, and to contest the appraised value of the Land and any improvements or Personal Propertylocated thereon.''',
  "R4_fiscal_cost_sharing", "Company may protest taxes and contest appraised values", deontic="may", beneficiary="Company",
  obj="Taxes and appraised values", ex="to the extent permitted by law")
R("d65a", "6.5", '''Subject to any rights of a Mortgagee hereunder, upon the occurrence of any of the following events, the City will have the right to terminate this''',
  "R6_security_remedy", "City may terminate on foreclosure, involuntary conveyance or receivership", obligor="City", deontic="may", beneficiary="City",
  obj="termination of the Agreement", act="foreclosure, involuntary conveyance, or appointment of trustee/receiver (listed on next page)",
  exc="subject to Mortgagee rights (17.3)", enf="City", xr="17.3", uf="sentence continues on next page; triggering events coded in the following row")
R("d65b", "6.5", '''its sole and exclusive remedy, immediately upon provision of written notice to Company of: (i) the completion of an action to foreclose or otherwise enforce a lien, Mortgage or deed of trust on the Land or improvements located on the Land; (ii) the involuntary conveyance to a third party of the Land or improvements located on the Land; or (i) the appointment of a trustee or receiver for the Land or improvements located on the Land.''',
  "R6_security_remedy", "list foreclosure/involuntary conveyance/receivership termination triggers", obligor="City", deontic="may", beneficiary="City",
  obj="termination triggers", parent="d65a", enf="City", uf="continuation of the sentence begun on previous page")
R("d66a", "6.6", '''If Company fails to submit the Initial Completion Report in accordance with Section 4.4.1, the Employment Report in accordance with Section 4.4.2, and/or the Annual Compliance Certificate in accordance with Section 4.4.4, the City shall provide written notice to Company.''',
  "R6_security_remedy", "City must give written notice of a missing report", obligor="City", deontic="shall", beneficiary="Company",
  obj="first written notice", act="Company fails to submit a required report", xr="4.4.1; 4.4.2; 4.4.4", parent="r441a")
R("d66b", "6.6", '''If Company fails to provide any notice, the City will provide a second written notice to Company.''',
  "R6_security_remedy", "City must give a second written notice before report remedies", obligor="City", deontic="shall", beneficiary="Company",
  obj="second written notice", act="Company still fails to provide the report", parent="d66a", uf="'any notice' is likely an OCR/drafting slip for 'any report'")
R("d66c", "6.6", '''If Company fails to provide the Initial Completion Report within thirty (30) calendar days following receipt of this second written notice, as its sole and exclusive remedy, the City may (but is not required to) delay the First Year of Abatement for Phase 1 until the calendar year following the year in which Company provides the City with the Initial Completion Report.''',
  "R6_security_remedy", "City may delay Phase 1 Abatement start until completion report is filed", obligor="City", deontic="may", beneficiary="City",
  obj="First Year of Abatement for Phase 1", act="Initial Completion Report not provided within 30 days of second notice",
  q=q("stated", "30", "days", "per_event"), t=t("receipt of second written notice", None, "thirty (30) calendar days", None, "per_event"),
  enf="City", rem="delay of Abatement (sole and exclusive remedy)", parent="r441a")
R("d66d", "6.6", '''If Company fails to provide the Employment Report and/or the Annual Compliance Certificate within thirty (30) calendar days following receipt of this second written notice, as its sole and exclusive remedy, the City may (but is not required to) delay the Abatement for the year in which the Employment Report and/or the Annual Compliance Certificate, as applicable, was due (for any applicable Phase(s) subject to Abatement) until Company provides the City with the Employment Report and/or Annual Compliance Certificate, as applicable.''',
  "R6_security_remedy", "City may delay that year's Abatement until employment report/certificate filed", obligor="City", deontic="may", beneficiary="City",
  obj="Abatement for the year the report was due", act="Employment Report or Annual Compliance Certificate not provided within 30 days of second notice",
  q=q("stated", "30", "days", "per_event"), t=t("receipt of second written notice", None, "thirty (30) calendar days", None, "per_event"),
  enf="City", rem="delay of Abatement (sole and exclusive remedy)", parent="r442a", xr="4.4.2; 4.4.4")
R("d66e", "6.6", '''For the avoidance of doubt, failure to submit the Initial Completion Report, the Employment Report and/or the Annual Compliance Certificate shall not be a default hereunder, but the City may withhold the Abatement until the City receives such reports.''',
  "R6_security_remedy", "missing reports are not a default; City may only withhold Abatement until received", obligor="City", deontic="may", beneficiary="City",
  obj="Abatement withholding", act="failure to submit reports", enf="City", rem="withholding of Abatement; no default", parent="r444b")
R("d67a", "6.7", '''Company acknowledges that the City is required to comply with Chapter 2264 of the Texas Government Code, enacted by House Bill 1196 (80th Texas Legislature), which relates to restrictions on the use of certain public subsidies. Company hereby certifies that Company, and any branches, divisions, or departments of Company, does not and will not knowingly employ an Government Code.''',
  "R8_governance", "certify Company will not knowingly employ undocumented workers", deontic="shall_not",
  obj="employment of undocumented workers", lb="Chapter 2264, Texas Government Code (HB 1196, 80th Legislature)",
  rem="see 6.7: repayment of Abatement plus 4% simple interest on conviction", uf="OCR drops the line with 'undocumented worker, as that term is defined by Section 2264.001 of the Texas'")
R("d67b", "6.7", '''In the event that Company, or any branch, division, or department of Company, is convicted of a violation under 8 U.S.C. Section 1324a(f)(relating to federal criminal penalties and injunctions for a pattern or lawfully be available to and exercised by Company, Company shall repay, within one hundred twenty (120) calendar days following receipt of written demand from the City, the aggregate amount of the value of the Abatement received by''',
  "R6_security_remedy", "repay all Abatement received within 120 days if convicted of knowingly employing undocumented workers", payer="Company",
  obj="value of Abatement received", act="conviction under 8 U.S.C. 1324a(f) after appeals",
  q=q("stated", "aggregate value of the Abatement received, plus simple interest at 4% per annum", "USD", "total", None, "120", "days after written demand to repay"),
  t=t("receipt of written demand from the City", None, "one hundred twenty (120) calendar days following receipt of written demand", None, "per_event"),
  enf="City", lb="8 U.S.C. Section 1324a(f); Chapter 2264, Texas Government Code", parent="d67a",
  uf="OCR drops a line (likely 'practice of violations), subject to all appeals that may'); sentence continues on next page ('Company hereunder, if any, plus Simple Interest at a rate of four percent (4%) per annum.')")
R("d67c", "6.7", '''Company hereunder, if any, plus Simple Interest at a rate of four percent (4%) per annum. For the purposes of this Section 6.7, “Simple Interest" is defined as a rate of interest applied only to an original value, in this case the aggregate value of Abatement received by Company pursuant to this Agreement. This rate of interest can be applied each year, but will only apply to the amount of the Abatement received hereunder and is not applied to interest calculated. For example, if the value of the Abatement received by Company hereunder is $1o,ooo and it is amount would be $10,000 + [5 x ($10,000 x 0.04)], which is $12,000.''',
  "R6_security_remedy", "add 4% per annum simple interest to repaid Abatement", payer="Company",
  obj="interest on repayment", q=q("stated", "4", "percent", "per_year", None, "$10,000 + [5 x ($10,000 x 0.04)] = $12,000", "worked example (5 years)"),
  parent="d67b", enf="City", uf="OCR drops part of the example; '$1o,ooo' is $10,000")
R("d67d", "6.7", '''This Section 6.7 does not apply to violations of any subsidiary or other Affiliate of Company, any franchisees of Company, or any person or entity with whom Company contracts.''',
  "R6_security_remedy", "exclude Affiliates, franchisees and contractors from 6.7 clawback", obligor="City", deontic="none",
  obj="scope of clawback", exc="subsidiaries, Affiliates, franchisees, contractors", parent="d67b")
R("d68a", "6.8", '''Unless and to the extent stated elsewhere in this Agreement, a Party will be in default under this Agreement if such Party breaches any material term or condition of this Agreement and such breach remains uncured after sixty (60) this Agreement and identifying the default and curative action required to cure the same (or, if the Party in breach has diligently and continuously attempted to cure following receipt of such written notice but reasonably requires more than sixty (60) calendar days to cure, then such additional amount of time as is reasonably this Agreement (with respect to the applicable Phase(s) in which an uncured breach occurred) immediately by providing written notice to the other Party.''',
  "R6_security_remedy", "default after 60-day cure (extendable) following notice; termination as to affected Phase", obligor="either Party", deontic="none",
  beneficiary="non-defaulting Party", obj="general default and cure", act="breach of a material term and written notice",
  q=q("stated", "60", "days", "per_event", None, "additional reasonable time", "extension if diligently attempting to cure"),
  t=t("receipt of written notice of default", None, "sixty (60) calendar days (or longer if diligently pursuing cure)", None, "per_event"),
  enf="non-defaulting Party", rem="termination as to applicable Phase(s)", uf="OCR drops two partial lines (notice mechanics and the non-defaulting Party's termination right)")
R("d68b", "6.8", '''Notwithstanding the foregoing, the aforementioned cure period shall not be applicable to any monetary obligations of a Party hereunder.''',
  "R6_security_remedy", "no 60-day cure period for monetary obligations", obligor="either Party", deontic="none",
  obj="cure period scope", exc="monetary obligations", parent="d68a")
R("d68c", "6.8", '''For the avoidance of doubt, a Party shall not be considered in default unless and until such Party receives a notice of default and fails to cure such failure within the cure period stated herein.''',
  "R6_security_remedy", "default requires notice and failure to cure", obligor="either Party", deontic="none",
  obj="default status", parent="d68a")
R("d68d", "6.8", '''In the event of City's default that is not cured within any applicable cure period, Company may terminate this Agreement, pursue an action for specific performance, or seek any other remedy allowable at law or in equity, except as limited by Section 6.11 herein.''',
  "R6_security_remedy", "Company may terminate, seek specific performance or other remedies on City default", deontic="may", beneficiary="Company",
  obj="remedies for City default", act="City default uncured after cure period", enf="Company", exc="consequential damages waived (6.11)", xr="6.11")
R("d69a", "6.9", '''Except as otherwise specifically provided herein, the City's sole remedy in the event of Company's uncured breach of any condition or obligation under this Agreement will be the City's right to terminate this Agreement (with respect to the applicable Phase(s) in which an uncured breach occurred), after expiration of the applicable notice and cure period, upon written notice to Company of such termination and a detailed explanation citing the City's right to such termination.''',
  "R6_security_remedy", "limit City's remedy to Phase-specific termination after notice and cure", obligor="City", deontic="may", beneficiary="City",
  obj="termination as sole remedy", act="Company's uncured breach after notice and cure", enf="City", rem="termination only")
R("d69b", "6.9", '''Company will not be required to repay any Abatement or property tax revenue lost as a result of this Agreement.''',
  "R6_security_remedy", "no repayment of Abatement except under 6.7 and 6.10", obligor="Company", deontic="none",
  obj="repayment of Abatement", exc="Section 6.7 and Section 6.10", xr="6.7; 6.10", parent="d69a",
  uf="sentence begins on previous page ('In addition, except as required by Section 6.7 and Section 6.10 of this Agreement,')")
R("d610a", "6.10", '''If the City elects to terminate this Agreement due to Company's failure to (i) achieve the Investment Commitment by the Completion Deadline, and/or (ii) cause the Completion Date to occur by the Completion Deadline, as authorized by Section 312.205(a)(4) of the Code, Company must pay the City any taxes that were abated in accordance with this Agreement and which otherwise would have been paid to the City in the absence of this Agreement.''',
  "R6_security_remedy", "repay all abated taxes if City terminates for missed investment/completion", payer="Company",
  obj="abated taxes (recapture)", act="City terminates for failure to meet Investment Commitment or Completion Date by the Completion Deadline",
  q=q("stated", "all taxes abated under this Agreement that otherwise would have been paid to the City", "USD", "total"),
  enf="City", lb="Section 312.205(a)(4), Texas Tax Code", parent="i41c", xr="6.1",
  uf="amount set by formula (total abated City taxes); City termination is elective")
R("d610b", "6.10", '''The City and Company agree that this amount is a reasonable approximation of actual damages that the City will incur as a result of an uncured failure by Company to achieve the Investment Commitment by the Completion Deadline and/or cause the Completion Date to occur by the Completion Deadline.''',
  "R6_security_remedy", "treat recapture amount as reasonable estimate of actual damages", obligor="Parties", deontic="none",
  obj="recapture amount characterization", parent="d610a", uf="liquidated-damages characterization")
R("d610c", "6.10", '''This amount shall be due, owing and paid to the City within sixty (60) days following the effective date of termination of this Agreement by the City (if any).''',
  "R6_security_remedy", "pay recapture within 60 days after termination", payer="Company",
  obj="recapture payment", act="City termination under 6.10", q=q("stated", "60", "days", "per_event"),
  t=t("effective date of termination", None, "sixty (60) days following the effective date of termination", None, "one_time"), enf="City", parent="d610a")
R("d610d", "6.10", '''In the event that all or any portion of this amount is not paid to the City within sixty (6o) days following the effective date of termination of this Agreement, Company shall also be liable for delinquent taxes, as determined by the Code at the time of the payment of such penalties and interest.''',
  "R6_security_remedy", "pay statutory penalties and interest on late recapture payment", payer="Company",
  obj="penalties and interest", act="recapture not paid within 60 days", q=q("cross_ref", None, "USD", "total"),
  enf="City", lb="Texas Tax Code (delinquent tax penalties and interest)", parent="d610a",
  uf="OCR drops the line naming the penalties and interest; rate set by the Code, not stated")
R("d611", "6.11", '''Except in the case of gross negligence, bad faith or willful misconduct, for which claims for consequential damages are expressly reserved by the Parties, each Party hereby waives all claims against the other Partyfor any consequential or indirect damages that may arise out of or relate to this Agreement.''',
  "R6_security_remedy", "mutual waiver of consequential and indirect damages", obligor="Parties", deontic="shall", beneficiary="both Parties",
  obj="consequential damages claims", exc="gross negligence, bad faith or willful misconduct")
R("d612a", "6.12", '''Notwithstanding any statement to the contrary in this Agreement, all terms, conditions and obligations of this Agreement shall apply to each Phase independently.''',
  "R6_security_remedy", "apply terms and defaults Phase by Phase (no cross-default)", obligor="none", deontic="none",
  obj="Phase independence", uf="illustrative example following is partly lost in OCR")
R("d612b", "6.12", '''Further, all terms, conditions and obligations of this Agreement shall apply independent of all terms, conditions, and obligations under the 380 Program Agreement. A default or termination under this Agreement does not constitute a default under the 380 Program Agreement, or vice versa.''',
  "R6_security_remedy", "no cross-default between 312 and 380 agreements", obligor="none", deontic="none",
  obj="cross-default with 380 Program Agreement", xr="380 Program Agreement", uf=X380)

# ---------------- 7-8 ----------------
R("s7a", "7", '''It is expressly understood and agreed that Company shall operate as an independent contractor in each and every respect under this Agreement and not as an agent, representative or employee of the City. Company shall have the exclusive right to control all details and day-to-day operations relative to the Land and any improvements thereon and shall be solely responsible for the acts and omissions of its officers, agents, servants, employees, contractors, subcontractors, licensees and invitees.''',
  "R8_governance", "Company acts as independent contractor, controls operations and bears responsibility", deontic="shall",
  obj="independent contractor status and responsibility")
R("s7b", "7", '''Company acknowledges that the doctrine of respondeat superior will not apply as between the City and Company, its officers, agents, servants, employees, contractors, subcontractors, licensees, and invitees. The Parties agree that nothing in this Agreement will be construed as the creation of a partnershipor joint enterprise between the City and Company.''',
  "R8_governance", "no respondeat superior, partnership or joint enterprise", obligor="Parties", deontic="none",
  obj="legal relationship of the Parties")
R("s8a", "8", '''COMPANYAGREESTODEFEND,INDEMNIFYANDHOLDTHE CITY,ITSOFFICERS,AGENTSSERVANTSANDEMPLOYEES, HARMLESSAGAINSTANYANDALLCLAIMS,LAWSUITS,ACTIONS, COSTSANDEXPENSESOFANYKIND,INCLUDING,BUTNOTLIMITED TO,THOSEFORPROPERTYDAMAGEORLOSSAND/ORPERSONAL INJURY,INCLUDINGDEATH,THATMAYARISEOUTOFORBE OCCASIONEDBY(i)COMPANY'SBREACHOFANYOFTHETERMSOR OMISSIONORINTENTIONALMISCONDUCTOFCOMPANY,ITS OFFICERS,AGENTS,ASSOCIATES,EMPLOYEES,CONTRACTORS OR SUBCONTRACTORS,RELATEDTOTHELAND,IMPROVEMENTSON THELAND,INCLUDINGTHEPROJECTIMPROVEMENTS,ANDANY OPERATIONSANDACTIVITIESTHEREON,OROTHERWISETOTHE PERFORMANCEOFTHISAGREEMENT.''',
  "R6_security_remedy", "Company defends and indemnifies City against claims from breach or negligence", obj="indemnity and defense",
  beneficiary="City, its officers, agents, servants and employees", payer="Company",
  uf="all-caps OCR with spaces removed; a line is lost between the breach clause and 'OMISSION OR INTENTIONAL MISCONDUCT'")
R("s8b", "8", '''NOTWITHSTANDINGTHE FOREGOING,THE COMPANY SHALL NOT,HOWEVER,BE REQUIRED TOINDEMNIFYTHECITYAGAINSTCLAIMSCAUSEDBYTHECITY'S SOLENEGLIGENCEORWILLFULMISCONDUCT,ANDIFTHECITY INCURSCLAIMSTHATARECAUSEDBYTHECONCURRENTFAULT ORNEGLIGENCEOFCOMPANYANDTHECITY,THECOMPANY'S LAWSOFTHESTATEOFTEXAS.''',
  "R6_security_remedy", "no indemnity for City's sole negligence; comparative share for concurrent fault", obligor="Company", deontic="none",
  obj="indemnity carve-out", exc="City's sole negligence or willful misconduct; concurrent fault apportioned", parent="s8a",
  uf="OCR drops the line stating the proportional-responsibility rule")
R("s8c", "8", '''TOTHEEXTENTALLOWABLEBYTEXASLAW;THECITY HEREBYRELEASESANDAGREESTOHOLDHARMLESSCOMPANY, ITSOFFICERS,AGENTS,AFFILIATESANDEMPLOYEES,FROMAND AGAINSTANYANDALLCLAIMS,LAWSUITS,ACTIONS,COSTSAND EXPENSESOFANYKIND,INCLUDING,BUTNOTLIMITEDTOTHOSE FORPROPERTYDAMAGEORLOSSAND/ORPERSONALINJURY,''',
  "R6_security_remedy", "City releases and holds Company harmless for claims from City breach/negligence", obligor="City", deontic="shall",
  obj="release and hold harmless", beneficiary="Company, its officers, agents, Affiliates and employees", ex="to the extent allowable by Texas law",
  uf="reciprocal City indemnity; continues on next page; all-caps OCR with spaces removed")
R("s8d", "8", '''NOTWITHSTANDINGTHEFOREGOING,THECITY SHALL NOT,HOWEVER,BE REQUIREDTO INDEMNIFY THE COMPANYAGAINSTCLAIMSCAUSEDBYTHECOMPANY'SSOLE NEGLIGENCEORWILLFULMISCONDUCT,ANDIFTHECITYINCURS CLAIMSTHATARECAUSEDBYTHECONCURRENTFAULTOR NEGLIGENCEOFCOMPANYANDTHECITY,THECITY'SOBLIGATION EQUIVALENTTOTHECITY'SOWNPERCENTAGEOF RESPONSIBILITYINACCORDANCEWITHTHELAWSOFTHESTATE OFTEXAS.''',
  "R6_security_remedy", "City indemnity excludes Company's sole negligence; concurrent fault apportioned", obligor="City", deontic="none",
  obj="City indemnity carve-out", exc="Company's sole negligence or willful misconduct", parent="s8c")

# ---------------- 10 Assignment ----------------
R("s101", "10.1", '''rights or obligations under this Agreement, in whole or in part, to an Affiliate, future owner of all or a portion of the Land or lessee of all or a portion of the Land or Project Improvements without the consent of the City, but upon written notice to the City (and upon such assignment the assigning entity shall be relieved of its covenants, commitments and obligations hereunder to the extent of the rights and obligations so assigned).''',
  "R8_governance", "assign to Affiliates, land buyers or lessees without City consent, with release", deontic="may", beneficiary="Company",
  obj="assignment of rights and obligations", act="written notice to the City", uf="opening words lost in OCR (subject 'Company may assign' inferred from heading and 10.4)")
R("s102", "10.2", '''whole or in part, to a financial institution or other lender for purposes of granting a Mortgage in the Land and/or improvements thereon without the consent of the City, but upon written notice to the City.''',
  "R8_governance", "collaterally assign to lenders without City consent", deontic="may", beneficiary="Company",
  obj="collateral assignment", act="written notice to the City", uf="opening words lost in OCR")
R("s103", "10.3", '''assigned remains a lessee, or its substantial equivalent, Company may transfer fee simple title to the Land to a third party and continue to exercise its rights and obligations under this Agreement, including but not limited to the Abatement, and may choose to retain its rights and obligations under this Agreement (in lieu of an assignment).''',
  "R8_governance", "sale-leaseback allowed while keeping Abatement", deontic="may", beneficiary="Company",
  obj="fee title transfer in sale/leaseback", act="Company or assignee remains lessee", uf="opening words lost in OCR")
R("s104a", "10.4", '''Except as otherwise provided by Sections 10.1, 10.2 and 10.3 herein, Company may not assign, transfer or otherwise convey any of its rights or obligations under this Agreement to any other person or entity without the consent of the City Council, which consent shall not be unreasonably withheld, conditioned or delayed, but conditioned on: (i) the prior approval of the assignee or successor and finding by the City Council that the proposed assignee or successor is financially capable of meeting the terms and conditions of this Agreement and (ii) prior execution by the proposed assignee or successor of a written agreement with the City under which the proposed assignee or successor agrees to assume and be bound by all covenants and obligations of Company under this Agreement.''',
  "R8_governance", "no other assignment without City Council consent (not unreasonably withheld)", deontic="shall_not",
  obj="assignment to other parties", exc="assignments under 10.1-10.3",
  ex="consent conditioned on financial-capability finding and written assumption agreement", enf="City Council", xr="10.1; 10.2; 10.3")
R("s104b", "10.4", '''Any attempted assignment other than an assignment pursuant to Sections 10.1, 10.2 or 10.3 without the City Council's prior consent shall constitute grounds for termination of this Agreement following ten (1o) calendar days after receipt of written notice from the City to Company (provided that the City shall only be entitled to send such termination notice after Company's failure to cure within the''',
  "R6_security_remedy", "City may terminate for unauthorized assignment after notice and cure", obligor="City", deontic="may", beneficiary="City",
  obj="termination for unauthorized assignment", act="attempted assignment without City Council consent",
  q=q("stated", "10", "days", "per_event"), t=t("receipt of written notice from the City", None, "ten (10) calendar days", None, "per_event"),
  enf="City", parent="s104a", uf="OCR renders ten as '(1o)'; the cure period referenced at the end is cut off")
R("s104c", "10.4", '''interest of Company of rights and/or obligations under this Agreement shall be deemed “Company" for all purposes under this Agreement.''',
  "R8_governance", "permitted successors are deemed 'Company'", obligor="none", deontic="none",
  obj="successor status", uf="start of sentence lost in OCR (page break)")

# ---------------- 11-14 ----------------
R("s11a", "11", '''Upon written request by Company to the City, the City will provide Company with a certificate stating, as of the date of the certificate, (i) whether this Agreement is in full force and effect and, if Company is in breach of this Agreement, the nature of the breach and the curative action required to cure the same; (ii) a statement as to whether this Agreement has been amended and, if so, the identity of each amendment; and (ii) any other factual matters reasonably requested that relate to this Agreement.''',
  "R5_information_verification", "City provides estoppel certificate on Company request", obligor="City", deontic="shall",
  obj="estoppel certificate", act="written request by Company", t=t("Company's written request", None, None, None, "per_event"))
R("s11b", "11", '''The City Manager or its authorized designee may execute, after review as to form by the City Attorney's Office, on behalf of the City, any estoppel certificate requested by the Company that is consistent with this Section 11. The City acknowledges that an estoppel certificate may be relied upon by transferees or successors in interest to the Company and by Mortgagees holding an interest in the Land.''',
  "R8_governance", "City Manager may sign estoppels; transferees and Mortgagees may rely on them", obligor="City", deontic="may",
  obj="estoppel certificate execution and reliance", parent="s11a")
R("s12", "12", '''This Agreement will be subject to all applicable federal, state and local laws, ordinances, rules and regulations.''',
  "R8_governance", "agreement subject to all applicable laws", obligor="none", deontic="none", obj="applicable law")
R("s13a", "13", '''Consequently, the City unconditionally and irrevocably waives all claims of sovereign and governmental immunity which it may have (including, but not limited to, immunity from suit and immunity to liability), if any, to the extent, but only to the extent, that a waiver is necessary to enforce specific performance of this Agreement (including all of the remedies provided under this Agreement) and to give full effect to the intent of the Parties under this Agreement.''',
  "R6_security_remedy", "City waives immunity to allow specific performance and agreement remedies", obligor="City", deontic="shall",
  obj="sovereign and governmental immunity", ex="only to the extent necessary to enforce specific performance and agreement remedies", enf="Company")
R("s13b", "13", '''Notwithstanding the foregoing, the waiver contained herein shall not waive any immunities that the City may have with respect to claims of injury to persons or property, which claims shall be subject to all of their respective immunities and to the provisions of the Texas Tort Claims Act. Further, the waiver of immunity herein is not enforceable by any party not a Party to this Agreement.''',
  "R6_security_remedy", "immunity waiver excludes tort claims and third parties", obligor="City", deontic="none",
  obj="scope of immunity waiver", exc="claims of injury to persons or property; non-parties", lb="Texas Tort Claims Act", parent="s13a")
R("s141a", "14.1", '''The City acknowledges that as of the Effective Date Company's proposed land use is consistent with and allowed pursuant to the C-4 (Commercial District) zoning classification of the Land. Moreover, the current Comprehensive Plan provides that uses consistent with this zoning classification are the most appropriate for the Land.''',
  "R8_governance", "City acknowledges data center use is allowed under C-4 zoning", obligor="City", deontic="none",
  obj="zoning consistency", lb="C-4 (Commercial District) zoning; Plan El Paso Comprehensive Plan")
R("s141b", "14.1", '''In the event that the City receives any request for a residential zoning classification within 250 feet of the Land, the City will''',
  "R8_governance", "City action required if residential rezoning requested within 250 feet", obligor="City", deontic="shall",
  obj="residential zoning requests near the Land", act="City receives a request for residential zoning within 250 feet of the Land",
  q=q("stated", "250", "feet", "other"), uf="the City's required action is lost in OCR (sentence truncated after 'the City will')")
R("s142a", "14.2", '''The City represents to the Company that no Applicable City Rule conflicts with the provisions of this Agreement.''',
  "R8_governance", "City represents no conflict with City rules", obligor="City", deontic="none", obj="Applicable City Rules")
R("s142b", "14.2", '''The City shall not add or modify any Applicable City Rule, including any zoning, land use or building regulation, with Land, the Company or the data center industry or in a manner that adversely affects the Project, the Land or the data center industry.''',
  "R8_governance", "City will not adopt rules targeting or adversely affecting the Project or data centers", obligor="City", deontic="shall_not",
  obj="Applicable City Rules", uf="OCR drops a line (likely 'the intent to specifically or inequitably target the Project, the'); scope of the restriction partly unreadable")
R("s143a", "14.3", '''During the Term, the City shall expedite the review and any response to the permits, approvals, maps, plans, inspections, applications and other requests in connection with the Land and Project Improvements (including staff review processing and actions by any boards and commissions).''',
  "R8_governance", "City expedites permits, plans and inspections for the Project", obligor="City", deontic="shall",
  obj="permit and plan review", t=t(None, None, None, "Term", None))
R("s143b", "14.3", '''The City shall appoint an appropriate staff member with knowledge and experience in the relevant subject area dedicated to the prompt review of any and all plans and the prompt performance of any and all inspections required for the design, construction, development and occupancy of the Project Improvements (or portion thereof), and''',
  "R8_governance", "City appoints dedicated staff member for prompt plan review and inspections", obligor="City", deontic="shall",
  obj="dedicated staff member", parent="s143a", uf="sentence truncated by OCR")
R("s144", "14.4", '''that are applicable solely to the Project, the Company, the Land, operators of intent to specifically or inequitably target the Project, the Company, the Land or the data center industry.''',
  "R4_fiscal_cost_sharing", "limit on City new Taxes targeting the Project or data center operators", obligor="City", deontic="none",
  obj="new Taxes", uf="operative verb lost in OCR; heading 'New Taxes' and parallel 14.2 suggest a City covenant not to impose Taxes that specifically or inequitably target the Project; deontic left as none because not legible")
R("s146a", "14.6", '''In connection with the negotiation and performance of this Agreement, the City represents and warrants that it has complied and covenants that it shall comply with all Applicable City Rules and applicable laws, including without limitation anti-corruption legislation, and that it has used and shall use only legitimate and ethical business practices.''',
  "R8_governance", "City complies with laws and uses ethical business practices", obligor="City", deontic="shall",
  obj="legal and ethical compliance", lb="anti-corruption legislation; Applicable City Rules")
R("s146b", "14.6", '''The performance of any obligations under this Agreement does not require the Company to submit any bid or otherwise participate in any procurement process of the City or to undertake any other obligations required by procurement laws and regulations of the City or other applicable law.''',
  "R8_governance", "no procurement process required of Company", obligor="none", deontic="none", obj="procurement requirements")

# ---------------- 16-23 ----------------
R("s16", "16", '''In the event any action is brought by either Party hereto against the other Party, relating to or arising out of this Agreement, the transaction described herein or the enforcement hereof, the prevailing Party shall be entitled to recover from the other Party the reasonable attorneys’fees,costs and expenses incurred in connection with the prosecution or defense of such action, including, without limitation, the costs and fees incurred in connection with the enforcement or collection of any judgment obtained in any such proceeding.''',
  "R6_security_remedy", "prevailing party recovers attorneys' fees and costs", obligor="either Party", deontic="shall",
  beneficiary="prevailing Party", payer="losing Party", obj="attorneys' fees and costs", act="action between the Parties relating to the Agreement", enf="prevailing Party")
R("s171a", "17.1", '''This Agreement shall not prevent or limit the Company from encumbering thereon, in any manner whatsoever by one or more Mortgages with respect to the construction, development, use or operation of the Project or any portion thereof.''',
  "R8_governance", "Company may encumber Land and improvements with Mortgages", deontic="may", beneficiary="Company",
  obj="Mortgages", uf="OCR drops part of a line")
R("s171b", "17.1", '''Upon the Company's request from time to time, the City shall meet with the Company and such Mortgagees to negotiate in good faith any such requests for interpretation or modification.''',
  "R8_governance", "City negotiates in good faith on Mortgagee interpretation/modification requests", obligor="City", deontic="reasonable_efforts",
  obj="Mortgagee requests", act="Company's request", t=t("Company's request", None, None, None, "per_event"),
  uf="following sentence ('The City shall not ...') truncated by page break/OCR and not coded")
R("s173a", "17.3", '''If requested in writing by a Mortgagee, the City shall deliver to such Mortgagee any notice of default delivered to the Company hereunder.''',
  "R6_security_remedy", "City copies default notices to requesting Mortgagee", obligor="City", deontic="shall", beneficiary="Mortgagee",
  obj="notice of default", act="Mortgagee's written request")
R("s173b", "17.3", '''Notwithstanding any statement to the contrary herein, a Mortgagee shall have the days after such Mortgagee receives such notice, during which period the City shall not exercise any remedies hereunder.''',
  "R6_security_remedy", "Mortgagee cure period during which City may not exercise remedies", obligor="City", deontic="shall_not", beneficiary="Mortgagee",
  obj="City remedies", act="Mortgagee receives notice of default", q=q("ambiguous", None, "days", "per_event"), parent="s173a",
  uf="length of the Mortgagee cure period is lost in OCR")
R("s174", "17.4", '''If this Agreement is terminated with respect to a portion of the Land by reason of any default by the Company or as a result of a bankruptcy proceeding of the Company, or if this Agreement is disaffirmed by a receiver, liquidator or trustee for the Company or its property, then the City, if requested by a Mortgagee, shall negotiate in good faith, with the most senior requesting Mortgagee, a new agreement for the Project as to such portion of the Land.''',
  "R8_governance", "City negotiates new agreement with senior Mortgagee after termination/disaffirmation", obligor="City", deontic="reasonable_efforts",
  beneficiary="most senior requesting Mortgagee", obj="replacement agreement", act="termination for Company default/bankruptcy or disaffirmation, and Mortgagee request")
R("s18", "18", '''If any law is enacted after the Effective Date that prohibits either Party from materially performing its duties and obligations under this Agreement or that affects the ability of Company to receive the Abatement hereunder, the Parties agree to meet and confer in good faith for a period of no less than thirty (30) and no more than ninety (9o)days to seek to effectuate an amendment to this Agreement that preserves, to the extent reasonably possible, the original intentions of the Parties under this Agreement, with the understanding that this Agreement cannot be amended without the approval of the City Council.''',
  "R7_contingent_adaptation", "meet and confer 30-90 days on amendment after adverse change in law", obligor="Parties", deontic="reasonable_efforts", sub="other",
  obj="amendment negotiation", act="new law prohibits performance or affects Company's ability to receive the Abatement",
  q=q("stated", "30", "days", "per_event", "90", "90", "maximum days of meet-and-confer"), ex="amendment requires City Council approval")
R("s19a", "19", '''Company may designate any trade secrets or confidential business information included in any report or other writing delivered to City pursuant to or in connection with thisAgreement by any method intended to clearly set apart the specific material that Company claims to be either its trade secrets or confidential business information that, if released, would give an advantage to competitors or result in unfair competitive injury to Company (such information, whether specifically designated by Company or not, collectively, “Confidential Business Information").''',
  "R8_governance", "Company may designate confidential business information in reports", deontic="may", beneficiary="Company",
  obj="Confidential Business Information")
R("s19b", "19", '''Unless or until the Texas Attorney General renders a final decision indicating that all or part of the information must be disclosed (after City opposes the release as described below), City shall redact or delete any Confidential Business Information from any records it makes available for inspection''',
  "R8_governance", "City redacts Confidential Business Information from public records", obligor="City", deontic="shall",
  obj="Confidential Business Information", exc="Texas Attorney General final decision requiring disclosure", lb="Texas Public Information Act")
R("s19c", "19", '''any request to inspect or obtain copies of public records relating to this Agreement or the Project, City shall provide written notice of the same to Company, which notice shall include a copy of such request. Such notice shall also include instructions and deadline(s) for Company to make its argument of confidentiality to the Texas Attorney General.''',
  "R8_governance", "City notifies Company of public records requests with copy and instructions", obligor="City", deontic="shall",
  obj="notice of public records request", act="receipt of a public records request relating to the Agreement or Project", uf="start of sentence lost in OCR")
R("s19d", "19", '''City shall not allow inspection or provide copies of any such requested records until Company shall have had not less than 10 Business Days (following and excluding the day on which Company receives such notice) to determine whether to contest the right of any party to inspect or receive copies of such records.''',
  "R8_governance", "City withholds requested records for at least 10 Business Days", obligor="City", deontic="shall_not",
  obj="release of requested records", q=q("stated", "10", "days", "per_event"),
  t=t("Company's receipt of notice", None, None, "not less than 10 Business Days", "per_event"), uf="unit is Business Days")
R("s19e", "19", '''Additionally, upon such a request for public records and within the time periods required pursuant to the Texas Public Information Act ("TPIA"), City shall submit a brief to the Texas Attorney General's Office opposing the release of any Confidential Business Information and identifying the basis for any claimed exceptions under the TPIA; provided, however, nothing herein shall prevent or limit Company's right to claim any exemption from disclosure it believes applicable directly to the Texas Attorney General.''',
  "R8_governance", "City briefs Attorney General opposing release of confidential information", obligor="City", deontic="shall",
  obj="brief to Texas Attorney General", act="public records request", lb="Texas Public Information Act")
R("s19f", "19", '''City shall not allow inspection or provide copies of any Confidential Business Information unless and until the Texas Attorney General renders a final decision indicating that all or part of the information must be disclosed (after opposing the release of such information as described above and pursuant to the processes outlined in the TPIA).''',
  "R8_governance", "City withholds confidential information until Attorney General final decision", obligor="City", deontic="shall_not",
  obj="Confidential Business Information", lb="Texas Public Information Act")
R("s19g", "19", '''Any such action to enjoin the release of Confidential Business Information may be brought in the name of Company or City. The costs, damages, if any, and attorneys’ fees in any proceeding commenced by Company or at its request by City to prevent or enjoin the release of Confidential Business Information in''',
  "R6_security_remedy", "allocate costs of actions to enjoin release of confidential information", obligor="Parties", deontic="none",
  obj="costs of injunction proceedings", uf="sentence truncated by OCR; who bears the costs is not legible (likely Company)")
R("s20a", "20", '''The Parties will do all things reasonably necessary or appropriate to carry out the objectives, terms and provisions of this Agreement and to aid and assist each other in carrying out such objectives, terms and provisions, including without limitation, the City facilitating approval of City permits, documents, and other instruments as may be reasonably necessary in carrying out such objectives.''',
  "R8_governance", "mutual assistance, incl. City facilitating permit approvals", obligor="Parties", deontic="reasonable_efforts",
  obj="mutual assistance")
R("s20b", "20", '''In case of any disputes arising under this Agreement, the City and Company agree to attempt to resolve such disputes through good faith negotiations between authorized representatives of both Parties. If necessary, both Parties agree to submit a dispute to a non-binding mediation.''',
  "R8_governance", "negotiate in good faith, then non-binding mediation of disputes", obligor="Parties", deontic="reasonable_efforts",
  obj="dispute resolution", act="dispute arising under the Agreement")
R("s20c", "20", '''If a dispute cannot be resolved through non-binding mediation, either Party may pursue any available''',
  "R6_security_remedy", "either Party may litigate (or agree to arbitrate) after failed mediation", obligor="either Party", deontic="may",
  obj="legal remedies", act="dispute unresolved through non-binding mediation", parent="s20b", xr="16",
  uf="sentence continues on next page: court per Section 16 or binding arbitration if both agree")
R("s21", "21", '''The City represents and warrants to the Company that (a) the City has the full power and authority to enter into this Agreement and to perform its obligations hereunder, (b) this Agreement is a valid and binding obligation, enforceable against the City in accordance with the terms hereof and (c) the execution and delivery of this Agreement has been validly authorized by all necessary governmental or other action and does not conflict''',
  "R8_governance", "City warrants authority and enforceability of the Agreement", obligor="City", deontic="none",
  obj="authority and enforceability", uf="sentence truncated by OCR; preceding sentence records City Council approval on December 5, 2023")
R("s22", "22", '''The provisions and conditions of this Agreement are solely for the benefit of the Parties, including any successor or permitted assign of Company, and are not intended to create any rights, contractual or otherwise, to any other person or entity.''',
  "R6_security_remedy", "no third-party rights or standing", obligor="none", deontic="none", obj="third-party rights")
R("s23", "23", '''It is expressly understood and agreed by the Parties to this Agreement that if the performance of any obligations hereunder is delayed by reason of Force Majeure, the Party so obligated or permitted shall be excused from doing or performing the same during such period of delay, so that the time period applicable to such design or construction requirement and the completion deadline shall be extended for a period of time equal to the period such Party was delayed; provided, however, in all cases, only to the extent that the Party claiming Force Majeure (1) did not cause such Force Majeure condition, and (2) throughout the pendency of such Force Majeure condition, utilizes commercially reasonable efforts to minimize the impact and delays caused by such Force Majeure condition.''',
  "R7_contingent_adaptation", "excuse and extend deadlines day-for-day for Force Majeure delays", obligor="either Party", deontic="none", sub="force_majeure",
  obj="performance deadlines", act="performance delayed by Force Majeure",
  ex="claiming Party did not cause it and uses commercially reasonable efforts to minimize delay", xr="2(Force Majeure); 4.1",
  uf="no notice requirement for claiming Force Majeure is stated")
R("s26", "26", '''Notwithstanding anything to the contrary herein, this Agreement shall not be amended unless executed in writing by both Parties and approved by the City Council.''',
  "R8_governance", "amendments require written execution by both Parties and City Council approval", obligor="Parties", deontic="shall_not",
  obj="amendment of the Agreement", enf="City Council")
R("s29", "29", '''member of the City Council, any member of the City Planning and Zoning Commission or any member of the governing body of any taxing unit with jurisdiction in the Zone.''',
  "R8_governance", "conflict-of-interest limit involving City Council, P&Z or taxing-unit officials", obligor="none", deontic="none",
  obj="conflicts of interest", lb="Chapter 312, Texas Tax Code (likely Sec. 312.204(d))",
  uf="operative words lost in OCR; likely a representation that the Land is not owned or leased by any such official")
R("s30", "30", '''This Agreement does not abrogate any rights established or preserved by any applicable law, or by the Water and Wastewater Agreement or by any other agreement or contract executed by the City and the Company or an Affiliate in connection with the Project, or that have vested or may vest pursuant to common law or otherwise.''',
  "R8_governance", "preserve vested rights under law and related agreements (e.g., Water and Wastewater Agreement)", obligor="none", deontic="none",
  obj="vested rights", xr="Water and Wastewater Agreement; other Project agreements",
  uf="cross-document reference to the Water and Wastewater Agreement with EPWater and other Project agreements (incl. 380 Program Agreement)")

# ---------------- Exhibits ----------------
R("xB", "Exh.B(1)", '''(1) Initial Completion Report to be accompanied by invoices and proof of payment for dollars reported necessary toproperly document the abovereferenced totals.''',
  "R5_information_verification", "attach invoices and proof of payment to Initial Completion Report", obj="invoices and proof of payment",
  ver="self_report", parent="r441a", uf="OCR drops part of the note")
R("xC", "Exh.C", '''Numbe Employer RedactedEmployee Start Date Full-Time Meetswage r Number (Yes/No) requirement (last 3 digits) (Yes/No)''',
  "R5_information_verification", "report each job's start date, full-time status and wage compliance", obligor="Company", deontic="none",
  obj="Employment Report form fields", ver="self_report", parent="r442a", uf="form column headers only; OCR splits 'Number'")
R("xD", "Exh.D(1)", '''(1）Subsequent Investment Report to be accompanied by invoices and proof of payment for any dollars reportednecessary toproperlydocument the abovereferenced totals.''',
  "R5_information_verification", "attach invoices and proof of payment to Subsequent Investment Report", obj="invoices and proof of payment",
  ver="self_report", parent="r443a")
R("xE1", "Exh.E(1)", '''1)the Project Improvements for Phase have been completed and all improvements for such Phase have been constructed or installed pursuant to said Agreement,''',
  "R5_information_verification", "certify Phase improvements completed per Agreement", obligor="Company", deontic="none",
  obj="compliance certification content", ver="self_report", parent="r444b")
R("xE3", "Exh.E(3)", '''3)all other terms and conditions of this Agreement have been complied with.''',
  "R5_information_verification", "certify all other terms complied with", obligor="Company", deontic="none",
  obj="compliance certification content", ver="self_report", parent="r444b")
R("xEalt", "Exh.E(alt)", '''The Company is not in compliance with the Agreement because Company does not meet the following requirements for the current year (list all that apply):''',
  "R5_information_verification", "alternatively certify non-compliance and list unmet requirements", obligor="Company", deontic="none",
  obj="non-compliance certification", ver="self_report", parent="r444b")

# ---------------- ledger ----------------
TITLES = {
    "Recital J": "Recital - link to 380 Economic Development Program Agreement",
    "3": "Term; Company termination right", "4.1": "Investment Commitment", "4.2": "Phasing; Timing of Development",
    "4.3": "Employment Commitment", "4.4.1": "Initial Completion Report", "4.4.2": "Employment Report",
    "4.4.3": "Subsequent Investment Report", "4.4.4": "Annual Certification", "4.5": "El Paso Companies and M/WBE Companies",
    "4.7": "Inspections of Land and Project Improvements", "4.8": "Real Property Ownership; Use of Land",
    "5.1": "Abatement - Initial Project Improvements", "5.2": "Abatement - Subsequent Phases", "5.3": "Commencement of Abatement Period",
    "5.4": "Remaining Taxes Not Abated", "6.1": "Failure to Meet Investment Commitment", "6.2": "Failure to Timely Cause Commencement of Construction",
    "6.3": "Failure to Meet Employment Commitment", "6.3.1": "Jobs 41-49: proportional Abatement reduction", "6.3.2": "Jobs 40 or less: no Abatement",
    "6.4": "Failure to Pay City Taxes", "6.5": "Foreclosure", "6.6": "Failure to Submit Reports", "6.7": "Knowing Employment of Undocumented Workers",
    "6.8": "General Breach", "6.9": "City's Sole Remedy in the Event of Breach", "6.10": "Repayment for Failure to Meet Investment Commitment / Completion Date",
    "6.11": "Mutual Waiver of Consequential Damages", "6.12": "No Cross-Defaults", "7": "Independent Contractor", "8": "Indemnification and Release",
    "10.1": "Assignment - Affiliates and Future Owners or Lessees", "10.2": "Collateral Assignment", "10.3": "Sale/Leaseback", "10.4": "Other Assignment",
    "11": "Estoppel Certificate", "12": "Compliance with Laws", "13": "Limited Waiver of Immunity", "14.1": "Future Land Uses and Zoning",
    "14.2": "Compliance With and Changes in Applicable City Rules", "14.3": "Expedited Permitting", "14.4": "New Taxes",
    "14.6": "Ethical Business Practices; No Procurement Process", "16": "Venue and Jurisdiction; Attorneys' Fees", "17.1": "Mortgages",
    "17.3": "Mortgagee Notice and Cure Rights", "17.4": "Disaffirmation", "18": "Severability; Conflicting Law", "19": "Confidential Information",
    "20": "Mutual Assistance; Dispute Resolution", "21": "City Procedures and Actions", "22": "No Third Party Rights", "23": "Force Majeure",
    "26": "Entirety of Agreement (amendment rule)", "29": "Conflicts of Interest", "30": "Effect on Other Vested Rights",
    "Exh.B(1)": "Exhibit B - Form of Initial Completion Report, note (1)", "Exh.C": "Exhibit C - Form of Employment Report",
    "Exh.D(1)": "Exhibit D - Form of Subsequent Investment Report, note (1)", "Exh.E(1)": "Exhibit E - Certificate of Compliance item 1)",
    "Exh.E(3)": "Exhibit E - Certificate of Compliance item 3)", "Exh.E(alt)": "Exhibit E - alternative non-compliance certification",
}

SKIPPED = [
    ("preamble", "definition_without_threshold"),
    ("Recital A", "recital"), ("Recital B", "recital"), ("Recital C", "recital"), ("Recital D", "recital"),
    ("Recital E", "recital"), ("Recital F", "recital"), ("Recital G", "recital"), ("Recital H", "recital"),
    ("Recital I", "recital"), ("NOW THEREFORE", "boilerplate"),
    ("1", "boilerplate"),
    ("2", "other: introductory sentence of Definitions section; individual definitions listed separately"),
    ("2(380 Program Agreement)", "definition_without_threshold"), ("2(Affiliate)", "definition_without_threshold"),
    ("2(Applicable City Rules)", "definition_without_threshold"), ("2(Annual Compliance Certificate)", "definition_without_threshold"),
    ("2(Business Day)", "definition_without_threshold"), ("2(City Council)", "definition_without_threshold"),
    ("2(Code)", "definition_without_threshold"),
    ("2(Commencement of Construction)", "other: definition illegible in OCR (only 'land has commenced.' survives)"),
    ("2(Comprehensive Plan)", "definition_without_threshold"), ("2(Confidential Business Information)", "definition_without_threshold"),
    ("2(Contract of Sale for the Land)", "definition_without_threshold"), ("2(Data Center)", "definition_without_threshold"),
    ("2(Effective Date)", "definition_without_threshold"), ("2(El Paso Certified M/WBE Company)", "definition_without_threshold"),
    ("2(El Paso Company(ies))", "definition_without_threshold"), ("2(Employment Commitment)", "definition_without_threshold"),
    ("2(Employment Commitment Date)", "definition_without_threshold"), ("2(Employment Report)", "definition_without_threshold"),
    ("2(EPCAD)", "definition_without_threshold"), ("2(Initial Completion Report)", "definition_without_threshold"),
    ("2(Initial Project Improvements Boundary)", "definition_without_threshold"), ("2(Mortgage)", "definition_without_threshold"),
    ("2(Mortgagee)", "definition_without_threshold"), ("2(Ordinance)", "definition_without_threshold"),
    ("2(Phase 1)", "definition_without_threshold"), ("2(Policy)", "definition_without_threshold"), ("2(Project)", "definition_without_threshold"),
    ("2(Project Improvements)", "definition_without_threshold"),
    ("2(Reports)", "other: definition mostly illegible in OCR (only '...Subsequent Investment Report(s) (if any).' survives); no threshold"),
    ("2(Subsequent Investment Report)", "definition_without_threshold"), ("2(Subsequent Investment Threshold)", "definition_without_threshold"),
    ("2(Subsequent Phase Boundary)", "definition_without_threshold"), ("2(Tax Account)", "definition_without_threshold"),
    ("2(Taxable Value)", "definition_without_threshold"), ("2(Taxes)", "definition_without_threshold"), ("2(Term)", "definition_without_threshold"),
    ("2(TPIA)", "definition_without_threshold"), ("2(Water and Wastewater Agreement)", "definition_without_threshold"),
    ("2(Zone)", "definition_without_threshold"),
    ("4", "other: article heading 'Company's Obligations and Commitments' only; subsections coded separately"),
    ("4.4", "other: heading 'Reports and Filings' only; subsections 4.4.1-4.4.4 coded separately"),
    ("4.6", "other: intentionally omitted"),
    ("5", "other: article heading 'Tax Abatement' only"),
    ("6", "other: article heading only"),
    ("9", "boilerplate"),
    ("10", "other: article heading 'Assignment and Successors' only; subsections coded separately"),
    ("14", "other: article heading 'Additional Provisions' only"),
    ("14.5", "boilerplate"),
    ("15", "boilerplate"),
    ("17", "other: article heading 'Mortgages' only"),
    ("17.2", "other: Mortgagee Not Obligated - text illegible in OCR (only 'the terms set forth in this Agreement.' survives)"),
    ("24", "boilerplate"), ("25", "boilerplate"), ("27", "boilerplate"), ("28", "boilerplate"),
    ("signature pages", "boilerplate"),
    ("Exhibits list", "boilerplate"),
    ("Exh.A", "other: legal description"),
    ("Exh.B", "other: blank reporting form table (investment columns); operative note coded under Exh.B(1)"),
    ("Exh.D", "other: blank reporting form table (investment columns); operative note coded under Exh.D(1)"),
    ("Exh.E", "other: form heading and filing instruction (April 30 annually), duplicate of 4.4.4 row; certification items coded separately"),
    ("Exh.E(2)", "other: certification item 2) illegible in OCR"),
]


def build():
    rows = []
    keymap = {}
    for i, r in enumerate(ROWS):
        keymap[r["_key"]] = f"{PID}-{401 + i:03d}"
    assert 401 + len(ROWS) - 1 <= 699
    bad = []
    for r in ROWS:
        pg = find_page(r["statement_text"])
        if pg is None:
            bad.append(r["_key"])
            pg = -1
        out = {"stmt_id": keymap[r["_key"]], "project_id": PID,
               "parent_stmt_id": keymap[r["_parent"]] if r["_parent"] else None,
               "alternative_of": keymap[r["_alt"]] if r["_alt"] else None,
               "page": pg + OFFSET if pg > 0 else pg}
        for k, v in r.items():
            if not k.startswith("_"):
                out[k] = v
        rows.append(out)
    if bad:
        print("SPAN NOT FOUND:", bad)
    # ledger
    secs, order = {}, []
    for o in rows:
        loc = o["locator"]
        if loc not in secs:
            secs[loc] = []
            order.append(loc)
        secs[loc].append(o["stmt_id"])
    sections = []
    for loc in order:
        short = loc[4:]
        title = TITLES.get(short)
        if title is None:
            m = re.match(r"2\((.*)\)$", short)
            title = f"Definition - {m.group(1)}" if m else short
        sections.append({"locator": loc, "title": title, "rows": secs[loc]})
    skipped = [{"locator": "312:" + l, "reason": rsn} for l, rsn in SKIPPED]
    dup = set(secs) & {s["locator"] for s in skipped}
    assert not dup, dup
    (OUT / "elpaso_312.jsonl").write_text("\n".join(json.dumps(o, ensure_ascii=False) for o in rows) + "\n", encoding="utf-8")
    (OUT / "elpaso_312.ledger.json").write_text(json.dumps({"sections": sections, "skipped": skipped}, indent=1, ensure_ascii=False), encoding="utf-8")
    print(len(rows), "rows;", len(sections), "sections;", len(skipped), "skipped; offset", OFFSET)


build()
