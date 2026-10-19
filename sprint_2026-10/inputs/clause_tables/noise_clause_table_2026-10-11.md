# 数据中心协议中的 noise 条款核对表（2026-10-11）

配套数据文件：`notes/noise_clause_table_2026-10-11.csv`（33 行，9 个项目）。每一行的编码都对照原文逐段核读，没有直接沿用 `dataset/clauses_v1.1.csv` 的编码。

## 1. 来源与方法

**检查的文件**

- `sources/pdftext/*.txt` 全部 36 个文件，以及 `sources/Lancaster-CBA-Draft.txt`。
- `sources/pima/*.txt`（17 个）和 `sources/pima/acc/*.txt`（13 个 ACC 文件）。
- 项目名称、instrument 和文件状态取自 `dataset/projects_registry_v1.csv`。`wallingford` 不在 registry 中，相关字段直接按原文填写。
- 对没有可用文本的 PDF 做了补充检查（只写入 scratchpad，没有改动 `sources/`）：
  - `cedar_qts_full.txt` 每页都是空的。我对 `sources/cedar_qts_full.pdf`（73 页）做了 tesseract OCR，结果中唯一的 "Sound" 来自 "Revitalize Iowa's Sound Economy (RISE)"，没有 noise 条款。
  - `stlouis_cup.txt` 是一词一行的表格文本，因此用 `pdftotext -layout sources/stlouis_cup.pdf` 还原了表格结构后再阅读。
  - 对 `stlouis_termsheet`、`stlouis_final`、`hermantown`、`piqua`、`liberty`、`beaverdam`、`elpaso_*`、`fortmeade_*`、`festus2`、`cedar_qts_resolution` 的 PDF 重新做了 `pdftotext`，结果均为 0 命中。

**检索词**（不区分大小写，`LC_ALL=C grep`）：noise, sound, decibel, dB, dBA, dB(A), LEQ, acoustic(al), vibration, generator（含 generator testing）, quiet, nuisance, audible, hum, construction hours / hours of operation / work hours, sound level, sound attenu*。

**核对方式**

- 对每一处命中，都读了所在条款的完整段落，并查了交叉引用的条款（default、cure、term、bond 等）。
- 页码取 `=====PAGE n=====` 标记所示的物理页。
- CSV 中的 `quote` 全部用脚本做过校验：去掉空白和页标记后，必须能在源文件中逐字找到。St. Louis 的 quote 对照的是一词一行的原始 txt。
- `existing_dataset_stmt_id` 是用正则检索 `clauses_v1.1.csv` 全部字段后人工匹配的。

**编码约定**

- 每个"项目 × 不同条款"占一行。
- `repeat_testing_over_life` 只在有周期性或持续性测试时记为 yes。只由投诉触发的复测、或只在扩建时复测，都记为 no，并在 notes 中说明。
- 原文不能确定的地方一律写 unclear，不做推测。

**重复文件**

| 文件 | 重复关系 | 处理 |
|---|---|---|
| `Lancaster-CBA-Draft.txt` | 与 `pdftext/lancaster.txt` 的 noise 文本逐字相同 | 以后者计页码 |
| `stlouis_combined.txt` | termsheet + cup 的合并文件 | 只按 `stlouis_cup.txt` 记录 |
| `festus_combined.txt` | 与 `festus.txt` 的 noise 段落相同 | 只按 `festus.txt` 记录 |
| `elpaso_combined.txt` | — | 0 命中 |

## 2. 项目汇总

"项目层面主编码"取该项目主要 limit 条款的编码。如果项目没有 limit 条款，就取最主要的那一条。

