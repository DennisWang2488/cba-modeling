# 数据中心协议中的 jobs / employment 条款核对表（2026-10-11）

配套数据文件：`notes/jobs_clause_table_2026-10-11.csv`（44 行，11 个 project_id）。每一行的编码都对照原文逐段核读，没有直接沿用 `dataset/clauses_v1.1.csv` 的编码。方法与 `notes/noise_clause_table_2026-10-11.md` 相同。

## 1. 来源与方法

**检查的文件**

- `sources/pdftext/*.txt` 全部 36 个文件，以及 `sources/Lancaster-CBA-Draft.txt`（latin-1 编码，需 `LC_ALL=C` 才能 grep）。
- `sources/pima/*.txt`（17 个）和 `sources/pima/acc/*.txt`（13 个 ACC 文件）。
- 项目名称、instrument、文件状态取自 `dataset/projects_registry_v1.csv`。
- 补充 OCR（只写入 scratchpad，没有改动 `sources/`）：
  - `cedar_qts_full.txt` 每页为空。用 noise 核对时已做的 tesseract OCR（`sources/cedar_qts_full.pdf`，73 页）读取，第 10、19、28–30、36 页有 jobs 条款。CSV 中这些行的 `file` 写明 "OCR kept in scratchpad"，页码为 PDF 物理页。
  - `elpaso_380.pdf` 和 `elpaso_312.pdf` 没有文本层，`sources/pdftext` 中的 OCR 有整行丢失。对 380 第 3、12–14、20–21 页和 312 第 16、41 页重新做了 300 dpi OCR，用于补全被丢掉的句子（见第 6 节）。CSV 的 quote 仍取自 `sources/pdftext` 中可逐字找到的部分。

**检索词**（不区分大小写，`LC_ALL=C grep`）：job(s), employ*, hire/hiring, workforce, FTE, full-time, wage(s), salary, apprentic*, minority, veteran(s), disadvantaged, first source, job fair, local resident/labor/hire, MBE/WBE/DBE, prevailing, payroll, training；另对零命中文件补查 local contractor/vendor、union、trades、labor、scholarship、STEM、education、workforce。

**核对方式**

- 每处命中都读了所在条款全文，并追查交叉引用（定义、default、cure、term、remedy、上位合同）。
- 页码取 `=====PAGE n=====` 标记的物理页。El Paso 的 existing dataset 对 312 协议使用 `elpaso_combined.txt` 的连续页码，本表用 `elpaso_312.txt` 自身页码。
- `quote` 全部用脚本校验：去掉空白和页标记后，必须能在 `file` 列第一个路径的文件中逐字找到（cedar_qts_full 对照 scratchpad 中的 OCR 文本）。44 行全部通过。St. Louis term sheet 是一词一行的文本，按同样方法校验；其中 "speciﬁc" 保留了原文的连字字符。
- `existing_dataset_stmt_id` 由正则检索 `clauses_v1.1.csv` 的 statement_text 和 aim 后人工匹配。

**编码约定**

- 一行 = 项目 × 不同条款。380 与 312 协议中逐字相同的条款（定义、4.3、4.4.2、6.6）合为一行；后果不同的 6.3 分两行。
- `reference_type`：外部合同或法规决定数量时（HQJ Contract、Bond documents 以外的法规、市条例）记为 `ordinance`，并在 notes 中说明。Cedar Google 的 HQJ Contract 是州激励合同而非条例，也按此处理。
- `repeat_over_life` 只在协议写明周期性核查时记 yes。只规定一次报告、或只写 "in any year" 而未规定报告频率的，记 unclear。
- 补救的随缺口变化方式写在 `remedy_if_unmet` 开头：proportional / all-or-nothing / proportional with cliff / unclear / general default。
- 一般性的 non-discrimination 条款、M/WBE 采购（企业而非雇佣）条款、工伤和失业保险条款不计入（见第 5 节）。
- 原文不能确定的一律写 unclear。

