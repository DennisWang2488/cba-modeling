"""Build elpaso_DA.jsonl + ledger for E:\\DDid\\sources\\pdftext\\elpaso_road.txt (codebook v1.3)."""
import json
from pathlib import Path

import re
OUT = Path(__file__).parent
PID = "elpaso"
rows = []
n = [700]

# --- source alignment: map typed quote onto the exact raw source span (header-tolerant) ---
RAW = Path(r"E:\DDid\sources\pdftext\elpaso_road.txt").read_text(encoding="utf-8", errors="ignore")
HDR = re.compile(r"=====PAGE \d+=====\s*Winstead draft 10\.29\.24\s*Development Agreement for Road Improvements\s*.\s*Stand Roberts Sr\. Avenue\s+Page \d+\s*24-478-TRAN-600551-JSG")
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
    if i < 0 or _SQ.find(s, i + 1) >= 0 and len(s) < 40:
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


def R(pdfpage, locator, text, ig, obligor, otype, deontic, aim, obj, role, *, parent=None, alt=None,
      beneficiary="unstated", payer=None, cond="none stated", constraint=None, exception=None, q=None, t=None,
      verification="none_stated", enforcer=None, remedy="none stated", legal=None, subtype=None, xref=None, flag=None):
    n[0] += 1
    sid = f"{PID}-{n[0]:03d}"
    al = align(text)
    if al is None:
        print("WARN no alignment:", sid, text[:60])
        quote = " ".join(text.split())
    else:
        quote, pg, crosses = al
        if pg != pdfpage:
            print(f"note {sid}: start page {pg} (given {pdfpage}) -> using {pg}")
            pdfpage = pg
        if crosses:
            note = "span crosses a page break; running page header included verbatim"
            flag = f"{flag} | {note}" if flag else note
    rows.append({
        "stmt_id": sid, "project_id": PID, "parent_stmt_id": parent, "alternative_of": alt,
        "page": 95 + pdfpage, "locator": locator, "statement_text": quote,
        "ig_type": ig, "obligor": obligor, "obligor_type": otype, "deontic": deontic, "aim": aim,
        "object_direct": obj, "beneficiary": beneficiary, "payer": payer, "activation_condition": cond,
        "execution_constraint": constraint, "exception": exception, "quantity": q or Q(), "time": t or T(),
        "verification": verification, "enforcer": enforcer, "remedy": remedy, "legal_basis": legal,
        "role_L1": role, "adaptation_subtype": subtype, "cross_reference": xref, "uncertainty_flag": flag,
        "codebook_version": "v1.3",
    })
    return sid


# ---------------- Resolution (pdf p2) ----------------
res2 = R(2, "RES:2",
         "THAT the City approves the allocation of funds from the Texas Economic Development Incentive Program to fund the intersection improvements at Stan Roberts and US-54 to support and facilitate development of the approximate 1,039 acres ofland on the north side of Stan Roberts Sr. Avenue, west of U.S. Highway 54 within the City of El Paso, Texas in connection with the development contemplated in the Chapter 380 Economic Development Program Agreement entered into between the City of El Paso and Wurldwide LLC, a Delaware limited liability company, in an amount not to exceed $5,000,000",
         "constitutive", "City Council", "city", "none",
         "allocate up to $5M of TED Program funds to Stan Roberts/US-54 intersection improvements",
         "TED Program funds", "R4_fiscal_cost_sharing", beneficiary="Wurldwide LLC / Company's Property development",
         payer="City (TED Program)", cond="in connection with development under the Chapter 380 Agreement",
         q=Q("stated", "5000000", "USD", "total", cap="5000000"), t=T(frequency="one_time"),
         legal="TED Program - Policy and Guidelines (Jan 20, 2021)", xref="Chapter 380 Economic Development Program Agreement",
         flag="Cross-document: allocation is 'not to exceed $5,000,000' for 'intersection improvements', but the Development Agreement (DA:4.2.1) promises reimbursement of ALL Development Costs with no stated cap, and DA:2 'Road Improvements' expressly EXCLUDES intersection improvements; unclear whether the $5M cap binds the DA Reimbursement. References the separately coded 380 Agreement.")
R(2, "RES:3",
  "THAT the City Manager , or designee, be authorized to execute any budget transfers and associated agreements in order to effectuate the intent of this Resolution.",
  "regulative", "City Manager, or designee", "city", "may",
  "authorize City Manager to execute budget transfers and associated agreements", "budget transfers and associated agreements",
  "R8_governance", cond="none stated", xref="RES:2",
  flag="This authorization is the vehicle for executing the Development Agreement (per the City Attorney memo); the Resolution does not name the DA itself.")

# ---------------- DA Definitions (pdf p5-7) ----------------
ntp = R(5, "DA:2(Approvals Deadline)",
        "The City shall issue a notice to proceed to Company to begin construction of the First Segment of Stan Roberts once plans have been approved by the City for construction of the First Segment of Stan Roberts",
        "regulative", "City", "city", "shall", "issue notice to proceed for First Segment once plans approved",
        "notice to proceed (First Segment of Stan Roberts)", "R8_governance", beneficiary="Company",
        cond="City approval of plans for the First Segment of Stan Roberts", t=T(start_event="City approval of First Segment plans", frequency="one_time"),
        xref="Recital A; 380 Agreement",
        flag="The notice to proceed is for the First Segment, which is built under the separately coded 380 Agreement; here it only fixes the Approvals Deadline that drives DA:4.1 and DA:4.2.4.")
R(5, "DA:2(Approvals Deadline)",
  "which approval shall not be unreasonably withheld or delayed",
  "regulative", "City", "city", "shall_not", "not unreasonably withhold or delay First Segment plan approval",
  "approval of First Segment construction plans", "R8_governance", parent=ntp, beneficiary="Company",
  cond="Company submits plans for the First Segment of Stan Roberts", xref="Recital A")
R(6, "DA:2(Approvals Deadline)",
  "If the City has not issued such a notice to proceed within ten (10) days of approval of the plans for construction of the First Segment of Stan Roberts, then such approval of the plans shall serve as the notice to proceed and the date of such approval of the plans shall be the Approvals Deadline for all purposes hereunder.",
  "constitutive", "City", "city", "none", "deem plan approval the notice to proceed after 10 days",
  "Approvals Deadline", "R7_contingent_adaptation", parent=ntp, beneficiary="Company",
  cond="City has not issued notice to proceed within 10 days of plan approval",
  q=Q("stated", "10", "days", "per_event"), t=T(start_event="approval of First Segment plans", deadline_complete="within ten (10) days of approval of the plans", frequency="one_time"),
  subtype="substitution")
R(6, "DA:2(Development Costs)",
  "Development C osts means the aggregate of the following costs expended or caused to be expended by or on behalf of Company or an Affiliate relating to design, construction and installation of the Road Improvements and related infrastructur e, including costs such as acquisition costs (including but not limited to the cost of obtaining any easements) ; site development and construction costs ; general contractor and subcontractor fees; construction management fees; the costs of supplies, materi als, equipment, traffic control and construction labor; structures; paving; clearing and grading; demolition; environmental remediation; lighting; signage; landscaping; engineering fees and costs; surveying costs; fees of consultants; architectural and des ign fees; legal fees; financing costs , fees and interest; the costs of any payment, performance or maintenance bonds, if any; material testing costs; staking costs; permit, inspection, re- inspection, development, and other C ity fees (if applicable); insurance and taxes directly related to the construction of the Road Improvements; and other costs and fees for the construction and completion of the Road Improvements (or portion thereof).",
  "constitutive", "none", "none", "none", "define reimbursable Development Costs broadly, incl. financing, legal, bonds",
  "Development Costs", "R9_definitions_scope", beneficiary="Company",
  q=Q("ambiguous", "aggregate of listed costs", "USD", "total"), xref="DA:4.2.1",
  flag="Defines the base of the uncapped Reimbursement (DA:4.2.1); includes financing costs, interest and legal fees; no dollar figure stated.")
R(6, "DA:2(Force Majeure)",
  "Force Majeure shall mean any delay due to any of the following acts or events:",
  "constitutive", "none", "none", "none", "define Force Majeure by 16 listed categories incl. City permit delays",
  "Force Majeure", "R9_definitions_scope", xref="DA:22",
  flag="List (i)-(xvi) spans pp.6-7; notably (iii) includes unreasonable City delays in permits/inspections and (xiv)-(xv) inability to obtain TxDOT approval or easements; (xvi) is an open-ended catch-all. Operative effect coded at DA:22.")
R(7, "DA:2(Force Majeure)",
  "including unreasonable delays by the City (based on the then- current workload of the City department(s) responsible for undertaking the activity in question) in issuing any permits, consents, or certificates of occupancy or conducting any inspections , but excluding delays due to work conditions that violate applicable codes and regulations",
  "constitutive", "none", "none", "none", "count unreasonable City permitting/inspection delays as Force Majeure",
  "Force Majeure (iii)", "R9_definitions_scope", exception="delays due to work conditions that violate applicable codes and regulations",
  xref="DA:22", flag="A City-caused delay excuses Company performance, but DA:22 excludes the City's own 4.1 and payment obligations from Force Majeure.")