| project | instrument | standard_type | detection_mode | repeat testing | protected receivers（简） |
|---|---|---|---|---|---|
| lancaster | CBA（公开草案） | background_tied | both | no | 相邻的 Residential / PO 分区或 Effective Date 时已存在的住宅；在受声住宅物业线测量 |
| loudoun_crossmill | Rezoning proffers | absolute（55 dB(A)） | scheduled | no | 允许独户住宅的 contiguous lot 的 lot line（含隔 Sycolin Rd / Crosstrail Blvd 的地块） |
| frye | Development agreement | ordinance（Chandler Code 35-2214；协议本身采用 ambient baseline 机制） | scheduled | yes（"subsequent years" 的 studies，频率由 code 规定） | unclear（由 code 定义，code 不在 sources 中） |
| wallingford | Host municipality fee agreement | unclear（以 168 h 背景基线为依据、由 Town 认可的 design goals；无数值） | scheduled | no（只在扩建完成时复证） | 最近住宅；在住宅物业线边缘测量 |
| frederick | DRRA 提案（已被否决） | absolute（55 dBA） | unclear（按 Bill 25-05 监测，Exhibit J 不在文本中） | unclear | 设施所在地块的任一边界线 |
| stlouis | CUP 条件（摘要文件） | ordinance（St. Louis Noise Ordinance） | scheduled（年度第三方报告） | yes | 所有相邻地块线 |
| deforest | Pre-annexation agreement（草案，已撤回） | qualitative（"maximum extent practicable"）+ ordinance reference | both（开发前建模；业主在投产后 1 年内提出收购主张） | no | 1/4 英里内住宅（建模）；I-39-90-94 以西 1/4 英里内住宅（收购） |
| festus | Infrastructure & funding agreement | ordinance（ordinance reference only） | unclear | unclear | 未规定 |
| port_washington | DA 附件中 2004 年 City/Town 协议的 BP 分区标准 | qualitative（以车辆交通噪声为参照） | none | no | 任一住宅分区边界（是否适用于本数据中心不明） |

## 3. 计数

**纳入口径**

- 有 noise 实质条款的项目共 **7 个**：lancaster、loudoun_crossmill、frye、wallingford、frederick、stlouis、deforest。
- 另有 2 个边缘项目单独列出，不计入下面的交叉表：festus（只有 ordinance reference 和 sound 标准冻结）、port_washington（条款适用对象不明）。

**按 standard_type（7 个项目）**

| standard_type | 项目数 | 项目 |
|---|---|---|
| absolute | 2 | loudoun_crossmill, frederick |
| background_tied | 1 | lancaster |
| ordinance | 2 | frye, stlouis |
| qualitative | 1 | deforest |
| cumulative | 0 | — |
| unclear | 1 | wallingford |

加上 2 个边缘项目后：ordinance 为 3（+festus），qualitative 为 2（+port_washington）。

**按 detection_mode（7 个项目）**

| detection_mode | 项目数 | 项目 |
|---|---|---|
| scheduled | 4 | loudoun_crossmill, frye, wallingford, stlouis |
| both | 2 | lancaster, deforest |
| complaint | 0 | — |
| unclear | 1 | frederick |

**standard_type × detection_mode（7 个项目）**

| | scheduled | complaint | both | unclear | 合计 |
|---|---|---|---|---|---|
| absolute | 1（loudoun） | 0 | 0 | 1（frederick） | 2 |
| background_tied | 0 | 0 | 1（lancaster） | 0 | 1 |
| ordinance | 2（frye, stlouis） | 0 | 0 | 0 | 2 |
| qualitative | 0 | 0 | 1（deforest） | 0 | 1 |
| unclear | 1（wallingford） | 0 | 0 | 0 | 1 |
| 合计 | 4 | 0 | 2 | 1 | 7 |

**设施运营期内的重复测试（7 个项目）**

- yes：2 个（frye，依 City Code；stlouis，年度报告）。
- no：4 个（lancaster, loudoun_crossmill, wallingford, deforest）。
- unclear：1 个（frederick）。

**行级 provision_type 分布（33 行）**

| provision_type | 行数 |
|---|---|
| limit | 5 |
| study-measurement | 8 |
| mitigation-design | 5 |
| operating-hours | 3 |
| complaint-process | 1 |
| reporting | 1 |
| remedy | 3 |
| ordinance-reference | 3 |
| other | 4 |

## 4. 有关键词命中但没有实质 noise 条款的文件