**重复文件**

| 文件 | 重复关系 | 处理 |
|---|---|---|
| `Lancaster-CBA-Draft.txt` | 与 `pdftext/lancaster.txt` 的 6.2–6.3 文本逐字相同（只差空白） | 以后者计页码 |
| `elpaso_combined.txt` | = 380 + 312 + road DA（词数相加正好相等） | 按单个文件记录 |
| `stlouis_combined.txt` | = termsheet + cup | 只按 `stlouis_termsheet.txt` 记录 |
| `stlouis_final.txt` | 2017 TIF 条例 + 3 份文字相同的 redevelopment agreement | 只用第一份（第 8–62 页） |
| `sources/pima/moa_CT2500000087.txt`、`camemo_binding_moa.txt`、`moa_agenda_item.txt` | 与 `pdftext/pima.txt` 为同一 MOA | 以 `pdftext/pima.txt` 计页码 |

## 2. 项目汇总

"项目层面主编码"取该项目最主要的 jobs 承诺行。

| project | instrument / 状态 | 主承诺 | reference_type | verification_mode | repeat | 未达标后果 | 受益人 |
|---|---|---|---|---|---|---|---|
| elpaso | Ch.380 + Ch.312（已签署） | 50 个 Full-Time Jobs，工资 ≥ El Paso MSA 中位工资 | fixed | scheduled_report（312 另有年度 self-certification） | unclear | 41–49 个：每缺 1 个减 8 个百分点；≤40：当年全无 | 未指定；远程岗位须为 Regional Residents |
| pima_blue | Acquisition Agreement 17.6（已成交）；MOA（县未签） | 75 FTE，平均基本工资 ≥ $75,000，维持 2 年 | fixed | self_certification（半年一次，2 年） | yes | 每缺 1 个 $12,500，单期上限 $250,000，总上限 $1M；Parcel 2 回购权 | 未指定 |
| cedar_qts_full | A&R DA（2025-12-02 通过） | 每个完工 Phase ≥ 15 FTE（工资 ≥ IEDA laborshed 门槛） | fixed | self_certification（年度） | yes | 当年该 Phase 的下一笔 grant 和 rebate 全部取消 | 未指定 |
| cedar_google | DA（2024） | FTE 数量 = HQJ Contract 要求（数字不在 sources 中） | ordinance | self_certification（年度） | yes | 下一笔 rebate 全部取消；exemption 可终止 | 未指定 |
| stlouis | 未来 CBA 的 term sheet | 25 / 50 / 100 个 median-wage Jobs，20 年 | fixed | unclear | unclear | 每缺 1 个 $2,000 LD | 入门岗位优先给市民（First-Source） |
| warrenton | Ch.100 plan（Bond documents 不在 sources） | 每 Phase 35 个新岗位，平均工资 ≥ $100,000 | fixed | unclear | unclear | additional PILOTs（公式不明） | 未指定 |
| lancaster | CBA 公开草案 | Local Hiring Plan，含本地居民招聘百分比目标（未给数值） | ratio | none | no | 只有一般违约条款 | 本地居民（6.2.1 另提 minorities and women） |
| desoto | DA（已批准，删节版） | 以商业上合理的努力使用本地劳动力 | qualitative | complaint_or_request | unclear | 一般违约条款 | 本地劳动力 |
| deforest | Pre-annexation 草案（已撤回） | 执行与 Building Trades Council 的协议 | qualitative | none | no | 一般违约条款 | 建筑行业工人 |
| frederick | DRRA 提案（已被否决） | $14.5M 建 Workforce Development Training Center | fixed（$） | none | no | 一般违约条款 | 未指定 |
| stlouis_ord（边缘） | 2017 TIF 条例 + RDA，早于数据中心 | 遵守 EO #28 / Ordinance 69427；First Source 善意努力 | ordinance | independent_audit_or_inspection（SLDC） | unclear | 无 jobs 专属后果 | 少数族裔、女性；市民 |