ri = R(7, "DA:2(Road Improvements)",
       "Road Improvements means improvements to Stan Roberts Sr. Avenue to include the reconstruction and widening of approximately 1,150 linear feet of Stan Roberts Sr. Avenue, in the approximate location labeled as \"approximate limits of Stan Roberts Sr. Ave. improvements extension (designed and installed by Developer)\" on Exhibit \" B\" hereto, which will include : a four lane divided road (two lanes in each direction); two- way left turn lane; shared use path with landscaped parkways; and street illumination, as further illustrated on the street cross -section included with Exhibit \"C\" attached hereto or any equivalent cross -section included as part of the City's adopted Street Design Manual, and mutually agreed upon by Company and City .",
       "constitutive", "none", "none", "none", "define Road Improvements: ~1,150 ft four-lane divided road with path and lighting",
       "Road Improvements", "R9_definitions_scope", beneficiary="City residents and businesses",
       q=Q("stated", "1150", "feet", "total"), legal="City's adopted Street Design Manual",
       xref="Exh. B; Exh. C", flag="Length is 'approximately'; Exhibits B and C are graphics with no extractable text.")
R(7, "DA:2(Road Improvements)",
  "Otherwise stated, Company may elect, in its discretion, to comply with the street cross -section included with Exhibit \"C\" or the parties may mutually agree on another equivalent street cross-section included as part of the City's adopted Street Design Manual.",
  "regulative", "Company", "developer", "may", "choose Exhibit C cross-section or a mutually agreed equivalent",
  "street cross-section", "R7_contingent_adaptation", parent=ri, alt=ri,
  cond="Company election in its discretion (Exhibit C) or mutual agreement (equivalent Street Design Manual section)",
  legal="City's adopted Street Design Manual", subtype="alternative_path", xref="Exh. C",
  flag="Alternative design path; base design is the Exhibit C cross-section inside the definition row.")
R(7, "DA:2(Road Improvements)",
  "The Road Improvements will include storm drainage improvements within the road right -of-way.",
  "constitutive", "none", "none", "none", "include storm drainage within right-of-way in Road Improvements",
  "storm drainage improvements", "R9_definitions_scope", parent=ri)
R(7, "DA:2(Road Improvements)",
  "The Road Improvements do not include any traffic control devices (except for those ordinarily included within the right-of-way such as lighting or High -Intensity Activated Crosswalk (HAWK) signals), intersection improvements, or traffic signals",
  "constitutive", "none", "none", "none", "exclude traffic control devices, intersection improvements and signals from scope",
  "scope of Road Improvements", "R9_definitions_scope", parent=ri,
  exception="lighting or HAWK signals ordinarily within the right-of-way",
  flag="Tension with RES:2, which allocates TED funds to 'intersection improvements at Stan Roberts and US-54'; the DA funds road widening and excludes intersection work.")
R(7, "DA:2(Road Improvements)",
  "the City agrees that it will not require Company to design or construct any such intersection improvements , traffic signals or traffic control devices",
  "regulative", "City", "city", "shall_not", "not require Company to build intersection improvements, signals or traffic controls",
  "intersection improvements, traffic signals, traffic control devices", "R8_governance", parent=ri, beneficiary="Company")
R(7, "DA:2(Road Improvements)",
  "Further, t he Road Improvements do not include water or sewer improvements.",
  "constitutive", "none", "none", "none", "exclude water and sewer improvements from Road Improvements",
  "scope of Road Improvements", "R9_definitions_scope", parent=ri)

# ---------------- 3 Term ----------------
R(8, "DA:3",
  "This Agreement will take effect on the last date of execution of this Agreement by all Parties (the \"Effective Date\" ) and, unless terminated earlier in accordance with its terms and conditions, will expire on the date Company has received t he full Reimbursement (the \"Term\").",
  "constitutive", "City and Company", "both", "none", "run Agreement from last execution until full Reimbursement received",
  "Term", "R8_governance", t=T(start_event="last date of execution by all Parties", duration="until Company has received the full Reimbursement"),
  xref="DA:4.2.1", flag="Term is open-ended; tied to full Reimbursement rather than a calendar date.")

# ---------------- 4.1 City's obligations ----------------
c41a = R(8, "DA:4.1",
         "The City agrees to (i) diligently coordinate with the Texas Department of Transportation (\" TxDOT\") regarding construction of the Road Improvements;",
         "regulative", "City", "city", "shall", "diligently coordinate with TxDOT on Road Improvements construction",
         "coordination with TxDOT", "R8_governance", beneficiary="Company", constraint="diligently",
         remedy="no cure period (DA:6.1); Company may terminate, seek specific performance or other remedies (DA:6.1); Company may terminate or continue (DA:4.2.4)",
         xref="DA:6.1; DA:4.2.4; DA:22")
c41b = R(8, "DA:4.1",
         "and (ii) obtain all r equired approvals, if any, from TxDOT for the construction of the Road Improvements, including without limitation TxDOT approval for the Road Improvements to tie -into the existing intersection of Stan Roberts Sr. Avenue with U.S. Highway 54 and provide Co mpany with written confirmation of such approval(s) (\"TxDOT Approval\") on or prior to the Approvals Deadline.",
         "regulative", "City", "city", "shall", "obtain TxDOT approvals and give written confirmation by Approvals Deadline",
         "TxDOT approvals for Road Improvements", "R8_governance", beneficiary="Company",
         t=T(start_event="Effective Date", deadline_complete="on or prior to the Approvals Deadline", frequency="one_time"),
         verification="self_report", enforcer="Company",
         remedy="no cure period and not excused by Force Majeure (DA:6.1, DA:22); if unmet, Company released from construction and may terminate (DA:4.2.4)",
         xref="DA:2(Approvals Deadline); DA:4.2.4; DA:6.1; DA:22",
         flag="Approvals Deadline is set by the First Segment notice to proceed under the separately coded 380 Agreement.")
c41c = R(8, "DA:4.1",
         "Further, the City agrees to obtain any third -party rights -of-way, consents, or easements needed for the construction and/or use of the Road Improvements (if any are required for such construction and/or use) on or prior to the Approvals Deadline.",
         "regulative", "City", "city", "shall", "obtain needed third-party rights-of-way and easements by Approvals Deadline",
         "third-party rights-of-way, consents, easements", "R1_physical_mitigation", beneficiary="Company",
         t=T(deadline_complete="on or prior to the Approvals Deadline", frequency="one_time"), enforcer="Company",
         remedy="no cure period (DA:6.1); Company may terminate or continue with Reimbursement (DA:4.2.4)",
         xref="DA:2(Approvals Deadline); DA:4.2.4; DA:6.1",
         flag="City in-kind input (land rights) to a developer-built road; R1 vs R8 judgment.")
R(8, "DA:4.1",
  "Any costs paid or incurred in obtaining such third- party rights-of-way, consents, or easements shall be at the sole cost and expense of the City .",
  "regulative", "City", "city", "shall", "bear all costs of acquiring third-party rights-of-way and easements",
  "right-of-way acquisition costs", "R4_fiscal_cost_sharing", parent=c41c, beneficiary="Company", payer="City",
  q=Q("absent", unit="USD"))
R(8, "DA:4.1",
  "Nothing in this subsection is intended to constitute a delegation of the police powers or governmental authority of the City.",
  "constitutive", "City", "city", "none", "disclaim delegation of City police powers", "police powers",
  "R9_definitions_scope")
R(8, "DA:4.1",
  "Further, the Parties agree to cooperate in any future amendments to this Agreement needed to enable Company to construct the Road Improvements.",
  "regulative", "City and Company", "both", "shall", "cooperate on future amendments needed to enable construction",
  "amendments to Agreement", "R8_governance", beneficiary="Company", cond="amendment needed to enable construction",
  xref="DA:25", flag="Amendments also require City Council approval (DA:17, DA:25).")

# ---------------- 4.2.1 ----------------
build = R(8, "DA:4.2.1",
          "Subject to the City obtaining both (i) TxDOT Approval and (ii) any third-party rights-of-way, consents, or easements needed for the Road Improvements prior to the Approvals Deadline and subject to Force Majeure (and except under the circumstances provided in Section 4.2.4 herein), Company will design and construct or cause the design and construction of the Road Improvements.",
          "regulative", "Company", "developer", "shall", "design and construct the Road Improvements",
          "Road Improvements", "R1_physical_mitigation", beneficiary="City residents and businesses",
          cond="City obtains TxDOT Approval and third-party rights-of-way/easements before the Approvals Deadline",
          exception="Force Majeure; circumstances in Section 4.2.4",
          q=Q("cross_ref", unit="feet", denominator="total"),
          t=T(start_event="TxDOT Approval and rights-of-way obtained", frequency="one_time"),
          verification="city_inspection", enforcer="City",
          remedy="City's sole remedy is termination after notice and cure (DA:6.2); no cross-default to 380 Agreement (DA:6.4)",
          xref="DA:2(Road Improvements); DA:4.1; DA:4.2.4; DA:6.2; DA:22",
          flag="No construction start or completion deadline is stated; scope (~1,150 ft) is in the definition.")
R(8, "DA:4.2.1",
  "The Road Improvements may be constructed, c ompleted and/or accepted in phases, in Company 's discretion.",
  "regulative", "Company", "developer", "may", "phase construction, completion and acceptance at Company discretion",
  "phasing of Road Improvements", "R7_contingent_adaptation", parent=build, cond="Company discretion",
  subtype="other")
R(9, "DA:4.2.1",
  "The Company agrees to initially fund when due the cost of the Road Improvements .",
  "regulative", "Company", "developer", "shall", "front-fund Road Improvements costs when due",
  "cost of Road Improvements", "R4_fiscal_cost_sharing", parent=build, payer="Company",
  q=Q("absent", unit="USD"), t=T(deadline_complete="when due", frequency="per_event"))