| 文件 | 命中内容 | 不纳入的原因 |
|---|---|---|
| `cedar_google.txt` | "Revitalize Iowa's Sound Economy (RISE)" | 误命中。existing dataset 中 cedar_google-049 也因此词被检索到 |
| `cedar_qts_full.txt`（OCR） | 同上 RISE | 误命中 |
| `dekalb_vector.txt` | 开发图上的 "Screen Wall/Acoustic Panels"；Exhibit D Standard 10 中可用 "Acoustical Walls" 作遮挡；Standard 11 称围栏 "potentially acoustical treatments" | 条款目的是视觉遮挡（"obstruct the views"），没有噪声限值、测量或义务。第 1443 行附近的 OCR 是乱码 |
| `provo.txt` | Planning Commission Report of Action 中申请人称物业线噪声为 60–65 dBA；另有公众来信 | 都是申请人陈述和公众意见，不是协议条款。条件 1 的 "equipment mitigation plans" 没有提到噪声。registry 显示 rezoning 被否决 |
| `festus.txt` | §G Voluntary Residential Buyout 以 1,000 英尺距离为准 | 收购条款没有提到 noise，不计入（不同于 DeForest 5(I)） |
| `wallingford.txt` §3(f) | 发电机只限用于 emergency 和 peak shaving | 是用途限制，没有提到噪声 |
| `loudoun_crossmill.txt` III.C.b–d | generator / mechanical equipment screening | 明确用于视觉遮挡（"To minimize the visibility"），不计入 |
| `x8.txt` | "ethically sound" 等 | 是学术论文（Bertsimas et al., *The Price of Fairness*），不是协议 |
| `sources/pima/moratorium_resolution_2026-56.txt`、`zoning_datacenters_dist3.txt` | 暂停令的理由中提到 noise；分区修订议题列出 "noise abatement" | 是政策文件，不是项目协议。Project Blue MOA（`moa_CT2500000087`、`pdftext/pima.txt`）、Acquisition Agreement 和 ACC 文件中都没有 noise 条款 |
| `sources/pima/acquisition_agreement_CT2500000038.txt` | "DBA"（Doing Business As） | 误命中 |
| `lancaster.txt` Recital J、§1.2 | 目标性表述（"Management and control of noise emissions"） | 不是独立义务。实质条款见 3.1 等行 |
| `lancaster.txt` §12.2 | 本项目不受正在制定的数据中心分区法规影响 | 是一般性监管豁免，没有提到 noise，只在此记录 |

其余文件 0 命中：beaverdam、cedar_qts_resolution、desoto、elpaso_*、festus_2、fortmeade_*、groton、hermantown、liberty、middlesex_cba、piqua、stlouis_termsheet、stlouis_final、warrenton。

`festus_fas.txt` 只有空页标记（50 词），没有可检索的文本。`sources/` 中没有对应的独立 PDF，`festus2.pdf` 是 Preliminary Funding Agreement。

registry 中 `columbia_ga` 的备注写着 "65 dB (news)"，但没有文本来源（text_available = no），因此没有纳入。

## 5. existing dataset 与原文的差异

| stmt_id | 差异 |
|---|---|
| frye-010、frye-013 | page 记为 1，原文在物理第 3 页 |
| frye-015 | t_frequency 记为 "annual"，协议原文只写 "in subsequent years"，没有写频率 |
| loudoun_crossmill-047 | t_start_event 记为 "data center use proposed"，原文时点是 "prior to the approval of the first site plan on the Property" |
| lancaster-001/-002/-006/-009/-011 | verification 记为 third_party，但 3.1.1 没有说明由谁测量；只有 Noise Mitigation Plan 要求由声学工程师认证（3.1.3）。属于轻微差异 |
| frederick-089 | verification 记为 third_party，原文只写按 Bill 25-05 监测，Exhibit J 不在文本中，无法核实 |
| deforest-070 | verification 记为 city_inspection，原文没有写核查方式 |
| festus-067 | page 记为 13，含 "sound" 的冻结条款句子在 festus.txt 物理第 12 页 |
| port_washington-401、-404 | 被编码为数据中心义务。原文中它们是 2004 年 City/Town Settlement Agreement 的 Exhibit "F" BP 分区标准，按该协议 Art. IX 适用于 Knellsville 的 "all new development"。2025 年 Supplemental Agreement 只是允许 Project Site 采用 Town 的 BP-1/BP-2 用途，是否适用于数据中心不明 |
| （未编码） | Loudoun 一般条款中"含 noise study 在内的 CO 前提交义务未完成则不发 CO"一句，没有对应的 stmt_id |