## 3. 计数

**纳入口径**

- 有 jobs 实质条款的项目共 **10 个**：elpaso、pima_blue、cedar_qts_full、cedar_google、stlouis、warrenton、lancaster、desoto、deforest、frederick。
- stlouis_ord 单列为边缘项目，不计入下面的项目层面计数。它是 2017 年 Armory TIF 条例，早于数据中心，registry 也注明 "not a data-center CBA"。
- 10 个项目中有明确数量目标（人数或工资）的是 6 个：elpaso、pima_blue、cedar_qts_full、cedar_google（数量在外部合同中）、stlouis、warrenton。frederick 的数量是培训资金，不是人数。

**项目层面 reference_type（10 个项目）**

| reference_type | 项目数 | 项目 |
|---|---|---|
| fixed | 6 | elpaso, pima_blue, cedar_qts_full, stlouis, warrenton, frederick（$） |
| ratio | 1 | lancaster（百分比目标未定） |
| ordinance | 1 | cedar_google（HQJ Contract） |
| qualitative | 2 | desoto, deforest |
| baseline_relative / intensity / process_only | 0 | 只出现在定义或附属行，见行级计数 |

工资标准方面：elpaso（El Paso MSA 中位工资）、cedar_qts_full 和 cedar_google（IEDA laborshed 工资）、stlouis（"median-wage"）是 baseline_relative；pima_blue（$75,000）和 warrenton（$100,000）是固定金额。

**项目层面 verification_mode（10 个项目）**

| verification_mode | 项目数 | 项目 |
|---|---|---|
| self_certification | 3 | pima_blue, cedar_qts_full, cedar_google |
| scheduled_report | 1 | elpaso |
| complaint_or_request | 1 | desoto |
| none | 3 | lancaster, deforest, frederick |
| unclear | 2 | stlouis, warrenton |
| independent_audit_or_inspection | 0 | — |

**reference_type × verification_mode（项目层面，10 个项目）**

| | scheduled_report | self_certification | complaint_or_request | none | unclear | 合计 |
|---|---|---|---|---|---|---|
| fixed | 1（elpaso） | 2（pima_blue, cedar_qts_full） | 0 | 1（frederick） | 2（stlouis, warrenton） | 6 |
| ratio | 0 | 0 | 0 | 1（lancaster） | 0 | 1 |
| ordinance | 0 | 1（cedar_google） | 0 | 0 | 0 | 1 |
| qualitative | 0 | 0 | 1（desoto） | 1（deforest） | 0 | 2 |
| 合计 | 1 | 3 | 1 | 3 | 2 | 10 |

**整个运营期内的重复核查（项目层面，10 个项目）**

- yes：3 个（pima_blue 半年一次但只持续 2 年；cedar_qts_full 和 cedar_google 年度，直到协议终止或 HQJ 维持期结束）。
- no：3 个（lancaster, deforest, frederick）。
- unclear：4 个（elpaso：380 只规定一份 Employment Report，6.3 却按 "any year" 测试，312 的年度证书是笼统合规声明；desoto：只在 City 要求时报告努力情况，另有不设目标的年度雇员人数报告；stlouis、warrenton：条款在未见文件中）。

**行级计数（44 行，含 stlouis_ord）**

| provision_type | 行数 |
|---|---|
| commitment | 20 |
| remedy | 11 |
| measurement_reporting | 8 |
| definition | 3 |
| other（recital / projection） | 2 |

| reference_type | 行数 |
|---|---|
| fixed | 19 |
| none（报告类行） | 8 |
| ordinance | 7 |
| baseline_relative | 3 |
| qualitative | 3 |
| intensity | 2 |
| ratio | 1 |
| process_only | 1 |

| verification_mode | 行数 |
|---|---|
| none | 14 |
| self_certification | 12 |
| unclear | 9 |
| scheduled_report | 6 |
| independent_audit_or_inspection | 2 |
| complaint_or_request | 1 |