reimb = R(9, "DA:4.2.1",
          "The City agrees to reimburse the Company for all Development Costs associated with t he Road Improvements (the \"Reimbursement\").",
          "regulative", "City", "city", "shall", "reimburse Company for all Road Improvements Development Costs",
          "Reimbursement", "R4_fiscal_cost_sharing", beneficiary="Company", payer="City",
          cond="Company submits Disbursement Request (DA:4.2.2)",
          q=Q("ambiguous", "all Development Costs", "USD", "total"),
          t=T(start_event="receipt of Disbursement Request", deadline_complete="within 30 calendar days following the City's receipt of the Disbursement Request", frequency="per_event"),
          verification="self_report", enforcer="Company",
          remedy="no cure period for monetary obligations (DA:6.1); specific performance and other remedies (DA:6.1); immunity waived for specific performance (DA:13); survives termination for incurred costs (DA:4.2.4)",
          xref="DA:2(Development Costs); DA:4.2.2; DA:4.2.4; DA:6.1; DA:13; RES:2",
          flag="Amount set by formula (all Development Costs) with no cap in the DA; the Resolution (RES:2) caps the TED allocation at $5,000,000 and DA Recital D repeats that figure. Whether the $5M cap limits the Reimbursement is not stated.")
R(9, "DA:4.2.1",
  "For the avoidance of doubt, the Road Improvements are separate from any improvements under the Contract of Sale or the 380 Agreement and the Reimbursement shall not be subject to the Maximum Reimbursement Amount (as such term is defined in the 380 Agreement).",
  "constitutive", "City", "city", "none", "exclude Reimbursement from the 380 Agreement's Maximum Reimbursement Amount",
  "Reimbursement", "R9_definitions_scope", parent=reimb, beneficiary="Company",
  q=Q("cross_ref", unit="USD", denominator="total"), xref="380 Agreement (Maximum Reimbursement Amount); Contract of Sale",
  flag="Cross-document reference to the separately coded 380 Agreement cap; confirms this reimbursement is additional to 380 incentives.")

# ---------------- 4.2.2 ----------------
R(9, "DA:4.2.2",
  "As a condition to receipt of the R eimbursement set forth in Section 4.2.1, Company agrees to provide a written disbursement request to the City accompanied by reasonable supporting documentation evidencing Development Costs paid o r incurred for the Road Improvements, which such supporting documentation may include but not be limited to, invoices or affidavits of payment/affidavits as to debts and construction- related liens ( \"Disbursement Request \").",
  "regulative", "Company", "developer", "shall", "submit Disbursement Request with supporting cost documentation",
  "Disbursement Request", "R5_information_verification", parent=reimb, beneficiary="City",
  cond="as a condition to receipt of the Reimbursement", constraint="reasonable supporting documentation (invoices, affidavits of payment, lien affidavits)",
  t=T(frequency="per_event"), verification="self_report", xref="DA:4.2.1",
  flag="No timing or frequency for requests stated; may be submitted per phase.")
acc = R(9, "DA:4.2.2",
        "Upon completion of the Road Improvements, the City will accept such improvements (which acceptance will not be unreasonably withheld, conditioned, or delayed)",
        "regulative", "City", "city", "shall", "accept completed Road Improvements without unreasonable delay",
        "Road Improvements", "R8_governance", beneficiary="Company", cond="completion of the Road Improvements",
        t=T(start_event="completion of the Road Improvements", frequency="per_event"), verification="city_inspection",
        xref="DA:4.2.1")
R(9, "DA:4.2.2",
  "and from and after such acceptance, the City will own the Road Improvements and be responsible for all maintenance and operation related thereto.",
  "regulative", "City", "city", "shall", "own, maintain and operate Road Improvements after acceptance",
  "Road Improvements maintenance and operation", "R4_fiscal_cost_sharing", parent=acc, beneficiary="Company",
  payer="City", cond="City acceptance of the Road Improvements", t=T(start_event="acceptance", duration="from and after such acceptance"))
R(9, "DA:4.2.2",
  "Otherwise stated, the City will accept the Road Improvements if the improvements are constructed to City standards set forth in applicable City ordinances, as confirmed by Company's engineer.",
  "regulative", "City", "city", "shall", "accept improvements built to City standards as confirmed by Company's engineer",
  "acceptance standard", "R5_information_verification", parent=acc, beneficiary="Company",
  cond="improvements constructed to City standards", constraint="confirmation by Company's engineer",
  verification="self_report", legal="applicable City ordinances",
  flag="Compliance is certified by the developer's own engineer, not by City inspection.")
R(9, "DA:4.2.2",
  "The City will disburse the Reimbursement to the Company within 30 calendar days following the City's receipt of the Disbursement Request.",
  "regulative", "City", "city", "shall", "pay Reimbursement within 30 days of Disbursement Request",
  "Reimbursement", "R4_fiscal_cost_sharing", parent=reimb, beneficiary="Company", payer="City",
  cond="City receipt of the Disbursement Request",
  q=Q("stated", "30", "days", "per_event"),
  t=T(start_event="City's receipt of the Disbursement Request", deadline_complete="within 30 calendar days", frequency="per_event"),
  enforcer="Company", remedy="no cure period for monetary obligations (DA:6.1)", xref="DA:4.2.1; DA:6.1")

# ---------------- 4.2.3 ----------------
R(9, "DA:4.2.3",
  "The City agrees that Company's construction of the Road Improvements will not be subject to competitive or public bidding requirements under applicable law.",
  "constitutive", "City", "city", "none", "exempt Road Improvements construction from public bidding",
  "competitive/public bidding requirements", "R8_governance", beneficiary="Company", legal="applicable law (public bidding requirements)",
  xref="DA:14.2", flag="City agreement to a legal characterization; whether bidding law permits this is not stated.")

# ---------------- 4.2.4 ----------------
R(9, "DA:4.2.4",
  "The Parties acknowledge and understand that TxDOT is not a party to this Agreement.",
  "constitutive", "City and Company", "both", "none", "acknowledge TxDOT is not a party", "TxDOT", "R9_definitions_scope")
coop = R(9, "DA:4.2.4",
         "As such, i f the City has not obtained both (i) TxDOT Approval and (ii) any third -party rights -of-way, consents, or easements needed for the Road Improvements within thirty (30) days prior to the Approvals Deadline, then the Parties will cooperate to try to ascertain a mutually acceptable course of action to enable Company to construct the Road Improvements.",
         "regulative", "City and Company", "both", "reasonable_efforts", "cooperate to find alternative course if approvals lag",
         "course of action to enable construction", "R7_contingent_adaptation", parent=c41b, beneficiary="Company",
         cond="City has not obtained TxDOT Approval and rights-of-way 30 days before the Approvals Deadline",
         q=Q("stated", "30", "days", "per_event"),
         t=T(start_event="30 days prior to the Approvals Deadline", frequency="one_time"), subtype="other",
         xref="DA:4.1")
rel = R(9, "DA:4.2.4",
        "Should (1) a mutually acceptable course of action not exist and (2) if the City still has not obtained both (i) TxDOT Approval and (ii) any third- party rights -of-way, consents, or easements needed for the Road Improvements by the Approvals Deadline ; then, notwithstanding any statement to the contrary herein, Company shall have no obligation to design, construct or complete the Road Improvements, or any portion thereof;",
        "regulative", "Company", "developer", "shall_not", "release Company from building if approvals missing at deadline",
        "Road Improvements", "R7_contingent_adaptation", parent=build, beneficiary="Company",
        cond="no mutually acceptable course of action and City lacks TxDOT Approval/rights-of-way by the Approvals Deadline",
        t=T(deadline_complete="by the Approvals Deadline"), subtype="suspension", xref="DA:4.1; DA:4.2.1",
        flag="Phrased as absence of obligation; coded shall_not following festus-003 convention.")
term = R(9, "DA:4.2.4",
         "and Company shall have the option, in its sole discretion, to either (a) terminate this Agreement at any time by providing written notice to the City;",
         "regulative", "Company", "developer", "may", "terminate Agreement by notice if approvals missing",
         "Agreement", "R6_security_remedy", parent=c41b, beneficiary="Company",
         cond="City fails to obtain TxDOT Approval/rights-of-way by the Approvals Deadline and no mutually acceptable course exists",
         constraint="written notice to the City", t=T(deadline_start="at any time"), enforcer="Company", xref="DA:4.1")
R(10, "DA:4.2.4",
  "or (b ) continue this Agreement, in which case the City shall still be obligated to provide the Reimbursement to Company and meet all City obligations in this Agreement.",
  "regulative", "City", "city", "shall", "keep reimbursing and performing if Company elects to continue",
  "Reimbursement and City obligations", "R7_contingent_adaptation", parent=c41b, alt=term, beneficiary="Company", payer="City",
  cond="Company elects option (b) to continue after approvals not obtained", subtype="alternative_path", xref="DA:4.2.1",
  flag="Company's election path (b) is alternative to termination (a); obligor of the resulting duty is the City.")
R(10, "DA:4.2.4",
  "If Company elects (a) in the aforementioned sentence, and Company has incurred any Development Costs for the Road Improvements prior to such termination (by way of example and not limitation, if Company has already incurred costs for the design or preliminary construction, grading or other work), then Company shall still be eligible for and shall receive the Reimbursement for such Development Costs.",
  "regulative", "City", "city", "shall", "reimburse Development Costs incurred before Company termination",
  "Reimbursement", "R4_fiscal_cost_sharing", parent=term, beneficiary="Company", payer="City",
  cond="Company terminates under 4.2.4(a) after incurring Development Costs",
  q=Q("ambiguous", "Development Costs incurred prior to termination", "USD", "total"), xref="DA:4.2.1",
  flag="Text phrases this as Company's entitlement ('shall receive'); obligor coded as City as payer. Amount by formula.")