关于覆盖范围：任务说明中提到原 xlsx 的 "noise" 表只有 Loudoun（13 行）和 Lancaster（22 行）。但 `clauses_v1.1.csv` 实际已有 noise 相关行的项目还包括 frye、frederick、stlouis、deforest、festus、port_washington（另有 cedar_google、dekalb_vector 的误命中）。其中 Lancaster 相关行数为 23（含 lancaster-220，即五个计划的 60 天提交期限）。

## 6. 未决问题

1. **草案与签署版本**
   - Lancaster 是公开草案。
   - Frederick 是被否决的提案，且未签署。
   - DeForest 是已撤回的草案，而且只是对未来 Development Agreement 的条款约定（"The Development Agreement will also ..."）。
   - Wallingford 的执行日期空白、签名栏未签，且不在 registry 中。
   - Frye 的生效日期和决议号空白（registry 记为 Approved）。
   - St. Louis 使用的是 "Summary of Conditional Use Provisions"，不是许可原文。
2. **只能通过引用得知的标准**
   - Frye 的 Chandler City Code 35-2214(3)–(7)、Frederick 的 Bill 25-05（Exhibit J）、Festus City Code 405.560 / 405.185、St. Louis Noise Ordinance、DeForest 村条例都不在 sources 中。
   - 因此这些项目的限值数值、受体和监测频率无法核实。
   - Frye 的 repeat testing 记为 yes，依据只是协议 2.5 的措辞。
3. **Lancaster 3.1.1 的比较对象**："transmit any noise ... exceeding the ambient" 没有说明比较的是项目自身贡献还是总声级。
4. **Loudoun III.E.a**：pre-construction study 写的是 "noise study of existing conditions on the Property"，又要求 "verifying the applicable maximum sound level"，看不出是背景测量还是预测模型。另外，III.E.c.ii 中的交叉引用 "Proffer II.D.b." 应为 III.E.b。
5. **Wallingford 的限值**：限值是"由 Owner 顾问依据背景基线制定、Town 认可的 design goals"，没有数值，因此 standard_type 记为 unclear。基线定义引用的 2021-05-26 Town 顾问报告不在 sources 中。
6. **文本质量**
   - `festus.txt` 是 OCR 质量文本（条目编号丢失，有 "toTier"、"suifur" 等错字），locator 依据 existing dataset 和上下文推断。
   - `port_washington.txt` 的附件是扫描件，相关段落可读。
   - `dekalb_vector.txt` 部分页是乱码，但没有发现 noise 实质条款。
   - `stlouis_cup.txt` 是一词一行的文本，已用 PDF 版面还原核对。
7. **Port Washington 的适用性**：BP 标准是否约束 Vantage 数据中心，需要读 DA 正文和分区批准文件来确认。

## 更新（2026-10-11）：现有数据集已按上表修正

上面列出的出入已逐条对照原文核实，并在 `dataset/` 中修正：14 行，记录在 `dataset/changelog_v1.1.csv`（agent = `20261011_noise_verify`）。修改了 `extract_v1.1/` 中对应项目的 `.jsonl`、`.validated.jsonl`、`.mapped.jsonl`，只改动目标行；随后重建 `clauses_v1.1.csv` 和 `CBA_clause_data.xlsx`。重建后与原表相比只有这 14 处差异；`decision_variables_v1.csv` 内容不变。受影响的 7 个项目重新校验均为 0 issues（Festus 以 `festus_combined.txt` 为源文本）。

- 页码：frye-010、frye-013（1 → 3），festus-067（13 → 12）。
- 频率：frye-015 `t_frequency` annual → 空（原文只写 "in subsequent years"）。
- 起始事件：loudoun_crossmill-047 `t_start_event` → 空（时点由 "prior to the approval of the first site plan" 决定）。
- 核实方：lancaster-001、-002、-006、-009、-011，frederick-089 由 third_party 改为 none_stated；deforest-070 由 city_inspection 改为 none_stated。
- 适用性：port_washington-401、-404 加 `uncertainty_flag`，注明是否适用于数据中心不明。