repeat_over_life（行级）：yes 14，no 12，unclear 15，空白 3（定义行）。

**reference_type × verification_mode（行级，44 行）**

| | scheduled_report | self_certification | independent_audit | complaint_or_request | none | unclear | 合计 |
|---|---|---|---|---|---|---|---|
| fixed | 2 | 7 | 0 | 0 | 4 | 6 | 19 |
| none | 4 | 4 | 0 | 0 | 0 | 0 | 8 |
| ordinance | 0 | 1 | 1 | 0 | 2 | 3 | 7 |
| baseline_relative | 0 | 0 | 0 | 0 | 3 | 0 | 3 |
| qualitative | 0 | 0 | 0 | 1 | 2 | 0 | 3 |
| intensity | 0 | 0 | 1 | 0 | 1 | 0 | 2 |
| ratio | 0 | 0 | 0 | 0 | 1 | 0 | 1 |
| process_only | 0 | 0 | 0 | 0 | 1 | 0 | 1 |
| 合计 | 6 | 12 | 2 | 1 | 14 | 9 | 44 |

两个 intensity 行：stlouis 基金按 $30/sq ft 计（训练只是可用用途之一）；stlouis_ord 托管金为 TIF Notes 上限的 1.4%。没有任何项目按每 $ 激励或每 MW 规定岗位数。

**受益人依据**：明确以居住地界定受益人的只有 lancaster（local residents，未定义）、desoto（local labor，未定义）、stlouis（City residents，经 First-Source 条例）、stlouis_ord（First Source / SLATE）、elpaso（仅远程岗位须为 El Paso County 或 50 英里内居民）。没有任何条款涉及 veteran 或收入标准。以人口特征界定的只有 lancaster 6.2.1 的表述（minorities and women）和 St. Louis 的 M/WBE 条例引用。

## 4. 补救如何随缺口变化

与 jobs 缺口直接挂钩的 remedy 行共 10 行（另有 elpaso 6.6 只针对未交报告，延迟付款而非没收）。

| 类型 | 行 | 机制 |
|---|---|---|
| proportional（线性，有上限） | pima_blue 17.6.3 | 每缺 1 个岗位 $12,500；每 6 个月上限 $250,000（即缺 20 个时封顶）；总上限 $1,000,000；为 County 唯一救济 |
| proportional（线性，未写上限） | stlouis LD | 每缺 1 个 $2,000；term sheet 未说明是每年还是一次 |
| proportional with cliff | elpaso 380 6.3 | 41–49 个岗位时，80% 的 Property Tax Grant 每缺 1 个减 8 个百分点（45 个 → 40%）；≤40 个时当年为 0；之后达标可恢复；180 天 cure |
| proportional with cliff | elpaso 312 6.3 | 同上，作用于 80% 的市税减免 |
| all-or-nothing（逐年） | cedar_google 6.6 | 任何不合规 → 下一笔 rebate（75% 电力特许费）全部不付，"for any Data Center" |
| all-or-nothing（逐年） | cedar_qts_full 6.5 | 某 Phase 少于 15 FTE → 该 Phase 下一笔 grant（70% tax increment）不付；14 人与 0 人后果相同 |
| all-or-nothing（逐年） | cedar_qts_full 6.9 | 同上，作用于 rebate（75% 电力特许费） |
| all-or-nothing（终止） | cedar_google 6.3(a) | Conditions Precedent（含遵守 HQJ Contract 和 Article V）不再满足 → 经 notice and cure 后剩余 exemption 终止 |
| all-or-nothing（回购） | pima_blue 17.7.2 | 第 84 个月时 Parcel 2 无施工且未达成 New Positions → County 可按 $71,905.89/acre 回购 Parcel 2 |
| unclear | warrenton | "additional PILOTs as provided in the Bond documents"，公式不在 sources 中 |