R(10, "DA:4.2.4",
  "For the avoidance of doubt, if Company has incurred any Development Costs for the Road Improvements (or any portion thereof), the City's obligation to provide the Reimbursement to Company for such Development Costs shall survive any termination of this Agreement.",
  "regulative", "City", "city", "shall", "Reimbursement obligation for incurred costs survives any termination",
  "Reimbursement obligation", "R8_governance", parent=reimb, beneficiary="Company", payer="City",
  cond="Company has incurred Development Costs", t=T(duration="survives any termination"), xref="DA:4.2.1; DA:6")
R(10, "DA:4.2.4",
  "Additionally, if Company elects (a) in this subsection and Company has already received final design plans from its engineer or other design professional for the design of the Road Improvements (\" Design Plans \"), Company agrees to provide the City with a copy of such Design Plans.",
  "regulative", "Company", "developer", "shall", "give City a copy of final Design Plans on termination",
  "Design Plans", "R5_information_verification", parent=term, beneficiary="City",
  cond="Company terminates under 4.2.4(a) and has received final design plans",
  q=Q("stated", "1", "copy", "per_event"), t=T(frequency="one_time"))
R(10, "DA:4.2.4",
  "The City understands and agrees that in such an event neither Company nor any of Company 's representatives makes and/or has made any representation or warranty to the City as to the accuracy or completeness of the Design Plans and that neither Company nor Company's representatives has made or will make any attempt to verify the data contained therein.",
  "constitutive", "City", "city", "none", "disclaim Company warranties on Design Plans accuracy",
  "Design Plans", "R6_security_remedy", parent=term, beneficiary="Company")
dp = R(10, "DA:4.2.4",
       "City agrees that Company shall not have any liability to the Cit y as a result of the City's use of the Design Plans .",
       "regulative", "City", "city", "shall_not", "hold Company free of liability for City's use of Design Plans",
       "liability for Design Plans", "R6_security_remedy", parent=term, beneficiary="Company")
R(10, "DA:4.2.4",
  "CITY HEREBY RELEASES AND HOLDS HARMLESS COMPANY FROM AND AGAINST ALL CLAIMS OR CAUSES OF ACTION FOR INJURIES (INCLUDING DEATH), PROPERTY DAMAGES (INCLUDING LOSS OF USE) AND OTHER LOSSES, DEMANDS, SUITS, JUDGMENTS, EXPENSES AND COSTS, INCLUDING BUT NOT LIMITED TO, REASONABLE ATTORNEYS' FEES AND EXPENSES, ARISING OUT OF, RELATED TO OR RESULTING FROM, IN WHOLE OR IN PART, DIRECTLY OR INDIRECTLY, FROM ANY USE OF THE DESIGN PLANS .",
  "regulative", "City", "city", "shall", "release and hold Company harmless for any use of Design Plans",
  "claims arising from Design Plans use", "R6_security_remedy", parent=dp, beneficiary="Company")
R(10, "DA:4.2.4",
  "Said limitation of liability will not extend to design professionals or consultants retained by Company for the design and construction of the Road Improvements.",
  "regulative", "City", "city", "none", "carve design professionals out of the Design Plans release",
  "limitation of liability", "R6_security_remedy", parent=dp, beneficiary="City",
  exception="design professionals or consultants retained by Company")

# ---------------- 4.2.5 ----------------
R(10, "DA:4.2.5",
  "For the avoidance of doubt, the City agrees that completion of the Road Improvements (or any portion thereof) shall not be a condition to any plat approval or recordation of any plat for the Company's Property (or any portion thereof), approval of construction plans, building permits, certificates of occupancy, acceptance of on -site public improvements, or any other appr oval required for the Company to construct and complete improvements and/or infrastructure on Company's Property .",
  "regulative", "City", "city", "shall_not", "not condition plats, permits or COs on Road Improvements completion",
  "City approvals for Company's Property", "R8_governance", beneficiary="Company",
  flag="Decouples the public road from all data-center site approvals.")
R(10, "DA:4.2.5",
  "Further, the Road Improvements are separate from and independent of any improvements or Company obligations under the 380 Agreement or the Contract of Sale and failure to complete the Road Improvements does not affect any Company obligations or rights under the 380 Agreement or the Contract of Sale. Completion of the Road Improvements shall not be a condition to fulfillment of any Company obligations under the 380 Agreement or the Contract of Sale.",
  "constitutive", "City and Company", "both", "none", "make Road Improvements independent of 380 Agreement and Contract of Sale",
  "relationship to 380 Agreement and Contract of Sale", "R9_definitions_scope", beneficiary="Company",
  xref="380 Agreement; Contract of Sale; DA:6.4",
  flag="Cross-document reference to the separately coded 380 Agreement.")

# ---------------- 5 Waiver of fees ----------------
fee = R(11, "DA:5",
        "The City hereby waives, or shall cause to be waived, any and all impact fees and any and all other City fees, filing fees, development fees, application fees, review fees, inspection fees and permit fees, related to the design, installation, construction and completion of the Road Improvements (or portion thereof ).",
        "regulative", "City", "city", "shall", "waive all impact and City fees for the Road Improvements",
        "City fees (impact, filing, development, application, review, inspection, permit)", "R4_fiscal_cost_sharing",
        beneficiary="Company", payer="City", q=Q("absent", unit="USD"),
        exception="reinspection fees", flag="Fee waiver amount not stated.")
R(11, "DA:5",
  "Notwithstanding the foregoing, the City does not waive and Company agrees to pay: (a) reinspection fees (i.e., fee(s) for reinspection after failing an initial inspection).",
  "regulative", "Company", "developer", "shall", "pay reinspection fees after failed inspections",
  "reinspection fees", "R4_fiscal_cost_sharing", parent=fee, beneficiary="City", payer="Company",
  cond="failing an initial inspection", q=Q("absent", unit="USD"), t=T(frequency="per_event"),
  flag="List begins '(a)' but has no (b); reinspection fees are also listed as reimbursable Development Costs (DA:2).")

# ---------------- 6 Default ----------------
dflt = R(11, "DA:6.1",
         "Unless and to the extent stated elsewhere in this Agreement, a P arty will be in default under this Agreement if such P arty breaches any material term or condition of this Agreement and such breach remains uncured after ninety (90) calendar days following receipt of written notice from the other P arty referencing this Agreement and identifying the default and curative action required to cure the same (or, if the Party in breach has diligently and continuously attempted to cure following receipt of such written notice but reasonably requires more than ninety (90) calendar days to cure, then such additional amount of time as is reasonably necessary to effect cure),",
         "regulative", "breaching Party", "both", "shall", "cure material breach within 90 days of notice, extendable",
         "cure of material breach", "R6_security_remedy", beneficiary="non-breaching Party",
         cond="material breach and receipt of written notice", constraint="diligent and continuous cure may extend period",
         q=Q("stated", "90", "days", "per_event"),
         t=T(start_event="receipt of written notice of default", deadline_complete="ninety (90) calendar days (or longer if diligently curing)", frequency="per_event"),
         enforcer="non-breaching Party", xref="DA:6.2; DA:6.3")
R(11, "DA:6.1",
  "the non-breaching Party, will have the right to terminate this Agreement (with respect to the applicable Phase(s) in which an uncured breach occurred) immediately by providing written notice to the other P arty.",
  "regulative", "non-breaching Party", "both", "may", "terminate for uncured breach as to affected Phase(s)",
  "Agreement (applicable Phase)", "R6_security_remedy", parent=dflt, cond="breach uncured after cure period",
  constraint="written notice; limited to applicable Phase(s)", enforcer="non-breaching Party",
  flag="'Phase(s)' is not a defined term in this DA (phasing only mentioned in 4.2.1).")
R(11, "DA:6.1",
  "Notwithstanding the foregoing, the aforementioned cure period shall not be applicable to any monetary obligations of a P arty hereunder or to the City's obligations in Section 4.1.",
  "regulative", "City and Company", "both", "none", "no cure period for monetary obligations or City's 4.1 duties",
  "cure period", "R6_security_remedy", parent=dflt, xref="DA:4.1")
R(11, "DA:6.1",
  "For the avoidance of doubt, except for monetary obligations and Section 4.1 (for which there is no cure period), a Party shall not be considered in default unless and until such P arty receives a notice of default and fails to cure such failure within the cure period stated herein.",
  "regulative", "City and Company", "both", "none", "require notice and failed cure before default",
  "default status", "R6_security_remedy", parent=dflt, exception="monetary obligations and Section 4.1", xref="DA:4.1")
R(11, "DA:6.1",
  "In the event of City's default that is not cured within any applicable cure period, Compan y may terminate this Agreement, pursue an action for specific performance, and/or seek any other remedy allowable at law or in equity, except as limited by Section 6.3 herein.",
  "regulative", "Company", "developer", "may", "terminate, seek specific performance or other remedies on City default",
  "remedies against City", "R6_security_remedy", parent=dflt, beneficiary="Company",
  cond="City default not cured within applicable cure period", enforcer="Company", exception="limits in Section 6.3",
  xref="DA:6.3; DA:13")
R(11, "DA:6.2",
  "The City's sole remedy in the ev ent of Company's uncured breach of any condition or obligation under this Agreement will be the City's right to terminate this Agreement, after expiration of the applicable notice and cure period , upon written notice to Company of such termination and a detailed explanation citing the City's right to such termination.",
  "regulative", "City", "city", "may", "limit City's remedy for Company breach to termination",
  "remedies against Company", "R6_security_remedy", parent=dflt, beneficiary="Company",
  cond="Company's uncured breach after notice and cure period", constraint="written notice with detailed explanation",
  enforcer="City", xref="DA:6.1",
  flag="Asymmetric remedies: City has no damages or specific performance against Company (cf. DA:6.1 Company remedies).")
