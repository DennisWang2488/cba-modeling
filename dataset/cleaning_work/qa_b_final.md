# Independent final QA: obligors and rebuilt v1.1 artifacts

QA scope was read-only apart from this report. The current originals are in `extract/`; the edited copy is `extract_v1.1/`.

## Source and change log

- Both directories contain 19 document JSONL files. Source/final row IDs match exactly: 2,197 rows, no additions or removals.
- `statement_text` is byte-for-byte equal at the parsed field level for all 2,197 rows.
- SHA-256 hashes were calculated for all 19 original JSONL files. All 19 final-copy hashes differ, as expected after the logged cleaning edits; the original `extract/` contents were used as the immutable comparison baseline.
- The changelog has 9,222 entries across 9,222 row/field pairs. Every edit chain starts at the original value and ends at the final JSONL value; there are zero chain breaks, source-baseline mismatches, or final-value mismatches. Every actual non-null value difference is logged; no field change is unlogged.
- The 1,815 `q_value_num` entries with `old=null, new=null` record an explicit null in the new field where the original field was absent. They are null-field initialization events, not value changes.

## CSV and workbook

- `clauses_v1.1.csv` has 2,197 unique rows and 47 columns. Its IDs, statement quotes, quantity fields, and time fields match the final JSONL rows exactly.
- The workbook `attachments/CBA_clause_data_v1.1.xlsx` has the expected 2,197 clause rows and 45 selected columns. Those columns match the corresponding CSV fields. The workbook intentionally omits `ig_type` and `object_direct`; it has no extra columns. The 361 `q_value_num` cells stored as Excel integers match the CSV floats numerically.
- All 2,197 workbook statement quotes match the CSV quotes. Workbook contains zero formula cells, so no source strings were serialized as formulas. The README sheet includes the “Cleaning v1.1” paragraph.
- `q_value_num` is correct for all 382 plain numeric quantity values; no nonnumeric value received a number.

Final post-regeneration check: `statement_text` is now the last Clauses column (AS). Rechecking workbook values by header after the column reorder yielded zero mismatches, using numeric equality for `q_value_num`; the workbook SHA-256 is `87b69f8e97936617dab9a2f055889abbec2c5096630fca8d45f9af591fbe3a9b`. Formula cell count remains zero.

## Money table and links

- `money_terms.csv` contains exactly the 152 rows with `q_status=stated` and `q_unit=USD`, including 22 terms whose `q_value_num` is null because the source amount is a formula or otherwise not a plain number. All 14 requested fields match `clauses_v1.1.csv`; there are no missing, extra, or duplicate statement IDs.
- Across `parent_stmt_id`, `alternative_of`, and `cross_reference_stmt_id`, there are zero dangling or cross-document links. The parent/alternative inheritance graph has no cycles.
- The cross-reference navigation graph has 14 reciprocal or self-reference cycles, which are expected for section references and were left intact. Examples include `cedar_google-085 ↔ cedar_google-086`, `desoto-019 → desoto-019`, and `pima_blue-008 ↔ pima_blue-009`.

## Validator and Task B review

- All 19 final validator reports sum to 2,197 rows, zero `rows_with_issues`, zero `span_not_found`, and zero malformed JSONL lines.
- All 18 Task B `obligor_type` corrections are present in the final JSONL and CSV. Each was reread against its statement text: the two property-owner consents, developer-funded utility extension, assumed developer obligations, applicant compliance group, and owners’ audit right are project-side; independent Planning Commission responsibility is `third_party`; generic Frye assignment remains `both` and is flagged ambiguous; the Hermantown third-party and employee clauses disclaim liability; the Liberty City/Institute provisions name a joint enforcement team; and Beale/TEP jointly execute supply agreements.
- Each Task B correction’s old value matches the original extract JSONL. The final value matches the proposed patch. No Task B quote changed.

## Original JSONL SHA-256 manifest

- `beaverdam.jsonl`: `1518384159e1cc5c51310304dfbaeeb7b1c240dac573c039eb4486fd9b687b85`
- `cedar_google.jsonl`: `8e7125bbf751cf2f95ccf484e3ac6fc3ede710f95668998f5f3d99ea755f6d75`
- `cedar_qts.jsonl`: `ad4cb6579c6f2c6628788e93e128a3a470d4989986209c9bd5e6e3e429d83b49`
- `deforest.jsonl`: `df1daf2034d990135d63d6c87eb49c310f8bc532688a5c70204a222823419c0c`
- `dekalb_vector.jsonl`: `17802e5b508bc780944f5ecfb711cd9a8627f18563cbf396d807f1547dbcec98`
- `desoto.jsonl`: `d7ca5eae7eb04eebdbb78814a328292144b4662ba44df1aa4fe8994d625be31e`
- `festus.jsonl`: `7d937e051ef7e95bbd5b90bc573aeb92396e547b402316facf00e11812ddd38f`
- `frederick.jsonl`: `146b481518318e6b46addaac4efabe987133cfbba7ce2f54b959e994db93c1c0`
- `frye.jsonl`: `c41fcd38b37cd4454315d9b6a44183b3e99a2e59a4aca1079c6f51fa1857aeb1`
- `hermantown.jsonl`: `a27f47c08577f2f4cf98533de8dd175bc5fdfb45580ba2e0d530ef3eda9bf277`
- `lancaster.jsonl`: `5e7e93e3a2c62572c8e27aa4a61668b84dab3c289c1c4f4518d3ec3b6a027a23`
- `liberty.jsonl`: `80a7e66604c8f6df5e5dd74aade8634877b4c0a9a4f5c0eb1671aa2001dac6a5`
- `loudoun_crossmill.jsonl`: `fbd8243c7962db44ada9a78d8d6a73b15066e0334ef922704e828ac141bc2003`
- `middlesex.jsonl`: `ee387b6949478fa18d74205b325f764f85c90c2a37c5442b8bcffa3039bf5bee`
- `pima_blue.jsonl`: `ab27f85fcb16839a7506abc1898380b600de8e6ee63310d01f6747067ad7bdf3`
- `piqua.jsonl`: `ca6fabe5c4fa133d55172fa9cca59007f6e21507f08f68e82045f75b9d4768c3`
- `stlouis.jsonl`: `d26b90b469a310743112c46cee432c7cf63acb92a834c85882f5bdf7e0338316`
- `stlouis_ord.jsonl`: `07032b2f8a960681d026d3064e2e02e37a0cd48d01e5c2b82c96b2e210c71309`
- `warrenton.jsonl`: `bf6d7ae9338d3cd4a6d25afa2a090ea44a377e83ad6c0e42850b6dedfc70d63f`