按项目：proportional 类 3 个（pima_blue、stlouis、elpaso，其中 elpaso 为带断崖的比例）；all-or-nothing 类 2 个（cedar_google、cedar_qts_full），pima_blue 同时有一个 all-or-nothing 的土地回购；unclear 1 个（warrenton）。其余 4 个项目（lancaster、desoto、deforest、frederick）没有 jobs 专属补救，只能走一般违约条款（通知、cure、强制履行或损害赔偿）。

其他事实：

- 所有补救都是前瞻性的。没有任何条款要求返还已经得到的激励。El Paso 4.3 明文规定缺口 "will have no effect on" 承诺日之前已给付的 grant / abatement。
- elpaso、cedar_google、cedar_qts_full 的 jobs 目标都写成激励的条件而不是义务："Nothing in this Agreement shall be construed to require the Company to achieve the Employment Commitment"（elpaso 4.3）；cedar 两份协议写明 jobs 不达标 "shall not constitute an Event of Default"。
- 唯一的全额 clawback 在 El Paso 6.7：若公司被判故意雇佣无证工人，须在 120 天内返还全部 grant / abatement 并加 4% 单利。这是德州法定条件，不是岗位数量承诺，没有编入本表（见第 5 节）。

## 5. 有关键词但没有实质 jobs 条款的文件

| 文件 | 命中内容 | 不纳入的原因 |
|---|---|---|
| `hermantown.txt` | Recitals："create employment opportunities for residents"；"will employ a workforce of employees" | 只是 recital，没有数字和程序 |
| `beaverdam.txt` | Recital "will create jobs benefitting the residents" | 同上 |
| `piqua.txt` | Recital "will create jobs" | 同上；另为扫描副本 |
| `groton.txt` | Recital "employment growth"；Tax Cuts and Jobs Act 引用 | 误命中或 recital |
| `provo.txt` | 公众来信与申请人陈述（20–30 个长期岗位） | 不是协议条款；rezoning 被否决 |
| `fortmeade_commerce_letter.txt` | 州商务部信函质疑开发商 "more than 450 jobs" 的说法 | 是州政府评论，不是协议条款 |
| `liberty.txt` | "participation by the local community in the economic opportunities"；年度款项给 Liberty Institute for Science and Ethics 用于 AI 教育与研究 | 款项用途是教育研究机构，没有提及培训、招聘或岗位 |
| `deforest.txt` 5(R)、5(T)(7) | Workforce Housing 每年 $200,000；设施操作员接受 Salt Wise 培训 | 前者是住房资金，后者是环保操作培训 |
| `lancaster.txt` 5.1.2 | 给 first responders 的应急培训 | 不是就业或劳动力培训 |
| `lancaster.txt` 6.2.1、Recital K、§1.1 "workforce development and local job growth" | 期望或目的表述 | 6.2.1 已并入 6.2.1–6.2.2 行的 notes；Recital G 因有数字（150 人/Campus）单独记为 other |
| `lancaster.txt` 8.1.3 | 给 Lancaster County Community Foundation 的款项（每个 DC Building 两笔 $2,500,000）由委员会按 §1.1 的目的分配，§1.1 目的中包括 workforce development | 没有指定用于就业或培训的金额 |
| `desoto.txt` 7.1(c)、`cedar_google.txt` 5.1(d)、`cedar_qts_full` 5.1(d)、`stlouis_termsheet` 非歧视部分、`stlouis_final` 7.21 | 雇佣中不得歧视 | 一般性法律合规，没有数量、程序或受益人设定 |
| `cedar_google.txt` / `cedar_qts_full` 5.1(f)–(g) | 只使用有失业保险和工伤保险的工人 | 保险合规，不计入 |
| `elpaso_380/312` 4.5 | 以商业上合理的努力把部分建设费用花在 El Paso 公司和 M/WBE 公司 | 是采购而非雇佣；且明文 "shall not be considered a default" |
| `elpaso_380/312` 6.7 | 不得故意雇佣无证工人；违反则全额返还激励 + 4% 利息 | 法定移民合规条件（Tex. Gov't Code ch. 2264），不是岗位承诺 |
| `stlouis_final.txt` 7.2、7.22(b)、Exhibits G/H | MBE/WBE 分包名单、使用率报告；目标 25% MBE、5% WBE | 针对企业的合同份额，不是雇佣；7.22(a) 的条例遵守义务已编入 |
| `stlouis_final.txt` Exhibit I | TIF 报告表含 payroll tax | 是税收报告，不是就业报告 |
| `cedar_google.txt` 5.6、`cedar_qts_full` 5.5 | RISE 基金可能要求报告新增或保留岗位 | 条件性的外部报告，没有独立义务 |
| `sources/pima/camemo_land_sale_proceeds_2026-02-27/03-18.txt` | 县把卖地收入中的 $1,000,000 用于 Workforce Development | 是县自己的支出，不是开发商承诺 |
| `sources/pima/slides_2025-06-16.txt`、Acquisition Agreement 的 BOSAIR 摘要页 | 75 jobs / $75,000、180 jobs / $64,000 的摘要 | 摘要，已按协议正文 17.6 编码 |
| `x8.txt` | — | 学术论文，不是协议 |