R(12, "DA:6.3",
  "Except in the case of gross negligence, bad faith or willful misconduct, for which claims for consequential damages are expressly reserved, each P arty hereby waives all claims against the other Party for any consequential or indirect damages that may arise out of or relate to this Agreement.",
  "regulative", "each Party", "both", "shall_not", "waive consequential and indirect damages claims",
  "consequential damages claims", "R6_security_remedy", exception="gross negligence, bad faith or willful misconduct")
R(12, "DA:6.4",
  "All terms, conditions and obligations of this Agreement shall apply independent of all terms, conditions, and obligations under the 380 Agreement , the Contract of Sale or any other agreement between the Company and the City.",
  "constitutive", "City and Company", "both", "none", "make DA obligations independent of 380 Agreement and Contract of Sale",
  "DA obligations", "R9_definitions_scope", xref="380 Agreement; Contract of Sale",
  flag="Cross-document reference to the separately coded 380 Agreement.")
R(12, "DA:6.4",
  "By way of example, a default or termination under this Agreement does not constitute a default under the 380 Agreement, or vice versa. By way of second example, a default or termination under this Agreement does not constitute a default under the Contract of Sale or vice versa.",
  "constitutive", "City and Company", "both", "none", "bar cross-defaults with 380 Agreement and Contract of Sale",
  "cross-default", "R6_security_remedy", xref="380 Agreement; Contract of Sale",
  flag="Cross-document: limits enforcement linkage to the separately coded 380 Agreement.")

# ---------------- 7 Independent contractor ----------------
R(12, "DA:7",
  "It is expressly understood and agreed that Company shall operate as an independent contractor in each and every respect under this Agreement and not as an agent, representative or employee of the City.",
  "constitutive", "Company", "developer", "none", "characterize Company as independent contractor, not City agent",
  "Company status", "R9_definitions_scope")
R(12, "DA:7",
  "Company shall be solely responsible for the acts and omissions of its officers, agents, servants, employees, contractors , subcontractors, licensees and invitees.",
  "regulative", "Company", "developer", "shall", "bear sole responsibility for acts of its personnel and contractors",
  "acts and omissions of Company personnel", "R6_security_remedy", beneficiary="City")
R(12, "DA:7",
  "Company acknowledges that the doctrine of respondent superior will not apply as between the City and Company, its officers, agents, servants, employees, contractors, subcontractors, licensees, and invitees. The P arties agree that nothing in this Agreement will be construed as the creation of a partnership or joint enterprise between the City and Company.",
  "constitutive", "City and Company", "both", "none", "disclaim respondeat superior, partnership and joint enterprise",
  "legal relationship", "R9_definitions_scope")

# ---------------- 8 Indemnification ----------------
ind = R(12, "DA:8",
        "COMPANY AGREES TO DEFEND, INDEMNIFY AND HOLD THE CITY, ITS OFFICERS, AGENTS SERVANTS AND EMPLOYEES, HARMLESS AGAINST ANY AND ALL CLAIMS, LAWSUITS, ACTIONS, COSTS AND EXPENSES OF ANY KIND, INCLUDING, BUT NOT LIMITED TO, THOSE FOR PROPERTY DAMAGE OR LOSS AND/OR PERSONAL INJURY, INCLUDING DEATH, THAT MAY ARISE OUT OF OR BE OCCASIONED BY (i) COMPANY'S BREACH OF ANY OF THE TERMS OR PROVISIONS OF THIS AGREEMENT OR (ii) ANY NEGLIGENT ACT OR OMISSION OR INTENTIONAL MISCONDUCT OF COMPANY, ITS OFFICERS, AGENTS, ASSOCIATES, EMPLOYEES, CONTRACTORS OR SUBCONTRACTORS, RELATED TO THE CONSTRUCTION OF THE ROAD IMPROVEMENTS AND ANY OPERATIONS AND ACTIVITIES THEREON, OR OTHERWISE TO THE PERFORMANCE OF THIS AGREEMENT.",
        "regulative", "Company", "developer", "shall", "defend, indemnify and hold City harmless for breach or negligence",
        "claims against City", "R6_security_remedy", beneficiary="City, its officers, agents, servants and employees",
        cond="claims arising from Company breach or negligent/intentional misconduct related to Road Improvements",
        exception="City's sole negligence or willful misconduct; proportionate fault")
R(13, "DA:8",
  "NOTWITHSTANDING THE FOREGOING, THE COMPANY SHALL NOT, HOWEVER, BE REQUIRED TO INDEMNIFY THE CITY AGAINST CLAIMS CAUSED BY THE CITY'S SOLE N EGLIGENCE OR WILLFUL MISCONDUCT , AND IF THE CITY INCURS CLAIMS THAT ARE CAUSED BY THE CONCURRENT FAULT OR NEGLIGENCE OF COMPANY AND THE CITY, THE COMPANY 'S INDEMNITY OBLIGATION WILL BE LIMITED TO A FRACTION OF THE TOTAL CLAIMS EQUIVALENT TO THE COMPANY 'S O WN PERCENTAGE OF RESPONSIBILITY IN ACCORDANCE WITH THE LAWS OF THE STATE OF TEXAS.",
  "regulative", "Company", "developer", "shall_not", "exclude City sole fault; limit to Company's percentage of fault",
  "indemnity scope", "R6_security_remedy", parent=ind, beneficiary="Company",
  q=Q("ambiguous", "Company's own percentage of responsibility", "percent", "per_event"),
  legal="laws of the State of Texas (proportionate responsibility)")
cind = R(13, "DA:8",
         "TO THE EXTENT ALLOWABLE BY TEXAS LAW; CITY HEREBY RELEASES AND AGREES TO HOLD HARMLESS COMPANY, ITS OFFICERS, AGENTS, AFFILIATES AND EMPLOYEES, FROM AND AGAINST ANY AND ALL CLAIMS, LAWSUITS, ACTIONS, COSTS AND EXPENSES OF ANY KIND, INCLUDING, BUT NOT LIMITED TO THOSE FOR PROPERTY DAMAGE OR LOSS AND/OR PERSONAL INJURY, INCLUDING DEATH, THAT MAY RELATE TO, ARISE OUT OF OR BE OCCASIONED BY (i) THE CITY'S BREACH OF ANY OF THE TERMS OR PROVISIONS OF THIS AGREEMENT OR (ii) ANY NEGLIGENT ACT OR OMISSION OR INTENTIONAL MISCONDUCT OF THE CITY, ITS OFFICERS, SERVANTS, AGENTS, ASSOCIATES, EMPLOYEES, CONTRACTORS OR SUBCONTRACTORS, RELATED TO THE ROAD IMPROVEMENTS, AND ANY OPERATIONS AND ACTIVITIES THEREON, OR OTHERWISE TO THE PERFORMANCE OF THIS AGREEMENT.",
         "regulative", "City", "city", "shall", "release and hold Company harmless for City breach or negligence",
         "claims against Company", "R6_security_remedy", beneficiary="Company, its officers, agents, Affiliates and employees",
         cond="claims arising from City breach or negligent/intentional misconduct related to Road Improvements",
         constraint="to the extent allowable by Texas law", legal="Texas law",
         flag="Reciprocal City hold-harmless; enforceability limited 'to the extent allowable by Texas law' (see immunity carve-out DA:13).")
R(13, "DA:8",
  "NOTWITHSTANDING THE FOREGOING, THE CITY SHALL NOT, HOWEVER, BE REQUIRED TO INDEMNIFY THE COMPANY AGAINST CLAIMS CAUSED BY THE COMPANY'S SOLE NEGLIGENCE OR WILLFUL MISCONDUCT, AND IF TH E CITY INCURS CLAIMS THAT ARE CAUSED BY THE CONCURRENT FAULT OR NEGLIGENCE OF COMPANY AND THE CITY, THE CITY'S OBLIGATION WILL BE LIMITED TO A FRACTION OF THE TOTAL CLAIMS EQUIVALENT TO THE CITY'S OWN PERCENTAGE OF RESPONSIBILITY IN ACCORDANCE WITH THE LAWS OF THE STATE OF TEXAS.",
  "regulative", "City", "city", "shall_not", "exclude Company sole fault; limit to City's percentage of fault",
  "City indemnity scope", "R6_security_remedy", parent=cind, beneficiary="City",
  q=Q("ambiguous", "City's own percentage of responsibility", "percent", "per_event"),
  legal="laws of the State of Texas (proportionate responsibility)",
  flag="Text says 'IF THE CITY INCURS CLAIMS' in the City-indemnity clause (likely drafting error for Company).")

# ---------------- 10 Assignment ----------------
a101 = R(14, "DA:10.1",
         "Company may at any time assign, transfer or otherwise convey any of its rights or obligations under this Agreement , in whole or in part, to an Affiliate, without the consent of the City, but upon written notice to the City",
         "regulative", "Company", "developer", "may", "assign to Affiliates without City consent, on notice",
         "rights and obligations under Agreement", "R8_governance", constraint="written notice to the City",
         t=T(deadline_start="at any time"))
R(14, "DA:10.1",
  "and upon such assignment the assigning entity shall be relieved of its covenants, commitments and obligations hereunder to the extent of the rights and obligations so assigned",
  "constitutive", "Company", "developer", "none", "release assignor from assigned obligations",
  "assignor obligations", "R8_governance", parent=a101, cond="assignment to an Affiliate")
R(14, "DA:10.2",
  "Company may assign its rights and obligations under this Agreement, in whole or in part, to a financial institution or other lender for purposes of granting a mortgage in the Company's Property and/or improvements thereon without the consent of the City, but upon written notice to the City.",
  "regulative", "Company", "developer", "may", "collaterally assign to lenders without City consent, on notice",
  "rights and obligations under Agreement", "R8_governance", constraint="written notice to the City",
  cond="for purposes of granting a mortgage")
