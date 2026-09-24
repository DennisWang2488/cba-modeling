import json, csv
from pathlib import Path
from collections import Counter

base = Path(__file__).resolve().parent.parent
src = json.loads((base / "cba_research_20260917/sources.json").read_text(encoding="utf-8"))
rows = []
tier_map = {"lancaster": "A", "liberty": "A", "cedar_google": "A", "cedar_qts": "A", "hermantown": "A",
            "stlouis": "B", "frederick": "A", "port_washington": "A", "piqua": "C", "naacp": "G", "nj_guidance": "G"}
for s in src:
    rows.append(dict(project_id=s["id"], project=s["project"], jurisdiction="", state="", doc_date=s["document_date"],
                     instrument=s["instrument"], status=s["status"], url=s["url"],
                     text_available="scan" if s["id"] == "piqua" else "yes",
                     clause_coded="no" if s["id"] == "piqua" else "pilot(partial)",
                     tier=tier_map[s["id"]], source_round="pilot", notes=s["review_depth"]))

new = [
    ("pima_blue", "Project Blue (Beale / Humphrey's Peak) MOA", "Pima County", "AZ", "2025-12", "Community-benefit MOA", "Beale signed; county signature blank", "https://pima.legistar.com/View.ashx?M=F&ID=15028222&GUID=0971B1C5-6857-4D43-B80D-3EDE758CEFB1", "yes", "no", "A", "$15M phased; soft enforcement; 3rd-party renewable verification"),
    ("desoto", "Mount Sunflower (Beale) DA", "De Soto", "KS", "2025-09-23", "Development agreement (IRB/PILOT)", "Approved; redacted", "https://www.desotoks.us/DocumentCenter/View/3805/Final-Development-Agreement-De-Soto---Mount-Sunflower", "yes", "no", "B", "PILOT, franchise fee cap, reporting, local labor CRE, water priority"),
    ("frye", "Frye Road (CBRE IM) DA", "Chandler", "AZ", "2024-07", "Development agreement", "Approved", "https://public.destinyhosted.com/chanddocs/2024/CC/20240715_1417/6280_CBREIM_Frye_Data_Center_Development_Agreement_-_FINAL.pdf", "yes", "no", "B", "env-only: water-cooling ban, noise baseline, perpetual term"),
    ("middlesex", "PAX-1 / Carlisle Development Partners CBA", "Middlesex Twp", "PA", "2026-08/09", "CBA + MDA + side letter", "Approved 2-0; unsigned copy; litigation", "https://middlesextwp.com/wp-content/uploads/2026/08/Community-Benefits-Agreement-8-18-26-Clean1849213.414.pdf", "yes", "no", "A", "6x$2.33M tranches; litigation escrow; PILOT backstop; covenant w/ land"),
    ("deforest", "QTS Project Greater Madison pre-annexation draft", "DeForest", "WI", "2026-01-09", "Pre-annexation agreement (draft)", "Withdrawn 2026-01-20", "https://hdp-us-prod-app-deforest-engage-files.s3.us-west-2.amazonaws.com/5717/6798/3333/DeForest_Pre-Annexation_Agreement_Draft.pdf", "yes", "no", "A", "buyback 110%, well repair, decommissioning bond, ratepayer hold-harmless, funds"),
    ("warrenton", "Crusoe Ch.100 plan", "Warrenton", "MO", "2026-04", "Ch.100 plan + cost/benefit", "Approved 4-2", "https://www.warrenton-mo.org/wp-content/uploads/2026/03/Plan-Cost-Benefit-Analysis-Crusoe-Data-Center.pdf", "yes", "no", "B", "jobs shortfall -> extra PILOT; payments split across taxing bodies"),
    ("festus", "CRG Festus infrastructure & funding agreement", "Festus", "MO", "2026-03-30", "Infrastructure development & funding agreement", "Approved; residents lawsuit", "https://festusmo.gov/DocumentCenter/View/2397", "scan", "no", "A", "$3M/yr y1-5, $5M/yr y6-10 contingent on abatement; fire station; buyout; well ban"),
    ("beaverdam", "Meta Beaver Dam (Degas LLC) TIF DA", "Beaver Dam", "WI", "2024-12-09", "Development/TIF agreement", "Signed", "https://www.wpr.org/wp-content/uploads/2025/04/Beaver-Dam-TIF-agreement.pdf", "scan", "no", "B", "fiscal only; $15M energy fund is separate pledge"),
    ("dekalb_vector", "Project Vector annexation & DA", "DeKalb", "IL", "2025", "Annexation & development agreement", "Adopted", "https://fas.org/wp-content/uploads/2026/08/Dekalb-IL-Project-Vector-Annexation-and-Dev-Agreement.pdf", "scan", "no", "B", ""),
    ("cedar_qts_full", "QTS Cedar Rapids A&R DA (full text)", "Cedar Rapids", "IA", "2025-12-02", "Amended & restated development agreement", "Approved", "https://fas.org/wp-content/uploads/2026/08/Cedar-Rapids_-_AMENDED-DEVELOPMENT-AGREEMENT_-CP-Contr-Agree-Misc-TIF-0003-2024-1409-12-25-12-2-2025-DEV-AGR-AMENDED-QTS-CEDAR-RAPIDS-I-76TH-AVE-SW.pdf", "not_fetched", "no", "A", "closes pilot gap on restated agreement"),
    ("fortmeade", "Project Stonebridge DA", "Fort Meade", "FL", "2026-04-16", "Development agreement", "Approved; 2 lawsuits", "", "no", "no", "A?", "only state letter found; $10M infra, 50k gpd reserve (news)"),
    ("chesterfield", "Air/Sky/Peanut fixed tax-rate & water agreements", "Chesterfield County", "VA", "2025-06-30", "Fixed tax-rate agreements", "Executed", "https://www.chesterfield.gov/DocumentCenter/View/48235", "not_fetched", "no", "C", "fiscal only"),
    ("sulphur", "SSDC1 (MSB Global) Ch.380", "Sulphur Springs", "TX", "2025-05-09", "Ch.380 incentive", "Executed", "https://assets.comptroller.texas.gov/dat/ch380/0011738/0011738-Sulphur%20Springs.pdf", "not_fetched", "no", "C", "incentive type"),
    ("goldin", "Goldin DeKalb Ord. 2024-034", "DeKalb", "IL", "2024-07-22", "DA amendment", "Adopted", "https://www.cityofdekalb.com/DocumentCenter/View/18260", "not_fetched", "no", "C", "electricity tax min $125k/yr; water reserve"),
    ("stratos", "Stratos AI Campus MDA", "Box Elder County", "UT", "2026-04-23", "MIDA master development agreement", "Approved in substantial form", "https://www.midaut.org/s/MDA-Stratos-Development-Agreement-23April2026.pdf", "not_fetched", "no", "C", "tax allocation only"),
    ("trumbull", "AC Trumbull host municipality fee agreement", "Trumbull", "CT", "2025-10-06", "Host fee agreement", "Town counterpart pending", "", "not_fetched", "no", "C", "reporting only"),
    ("stlouis_final", "Armory / TerraWatt final community benefit plan", "St. Louis", "MO", "2026-09-15", "Community benefit plan", "LCRA approved; developer lawsuit 09-17", "", "no", "no", "A?", "final text not located"),
    ("columbia_ga", "Google / Kinetic MOU", "Columbia County", "GA", "2026-08", "MOU (bond-for-title)", "Approved; contingent on Nov 2026 referendum", "", "no", "no", "A?", "$40M/yr x7, 65 dB, well ban (news)"),
    ("marysville_aws", "AWS Marysville CRA", "Marysville", "OH", "2025-03-10", "CRA agreement", "Approved", "", "no", "no", "A?", "$15M/yr x15 (news); only FAS-index CBA we lack"),
    ("marysville_anadonna", "Anadonna Marysville South CRA/PILOT", "Marysville", "OH", "2025-11-10", "CRA + donation/PILOT", "Approved (news)", "", "no", "no", "B?", "FAS packet URL 404; use Municode MuniDocs"),
    ("elpaso_meta", "Meta Northeast El Paso CBA", "El Paso", "TX", "2026-06", "CBA (in negotiation)", "Not executed", "", "no", "no", "pipeline", ""),
    ("effingham", "OpenAI Project Camellia $80M compact", "Effingham County", "GA", "2026-07", "Pledge / forthcoming compact", "Not executed", "", "no", "no", "pipeline", ""),
    ("cameron", "Fluidstack $20M", "Cameron County", "TX", "2026-09", "Donation / CBA in negotiation", "Not executed", "", "no", "no", "pipeline", ""),
    ("provo", "B+F Timpanogos Tech Center DA", "Provo", "UT", "2026-03", "Development agreement", "Rezoning denied", "https://www.utah.gov/pmn/files/1393003.pdf", "not_fetched", "no", "B?", "closed loop, 4.38M gal/yr cap"),
    ("loudoun_crossmill", "Cross Mill Center proffers", "Loudoun County", "VA", "2025-07-15", "Rezoning proffers", "Approved 5-4", "https://loudoun.granicus.com/MetaViewer.php?view_id=89&clip_id=7984&meta_id=266768", "not_fetched(>10MB)", "no", "B?", ""),
    ("memphis_ord", "Memphis community benefit ordinance", "Memphis", "TN", "2025", "Ordinance (policy layer)", "Enacted", "", "no", "no", "G", "25% DC property tax within 5 mi (unverified)"),
    ("ma_eo658", "MA EO 658 + OEJE CBA guidelines", "Massachusetts", "MA", "2026-03/09", "State guidance", "In force", "https://www.mass.gov/doc/standards-and-guidelines-for-cbps-and-cbas-march-1-2026/download", "403", "no", "G", ">25MW must file CBA"),
    ("il_dceo", "IL DCEO CBA directive", "Illinois", "IL", "2026-06", "State guidance", "In force", "", "no", "no", "G", ""),
]
for r in new:
    rows.append(dict(project_id=r[0], project=r[1], jurisdiction=r[2], state=r[3], doc_date=r[4], instrument=r[5],
                     status=r[6], url=r[7], text_available=r[8], clause_coded=r[9], tier=r[10],
                     source_round="2026-09-17 screening", notes=r[11]))

excluded = ["Wurldwide El Paso 2023-12", "Microsoft Goodyear 2023", "QTS Digital Gateway North 2023 (voided 2026-07)",
            "Gotspace Groton/Wallingford 2021", "NE Edge Waterford 2023", "Meta DeKalb 2020", "Microsoft Quincy",
            "Palliser (CA)", "628 Western Ave (UK)", "Manor Farm (UK)"]
out = base / "dataset/projects_registry_v0.csv"
with out.open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
(base / "dataset/excluded.txt").write_text("\n".join(excluded), encoding="utf-8")
print(len(rows), "rows")
print("tier:", Counter(r["tier"] for r in rows))
print("text:", Counter(r["text_available"] for r in rows))
print("coded:", Counter(r["clause_coded"] for r in rows))