以下文件 0 命中或只有样板用语（indemnity、prevailing party、employees of the City 等）：cedar_qts_resolution（只有决议摘要中的 "employment thresholds"，已在 existing dataset 中）、dekalb_vector、elpaso_road、festus、festus_2、festus_combined、frye、loudoun_crossmill、middlesex_cba、port_washington、stlouis_cup、wallingford、fortmeade_agenda_mar10，以及 pima 的 ACC 文件。`festus_fas.txt` 只有空页标记。

## 6. existing dataset 与原文的差异

| stmt_id | 差异 |
|---|---|
| （未编码）pima_blue Acquisition Agreement 17.6.1–17.6.3、17.7.2 | 75 FTE / $75,000、半年度 Employment Certificates、每缺 1 岗 $12,500 的线性赔偿及上限、Parcel 2 回购权都没有 stmt_id。existing dataset 的 pima_blue 只编了 MOA |
| （未编码）cedar_qts_full | 15 FTE/Phase、年度认证（含工资）、6.5/6.9 逐年取消付款均未编码。cedar_qts-006/-008 只有决议中的 "employment thresholds" 一词 |
| （未编码）lancaster Recital G；pima_blue 2(a)(iii)–(iv) | 150 人/Campus 的期望和 180 个岗位的预测没有单独 stmt_id（pima_blue-006 只编了引导句） |
| （未编码）stlouis_ord 2.1(iii) | 开发商出资 $65,674 给 SLDC 用于 workforce monitoring，未编码 |
| elpaso-051、elpaso-271 | t_frequency 记为 annual；协议只规定一份 Employment Report（4.4.2）。312 另有年度合规证书（elpaso-292/-293），但内容是笼统合规声明 |
| elpaso-056 | 标为 OCR 乱码。重新 OCR 380 第 12 页后可读："Failure to meet the Employment Commitment will have no effect on Property Tax Grants already provided prior to the Employment Commitment Date, if any." |
| elpaso-123 | 标为 OCR 截断。重新 OCR 380 第 21 页："Company will still be eligible in future years to receive Property Tax Grants if Company meets the Employment Commitment in future years." |
| elpaso-001 | 380 txt 丢了 $16.43 下限那一行，existing 的 elpaso-231（312）有该数字。重新 OCR 380 第 3 页确认 380 也有同样下限 |
| elpaso（312 各行） | 页码按 `elpaso_combined.txt` 连续编号（如 4.3 记为 63），本表按 `elpaso_312.txt`（第 10 页）。不是错误，只是页码基准不同 |
| cedar_google-038 | t_frequency 记为 annual；5.2(a) 的 HQJP 报告频率由州项目决定，协议未写 |
| cedar_google-039 | verification 记为 none_stated；同一 FTE 数受 5.3 年度高管认证约束 |
| lancaster-220 | verification 记为 city_inspection；11.1.1 只写 "shall submit to the City"，Local Hiring Plan 没有审批或检查标准 |
| warrenton-006 | aim 写成确定义务；原文是 "The Company intends to create and maintain"，约束性条款在 Bond documents 中 |
| warrenton-007、stlouis-005 | t_frequency 记为 annual；原文没有写测量频率 |
| deforest-090 | verification 记为 self_report；5(X) 没有任何报告或核查要求 |