a103 = R(14, "DA:10.3",
         "Except as otherwise provided by Sections 10.1 and 10.2 herein, Company may not assign, transfer or otherwise convey any of its rights or obligations under this Agreement to any other person or entity without the consent of the City Council, which consent shall not be unreasonably withheld, conditioned or delayed, but conditioned on: (i) the prior approval of the assignee or successor and finding by the City Council that the proposed assignee or successor is financially capable of meeting the terms and conditions of this Agreement and (ii) prior execution by the proposed assignee or successor of a written agreement with the City under which the proposed assignee or successor agrees to assume and be bound by all covenants and obligations of Company under this Agreement .",
         "regulative", "Company", "developer", "shall_not", "not assign to others without City Council consent",
         "rights and obligations under Agreement", "R8_governance", beneficiary="City",
         exception="assignments under Sections 10.1 and 10.2",
         constraint="consent not unreasonably withheld; financial capability finding; written assumption agreement",
         enforcer="City", xref="DA:10.1; DA:10.2")
R(14, "DA:10.3",
  "Any attempted assignment other than an assignment pursuant to Sections 10.1 or 10.2 without the City Council's prior consent shall constitute grounds for termination of this Agreement following ten (10) calendar days after receipt of written notice from the City to Company (provided that the City shall only be entitled to send such termination notice after Company's failure to cure within the cure period set forth in Section 6.1 herein).",
  "regulative", "City", "city", "may", "terminate for unauthorized assignment after cure and 10-day notice",
  "Agreement", "R6_security_remedy", parent=a103, cond="unauthorized assignment and failure to cure under 6.1",
  q=Q("stated", "10", "days", "per_event"),
  t=T(start_event="Company receipt of City termination notice", deadline_complete="ten (10) calendar days", frequency="per_event"),
  enforcer="City", xref="DA:6.1")
R(15, "DA:10.3",
  "Any p ermitted assignee or successor in interest of Company of rights and/or obligations under this Agreement shall be deemed \"Company\" for all purposes under this Agreement.",
  "constitutive", "permitted assignee or successor", "developer", "none", "treat permitted assignees as Company",
  "assignee status", "R8_governance")

# ---------------- 11 Estoppel ----------------
R(15, "DA:11",
  "Upon written request by Company to the City, the City will provide Company with a certificate stating, as of the date of the certificate, (i) whether this Agreement is in full force and effect and, if Company is in breach of this Agreement, the nature of the breach and the curative action required to cure the same; (ii) a statement as to whether this Agreement has been amended and, if so, the identity of each amendment; and (iii) any other factual matters reasonably requested that relate to this Agreement.",
  "regulative", "City", "city", "shall", "provide estoppel certificate on Company request",
  "estoppel certificate", "R5_information_verification", beneficiary="Company",
  cond="written request by Company", t=T(frequency="per_event"), verification="self_report")
R(15, "DA:11",
  "The City Manager or his/her authorized designee may execute, after review as to form by the City Attorney's Office, on behalf of the City, any estoppel c ertificate requested by the Company that is consistent with this Section 11.",
  "regulative", "City Manager or authorized designee", "city", "may", "authorize City Manager to sign estoppel certificates",
  "estoppel certificate", "R5_information_verification", constraint="review as to form by the City Attorney's Office")
R(15, "DA:11",
  "The City acknowledges that an estoppel certificate may be relied upon by Company's lender or by transferees or successors in interest to the Company.",
  "constitutive", "City", "city", "none", "allow lenders and successors to rely on estoppel certificates",
  "estoppel certificate", "R9_definitions_scope", beneficiary="Company's lender, transferees, successors")

# ---------------- 12 Compliance / conflict ----------------
R(15, "DA:12",
  "his Agreement will be subject to all applicable federal , s tate and local laws, ordinances, rules and regulations; provided that, in the event of any conflict between this Agreement and any other ordinance, rule, regulation, standard, policy, order, guideline or other City-adopted or City-e nforced requirement, whether existing on the Effective Date or hereinafter adopted, this Agreement shall control.",
  "constitutive", "City and Company", "both", "none", "Agreement prevails over conflicting present or future City rules",
  "conflicting City requirements", "R8_governance", beneficiary="Company", legal="applicable federal, state and local laws",
  flag="Vesting-type clause: DA overrides City ordinances even if later adopted. Source text starts 'T\\nhis' (OCR split); quote begins at 'his'.")

# ---------------- 13 Immunity ----------------
imm = R(15, "DA:13",
        "Consequently, the City unconditionally and irrevocably waives all claims of sovereign and governmental imm unity which it may have (including, but not limited to, immunity from suit and immunity to liability), if any, to the extent, but only to the extent, that a waiver is necessary to enforce specific performance of this Agreement (including all of the remedies provided under this Agreement) and to give full effect to the intent of the Parties under this Agreement.",
        "regulative", "City", "city", "shall", "waive sovereign immunity to extent needed to enforce Agreement",
        "sovereign and governmental immunity", "R6_security_remedy", beneficiary="Company", enforcer="Company",
        xref="DA:6.1")
R(15, "DA:13",
  "Notwithstanding the foregoing, the waiver contained herein shall not waive any immunities that the City may have with respect to claims of injury to persons or property, which claims shall be subject to all of their respective immunities and to the provisions of the Texas Tort Claims Act.",
  "regulative", "City", "city", "none", "preserve City tort immunities",
  "immunity for injury claims", "R6_security_remedy", parent=imm, beneficiary="City", legal="Texas Tort Claims Act",
  exception="claims of injury to persons or property")
R(15, "DA:13",
  "Further, the waiver of immunity herein is not enforceable by any party not a Party to this Agreement.",
  "constitutive", "City", "city", "none", "limit immunity waiver to the Parties",
  "immunity waiver", "R6_security_remedy", parent=imm, beneficiary="City")

# ---------------- 14.2 Ethics ----------------
R(16, "DA:14.2",
  "In connection with the negotiation and performance of this Agreement, the City represents and warrants that it has complied and covenants that it shall comply with all App licable City Rules and applicable laws, including without limitation anti- corruption legislation, and that it has used and shall use only legitimate and ethical business practices.",
  "regulative", "City", "city", "shall", "comply with City rules, laws and ethical practices",
  "legal and ethical compliance", "R8_governance", beneficiary="Company", legal="Applicable City Rules; anti-corruption legislation")
R(16, "DA:14.2",
  "The performance of any obligations under this Agreement does not require the Company to submit any bid or otherwise participate in any procurement process of the City or to undertake any other obligations required by procurement laws and regulations of the City or other applicable law.",
  "constitutive", "Company", "developer", "none", "exempt Company from City procurement processes",
  "procurement requirements", "R8_governance", beneficiary="Company", legal="procurement laws and regulations of the City",
  xref="DA:4.2.3")
R(16, "DA:14.2",
  "City, on behalf of itself and its agents and representatives, represents, warrants, and covenants that it has complied with and that it has not engaged in and will refrain from offering, promising, paying, giving, authorizing the paying or giving of, soliciting, or accepting or agreeing to accept Anything of Value, directly or indirectly to or from (a) any Government Official to (i) influence any act or decision of a Government Official in their official capacity, (ii) induce a Government Official to use their influence with a Government Authority, or (iii) otherwise secure any improper advantage; or (b) any person or entity in any manner that would constitute bribery or an illegal kickback, or would otherwise violate any applicable anti -corruption law, rule, or regulation.",
  "regulative", "City, its agents and representatives", "city", "shall_not", "refrain from bribery and improper payments",
  "Anything of Value", "R8_governance", beneficiary="Company", legal="applicable anti-corruption law, rule, or regulation",
  flag="Anti-bribery covenant runs from City to Company (unusual direction); embedded definitions of Anything of Value, Government Authority, Government Official not separately coded.")
cv = R(16, "DA:14.2",
       "If the City becomes aware of any violation or suspected violation of this Sectio n 14.2, it must provide prompt written notice to the Company and setting forth the relevant facts and circumstances.",
       "regulative", "City", "city", "shall", "notify Company promptly of suspected 14.2 violations",
       "notice of violation", "R5_information_verification", beneficiary="Company",
       cond="City becomes aware of a violation or suspected violation", t=T(deadline_complete="prompt", frequency="per_event"),
       verification="self_report")
R(16, "DA:14.2",
  "City will, consistent with applicable laws, cooperate with the Company in good faith to review any suspected violations of this Section 14.2, including by providing reasonable access to relevant documentation.",
  "regulative", "City", "city", "reasonable_efforts", "cooperate in good faith reviewing suspected violations",
  "review of suspected violations", "R5_information_verification", parent=cv, beneficiary="Company",
  constraint="consistent with applicable laws; reasonable access to documentation", verification="self_report")

# ---------------- 16 Attorneys' fees ----------------
R(17, "DA:16",
  "In the event any action is brought by either P arty hereto against the other Party, relating to or arising out of this Agreement, the transaction described herein or the enforcement hereof, the prevailing Party shall be entitled to recover from the other Party the reasonable attorneys' fees, costs and expenses incurred in connection with the prosecution or defense of such action, including, without limitation, the costs and fees incurred in connection with the enforcement or collection of any judgment obtained in any such proceeding.",
  "regulative", "non-prevailing Party", "both", "shall", "pay prevailing party's attorneys' fees and costs",
  "attorneys' fees, costs and expenses", "R6_security_remedy", beneficiary="prevailing Party", payer="non-prevailing Party",
  cond="action brought between the Parties", q=Q("absent", unit="USD"), enforcer="prevailing Party")
R(17, "DA:16",
  "The provisions of this Section 16 shall survive the termination of this Agreement and the entry of any judgment, but shall not merge, or be deemed to have merged, into any judgment.",
  "constitutive", "City and Company", "both", "none", "Section 16 survives termination and judgment",
  "Section 16", "R8_governance", t=T(duration="survives termination"))

# ---------------- 17 Change of law ----------------
R(17, "DA:17",
  "If any law is enacted after the Effective Date that prohibits either Party from materially performing its duties and obligations under this Agreement or that affects the ability of Company to receive the Reimbursement hereunder (or any portion thereof), the Parties agree to meet and confer in good faith for a period of no less than thirty (30) and no more than ninety (90) days to seek to effectuate an amendment to this Agreement that preserves, to the extent reasonably possible, the original intentions of the Parties under t his Agreement, with the understanding that this Agreement cannot be amended without the approval of the City Council.",
  "regulative", "City and Company", "both", "reasonable_efforts", "meet and confer 30-90 days to amend after adverse law change",
  "amendment preserving original intent", "R7_contingent_adaptation", beneficiary="Company",
  cond="law enacted after Effective Date prohibits performance or affects Reimbursement",
  constraint="amendment requires City Council approval",
  q=Q("stated", "30", "days", "per_event", value2="90", value2_meaning="maximum days of meet-and-confer"),
  t=T(start_event="enactment of prohibiting law", duration="no less than 30 and no more than 90 days", frequency="per_event"),
  subtype="other", xref="DA:25")

# ---------------- 18 Confidentiality ----------------
R(17, "DA:18",
  "Company may designate any trade secrets or confidential business information included in any report or other writing delivered to City pursuant to or in connection with this Agreement by any method intended to clearly set apart the specific material that Company claims to be either its trade secrets or confidential business information",
  "regulative", "Company", "developer", "may", "designate trade secrets and confidential business information",
  "Confidential Business Information", "R8_governance", beneficiary="Company")
R(18, "DA:18",
  "Unless or until the Texas Attorney General renders a fi nal decision indicating that all or part of the information must be disclosed (after City opposes the release as described below), City shall redact or delete any Confidential Business Information from any records it makes available for inspection or of which it provides copies.",
  "regulative", "City", "city", "shall", "redact Confidential Business Information from released records",
  "Confidential Business Information", "R8_governance", beneficiary="Company",
  cond="unless Texas Attorney General final decision requires disclosure", legal="Texas Public Information Act")
R(18, "DA:18",
  "Within two (2) Business Days following City 's receipt of any request to inspect or obtain copies of public records relating to this Agreement, City shall provide written notice of the same to Company, which notice shall include a copy of such request. Such notice shall also include instructions and deadline(s) for Company to make its argument of confidentiality to the Texas Attorney General.",
  "regulative", "City", "city", "shall", "notify Company of records requests within 2 Business Days",
  "notice of public records request", "R8_governance", beneficiary="Company",
  cond="City receives request for public records relating to this Agreement",
  q=Q("stated", "2", "days", "per_event"),
  t=T(start_event="City receipt of records request", deadline_complete="Within two (2) Business Days", frequency="per_event"),
  legal="Texas Public Information Act", flag="Unit is Business Days, recorded as days.")
R(18, "DA:18",
  "City shall not allow inspection or provide copies of any such requested records until Company shall have had not less than 10 Business Days (following and excluding the day on which Company receives such notice) to determine whether to contest the right of any party to inspect or receive copies of such records.",
  "regulative", "City", "city", "shall_not", "withhold requested records for at least 10 Business Days",
  "requested records", "R8_governance", beneficiary="Company",
  q=Q("stated", "10", "days", "per_event"),
  t=T(start_event="Company receipt of notice", duration="not less than 10 Business Days", frequency="per_event"),
  flag="Unit is Business Days, recorded as days.")
R(18, "DA:18",
  "Additionally, upon such a request for public records and within the time periods required pursuant to the Texas Public Information Act (\" TPIA\"), City shall submit a brief to the Texas Attorney General's Office opposing the release of any Confidential Business Information and identifying the basis for any claimed exceptions under the TPIA;",
  "regulative", "City", "city", "shall", "file AG brief opposing release of Company information",
  "brief to Texas Attorney General", "R8_governance", beneficiary="Company",
  cond="request for public records", t=T(deadline_complete="within the time periods required pursuant to the TPIA", frequency="per_event"),
  legal="Texas Public Information Act")
R(18, "DA:18",
  "provided, however, nothing herein shall prevent or limit Company's right to claim any exemption from disclosure it believes applicable directly to the Texas Attorney General.",
  "constitutive", "Company", "developer", "may", "preserve Company's right to claim exemptions directly",
  "disclosure exemptions", "R8_governance", beneficiary="Company", legal="Texas Public Information Act")
R(18, "DA:18",
  "City shall not allow inspection or provide copies of any Confidential Business Information unless and until the Texas Attorney General renders a final decision indicating that all or part of the information must be disclosed (after opposing the release of such information as described above and pursuant to the processes outlined in the TPIA).",
  "regulative", "City", "city", "shall_not", "withhold Confidential Business Information absent AG final decision",
  "Confidential Business Information", "R8_governance", beneficiary="Company",
  exception="Texas Attorney General final decision requiring disclosure", legal="Texas Public Information Act")
R(18, "DA:18",
  "Any such action to enjoin the release of Confidential Business Information may be brought in the name of Company or City.",
  "regulative", "Company or City", "both", "may", "sue to enjoin release in Company's or City's name",
  "action to enjoin release", "R6_security_remedy", beneficiary="Company")
R(18, "DA:18",
  "The costs, damages, if any, and attorneys' fees in any proceeding commenced by Company or at its request by City to prevent or enjoin the release of Confidential Business Information in any public records relating to this Agreement shall be borne by Company.",
  "regulative", "Company", "developer", "shall", "bear costs of proceedings to block disclosure",
  "costs, damages and attorneys' fees", "R6_security_remedy", beneficiary="City", payer="Company",
  cond="proceeding to enjoin release commenced by Company or at its request", q=Q("absent", unit="USD"))

# ---------------- 19 Mutual assistance / disputes ----------------
R(18, "DA:19",
  "The Parties will do all things re asonably necessary or appropriate to carry out the objectives, terms and provisions of this Agreement and to aid and assist each other in carrying out such objectives, terms and provisions, including without limitation, the City facilitating approval of Ci ty permits, documents, and other instruments as may be reasonably necessary in carrying out such objectives.",
  "regulative", "City and Company", "both", "reasonable_efforts", "assist each other; City facilitates City permits",
  "Agreement objectives; City permits", "R8_governance", beneficiary="Company")
dr = R(18, "DA:19",
       "In the case of any disputes arising under this Agreement, the City and Company agree to attempt to resolve such disputes through good faith negotiations between authorized representatives of both P arties.",
       "regulative", "City and Company", "both", "reasonable_efforts", "negotiate disputes in good faith",
       "dispute", "R6_security_remedy", cond="dispute arising under this Agreement")
R(18, "DA:19",
  "If necessary, both Parties agree to submit a dispute to a non- binding mediation.",
  "regulative", "City and Company", "both", "shall", "submit unresolved disputes to non-binding mediation",
  "dispute", "R6_security_remedy", parent=dr, cond="negotiation fails (if necessary)")
R(18, "DA:19",
  "If a dispute cannot be resolved through non-binding mediation, either Party may pursue any available legal remedies i n any court of competent jurisdiction that satisfies the requirements of Section 16, or, if both Parties mutually agree, the dispute may be submitted to binding arbitration in accordance with procedures to which both Parties agree.",
  "regulative", "either Party", "both", "may", "litigate or, by agreement, arbitrate after mediation fails",
  "dispute", "R6_security_remedy", parent=dr, cond="mediation fails", xref="DA:16")

# ---------------- 20 City procedures / reps ----------------
R(19, "DA:20",
  "The City Council, after conducting a duly -noticed public meeting, adopted the Resolution on December 5, 2023, effective immediately upon adoption, which resolution (i) confirmed the City Council's approval of this Agreement and the City Council's finding that the provisions of this Agreement are consistent with Applicable City Rules and (ii) authorized the execution of this Agreement.",
  "constitutive", "City Council", "city", "none", "state Resolution approved and authorized this Agreement",
  "Resolution", "R8_governance", xref="RES:2; RES:3",
  flag="Cross-document inconsistency: the Resolution (pp.2-3) predates this Oct 2024 draft, does not mention this Agreement or a consistency finding, and only authorizes 'associated agreements'.")
R(19, "DA:20",
  "The Parties represent and warrant to each other that (a) each Party has the full power and authority to enter into this Agreement and to perform its obligations hereunder, and (b) this Agreement is a valid and binding obligation, enforceable against each Party in accordance with the terms hereof.",
  "constitutive", "City and Company", "both", "none", "warrant authority and enforceability", "authority to contract",
  "R8_governance")
R(19, "DA:20",
  "The City represents and warrants to the Company that the execution and delive ry of this Agreement has been validly authorized by all necessary governmental or other action and does not conflict with any other agreements entered into by the City. Company represents and warrants that this Agreement does not conflict with any other agreements entered into by Company.",
  "constitutive", "City and Company", "both", "none", "warrant authorization and no conflicting agreements",
  "authorization; conflicts", "R8_governance")

# ---------------- 21 No third party rights ----------------
R(19, "DA:21",
  "The provisions and conditions of this Agreement are solely for the benefit of the Parties, including any successor or permitted assign of Company, and are not intended to create any rights, contractual or otherwise, to any other person or entity.",
  "constitutive", "City and Company", "both", "none", "deny third-party rights under Agreement",
  "third-party rights", "R6_security_remedy", beneficiary="Parties and permitted assigns")