## 7. 未决问题

1. **草案与签署版本**
   - lancaster 是公开草案；frederick 是被否决的提案；deforest 是已撤回的草案，而且第 5 节只是未来 Development Agreement 应包含的条款。
   - pima_blue 的 MOA 县一方未签；Acquisition Agreement 已于 2025-12 成交，Buyer 权利义务转让给关联方 Bobcat B1 LLC（CA memo 2025-12-24）。
   - stlouis 是未来 CBA 的条款摘要。registry 记载 2026-09-15 批准的最终 community benefit plan 不在 sources 中，因此 25/50/100 岗位、$2,000 LD 的测量方式、频率和上限都无法核实。
   - cedar_google 是公开版本，签署副本未核实。
2. **数量或公式在 sources 之外**
   - cedar_google：FTE 数量、FTE 定义和 Qualifying Wage Threshold 都在 HQJ Contract（City、Google 关联方、IEDA 三方合同）中，不在 sources。
   - warrenton：Jobs Requirement 的具体条款和 additional PILOTs 的公式在 Bond documents 中，不在 sources。
   - cedar_qts_full 与 cedar_google 的工资门槛依 IEDA laborshed 数据；El Paso 依 BLS OEWS；St. Louis 的 "median-wage" 未说明口径。
   - St. Louis 的 First-Source 条例、M/WBE / workforce / prevailing wage 条例，Ordinance 69427（EO #46），Ordinance 60275（First Source Jobs Policy）都不在 sources 中。
3. **El Paso 的测量频率**：6.3 写 "In any year after the Employment Commitment Date"，但 380 协议只规定一份 Employment Report，之后每年如何得知岗位数没有写。312 协议的年度合规证书只要求笼统声明 "all other terms and conditions ... complied with"。
4. **El Paso "8%" 的含义**：条款写 "reduced by eight percent (8%)"，但文中示例（45 个岗位 → 从 80% 降到 40%）表明是 80% 税率上的 8 个百分点，而非 grant 金额的 8%。本表按示例理解。
5. **Pima 17.6 的细节**
   - 赔偿公式只按缺少的岗位数计算，平均工资不达 $75,000 时如何赔偿没有写。
   - 报告从开发商自己宣布达标（New Positions Satisfaction Date）后才开始；84 个月期限到期时若从未宣布，只能依 17.6.3 的 notice 程序或 17.7.2 处理。
   - 17.7.2 回购权与 17.6.3 "sole and exclusive remedies" 是否冲突，原文未说明。
   - 成交时 9.6.5 分割地块的条件被放弃、改用单一法律描述，17.7.2 所指的 "Parcel 2" 是否仍可单独回购，不清楚。
   - Acquisition Agreement 是 OCR 文本（"|f" 等错字），17.7.2 的 "(i)" 标记丢失，数字已与上下文核对，但未对照 PDF 原图。
6. **文本质量**
   - `cedar_qts_full` 只能靠 OCR（scratchpad），引文对照 OCR 文本校验。
   - `elpaso_380.txt`、`elpaso_312.txt` 有整行丢失，重新 OCR 的内容只用于 notes 和第 6 节，没有写入 sources。
   - `stlouis_termsheet.txt` 一词一行，含连字字符（ﬁ）。
7. **St. Louis 两个 project_id 的关系**：stlouis（2026 term sheet）与 stlouis_ord（2017 TIF RDA）位于同一 Armory 场地，但后者早于数据中心项目，本表单列为边缘项目。