# ---------------- 22 Force Majeure ----------------
fm = R(19, "DA:22",
       "It is expressly understood and agreed by the Parties to this Agreement that, except for payments of the Reimbursement rightfully due hereunder or the obligations set forth in Section 4.1, if the performance of any obligations hereunder is delayed by reason of Force Majeure, the Party so obligated or permitted shall be excused from doing or performing the same during such period of delay, so that the time period applicable to such design or construction requirement and the completion deadline shall be extended for a period of time equal to the period such P arty was delayed;",
       "regulative", "Party delayed by Force Majeure", "both", "none", "excuse and extend performance for Force Majeure delays",
       "performance deadlines", "R7_contingent_adaptation", cond="performance delayed by Force Majeure",
       exception="payments of the Reimbursement and City's Section 4.1 obligations",
       t=T(duration="equal to the period of delay"), subtype="force_majeure",
       xref="DA:2(Force Majeure); DA:4.1; DA:4.2.1",
       flag="Refers to 'the completion deadline' although no construction completion deadline is stated anywhere in the DA.")
R(19, "DA:22",
  "provided, however, in all cases, only to the extent that the Party claiming Force Majeure (1) did not cause such Force Majeu re condition, and (2) throughout the pendency of such Force Majeure condition, utilizes commercially reasonable efforts to minimize the impact and delays caused by such Force Majeure condition.",
  "regulative", "Party claiming Force Majeure", "both", "reasonable_efforts", "mitigate Force Majeure delay; no relief if self-caused",
  "Force Majeure impact", "R7_contingent_adaptation", parent=fm, cond="claiming Force Majeure",
  t=T(duration="throughout the pendency of such Force Majeure condition"), subtype="force_majeure")

# ---------------- 25 Amendment ----------------
R(20, "DA:25",
  "Notwithstanding anything to the contrary herein, this Agreement shall not be amended unless executed in writing by both Parties and approved by the City Council.",
  "regulative", "City and Company", "both", "shall_not", "amend only in writing with City Council approval",
  "amendments", "R8_governance")

# ---------------- 26 Jury waiver ----------------
R(20, "DA:26",
  "EACH PARTY HEREBY WAIVES, TO THE FULLEST EXTENT PERMITTED BY LAW, ANY RIGHT TO TRIAL BY JURY OF ANY CLAIM, DEMAND, ACTION OR CAUSE OF ACTION (I) ARISING UNDER THIS AGREEMENT OR (II) IN ANY WAY CONNECTED WITH OR RELATED OR INCIDENTAL TO THIS AGREEMENT OR ANY OF THE TRANSACTIONS RELATED HERETO. EACH PARTY HEREBY AGREES AND CONSENTS THAT ANY SUCH CLAIM, DEMAND, ACTION OR CAUSE OF ACTION SHALL BE DECIDED BY A COURT TRIAL WITHOUT A JURY AND THAT EITHER PARTY MAY FILE A COPY OF THIS AGREEMENT WITH ANY COURT AS EVIDENCE OF SUCH WAIVER.",
  "regulative", "each Party", "both", "shall_not", "waive jury trial for Agreement claims",
  "right to jury trial", "R6_security_remedy")

# ---------------- 28 Vested rights ----------------
R(20, "DA:28",
  "This Agreement does not abrogate any rights established or preserved by any applicable law, or by any other agreement or contract executed by the City and the Company or an Affiliate , or that have vested or may vest pursuant to common law or otherwise.",
  "constitutive", "City and Company", "both", "none", "preserve Company's other vested and contractual rights",
  "vested rights", "R8_governance", beneficiary="Company and Affiliates", xref="380 Agreement; Contract of Sale")

# ---------------- write ----------------
with open(OUT / "elpaso_DA.jsonl", "w", encoding="utf-8") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")

# ledger
from collections import OrderedDict
titles = {
    "RES:2": "Resolution - allocation of TED funds (<= $5,000,000)",
    "RES:3": "Resolution - City Manager authorization",
    "DA:2(Approvals Deadline)": "Definitions - Approvals Deadline (notice to proceed)",
    "DA:2(Development Costs)": "Definitions - Development Costs",
    "DA:2(Force Majeure)": "Definitions - Force Majeure",
    "DA:2(Road Improvements)": "Definitions - Road Improvements",
    "DA:3": "Term", "DA:4.1": "City's Obligations", "DA:4.2.1": "Company commitments; Reimbursement",
    "DA:4.2.2": "Disbursement Request; acceptance; payment timing", "DA:4.2.3": "No competitive bidding",
    "DA:4.2.4": "Failure of TxDOT Approval / rights-of-way; termination option; Design Plans",
    "DA:4.2.5": "No conditioning of site approvals; independence from 380 Agreement",
    "DA:5": "Waiver of Fees", "DA:6.1": "General Breach", "DA:6.2": "City's Sole Remedy",
    "DA:6.3": "Mutual Waiver of Consequential Damages", "DA:6.4": "No Cross-Defaults",
    "DA:7": "Independent Contractor", "DA:8": "Indemnification and Release",
    "DA:10.1": "Assignment - Affiliates", "DA:10.2": "Collateral Assignment", "DA:10.3": "Other Assignment",
    "DA:11": "Estoppel Certificate", "DA:12": "Compliance with Laws; Agreement controls",
    "DA:13": "Limited Waiver of Immunity", "DA:14.2": "Ethical Business Practices; No Procurement Process",
    "DA:16": "Venue and Jurisdiction; Attorneys' Fees", "DA:17": "Severability; Conflicting Law",
    "DA:18": "Confidential Information", "DA:19": "Mutual Assistance; Dispute Resolution",
    "DA:20": "City Procedures and Actions", "DA:21": "No Third-Party Rights", "DA:22": "Force Majeure",
    "DA:25": "Entirety of Agreement (amendment rule)", "DA:26": "Waiver of Jury Trial",
    "DA:28": "Effect on Other Vested Rights",
}
secs = OrderedDict()
for r in rows:
    secs.setdefault(r["locator"], []).append(r["stmt_id"])
sections = [{"locator": k, "title": titles.get(k, k), "rows": v} for k, v in secs.items()]
skipped = [
    {"locator": "MEMO", "reason": "other:internal review memo"},
    {"locator": "RES:recitals", "reason": "recital"},
    {"locator": "RES:1", "reason": "recital"},
    {"locator": "RES:signatures", "reason": "boilerplate"},
    {"locator": "DA:title-preamble", "reason": "definition_without_threshold"},
    {"locator": "DA:Recital A", "reason": "recital"},
    {"locator": "DA:Recital B", "reason": "recital"},
    {"locator": "DA:Recital C", "reason": "recital"},
    {"locator": "DA:Recital D", "reason": f"duplicate_of:{res2}"},
    {"locator": "DA:NOW-THEREFORE", "reason": "boilerplate"},
    {"locator": "DA:1", "reason": "boilerplate"},
    {"locator": "DA:2(intro)", "reason": "definition_without_threshold"},
]
for d in ["380 Agreement", "Affiliate", "Applicable City Rules", "Business Day", "City Council", "Company's Property",
          "Confidential Business Information", "Contract of Sale", "Effective Date", "First Segment of Stan Roberts",
          "Reimbursement", "Term", "TPIA", "TxDOT", "TxDOT Approval"]:
    skipped.append({"locator": f"DA:2({d})", "reason": "definition_without_threshold"})
skipped += [
    {"locator": "DA:4", "reason": "other:article heading only; content coded at DA:4.1-4.2.5"},
    {"locator": "DA:4.2", "reason": "other:subsection heading only; content coded at DA:4.2.1-4.2.5"},
    {"locator": "DA:6", "reason": "other:article heading only; content coded at DA:6.1-6.4"},
    {"locator": "DA:9", "reason": "boilerplate"},
    {"locator": "DA:10", "reason": "other:article heading only; content coded at DA:10.1-10.3"},
    {"locator": "DA:14", "reason": "other:article heading only; content coded at DA:14.2"},
    {"locator": "DA:14.1", "reason": "boilerplate"},
    {"locator": "DA:15", "reason": "boilerplate"},
    {"locator": "DA:23", "reason": "boilerplate"},
    {"locator": "DA:24", "reason": "boilerplate"},
    {"locator": "DA:27", "reason": "boilerplate"},
    {"locator": "DA:signatures", "reason": "boilerplate"},
    {"locator": "DA:Exh.index", "reason": "other:exhibit index page"},
    {"locator": "DA:Exh.A", "reason": "other:map exhibit (First Segment of Stan Roberts); no extractable text"},
    {"locator": "DA:Exh.B", "reason": "other:map exhibit (location of Road Improvements); no extractable text"},
    {"locator": "DA:Exh.C", "reason": "other:street cross-section drawing; no extractable text (referenced by elpaso-DA:2(Road Improvements) rows)"},
]
ledger = {
    "note": "elpaso_road.txt: City Attorney memo (p1), City Council Resolution Dec 5 2023 (p2-3), Development Agreement for Road Improvements - Stan Roberts Sr. Avenue (p4-29). Row page = 95 + source page. Codebook v1.3. Partial sections: DA:16 venue/governing-law sentences and DA:17 severability sentence are boilerplate within coded sections; DA:14.2 embedded definitions (Anything of Value, Government Authority, Government Official) are definition_without_threshold.",
    "codebook_version": "v1.3",
    "sections": sections,
    "skipped": skipped,
}
(OUT / "elpaso_DA.ledger.json").write_text(json.dumps(ledger, indent=2, ensure_ascii=False), encoding="utf-8")
print(len(rows), "rows;", len(sections), "sections;", len(skipped), "skipped")
