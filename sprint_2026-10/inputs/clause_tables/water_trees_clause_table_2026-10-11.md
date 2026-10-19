# 数据中心协议中的 water 与 trees/vegetation 条款核对表（2026-10-11）

配套数据文件：`notes/water_trees_clause_table_2026-10-11.csv`（89 行：water 62 行、trees 27 行；涉及 15 个项目）。每一行的编码都对照原文逐段核读，没有直接沿用 `dataset/clauses_v1.1.csv` 或 `notes/noise_water_reforestation_clauses.xlsx` 的编码；这两个文件只用于定位条款和记录差异。

## 1. 来源与方法

**检查的文件**

- `sources/pdftext/*.txt` 全部 36 个文件，以及 `sources/Lancaster-CBA-Draft.txt`。
- `sources/pima/*.txt`（17 个）和 `sources/pima/acc/*.txt`（13 个 ACC 文件）。
- 项目名称、instrument 和文件状态取自 `dataset/projects_registry_v1.csv`。`wallingford` 不在 registry 中，相关字段直接按原文填写。
- 补充处理（输出只放在 scratchpad，没有改动 `sources/` 或 `dataset/`）：
  - `cedar_qts_full.txt` 每页为空。对 `sources/cedar_qts_full.pdf`（73 页）做了 tesseract OCR。命中只有 Public Improvements 中的 water main / sanitary sewer（由 City 建设）和给 City 的管线地役权，没有 water 或 vegetation 的履约承诺。
  - `stlouis_cup.txt`、`stlouis_termsheet.txt` 是一词一行的文本，用 `pdftotext -layout` 还原表格后阅读；CSV 中的 quote 仍对照原始 txt 校验。

**检索词**（不区分大小写）

- water：water（含 wastewater、stormwater、storm water、rainwater、gray/grey water）、runoff、cooling、aquifer、well(s)、groundwater、potable、reclaim(ed)、gallon、WUE。
- trees/vegetation：tree(s)、landscap*、reforest*、buffer、vegetat*、planting、shrub、caliper、canopy、arborist、berm；补充检索 forest、woodland、green space、open space、screening、wetland、riparian、habitat、native plant/species、erosion。
- 注意：不加词界的 `tree` 会命中 "Street"，因此统一使用 `\btrees?\b`。

**核对方式**

- 对每一处命中，都读了所在条款的完整段落，并查了交叉引用的条款（default、cure、term、bond、exhibit 等）。
- 页码取 `=====PAGE n=====` 标记所示的物理页。一行对应多个条款时，page 写 quote 所在页，并在括号中注明其他页。
- CSV 中的 89 条 `quote` 全部用脚本校验过：去掉页标记、合并空白、把"连字符+空白"合并后，必须能在 `file` 列所列源文件中逐字找到。结果为 89/89 通过；最长的 quote 为 41 词。
- Lancaster 的 11 条 quote 同时在 `sources/Lancaster-CBA-Draft.txt` 中逐条找到，说明两份文件的相关文字相同。
- `existing_dataset_stmt_id` 是用正则检索 `clauses_v1.1.csv` 的 statement_text 后人工匹配的。

**编码约定**

- 每个"项目 × 不同条款"占一行。同一条款中的多个句子合为一行，只有在承诺对象、核查方式或救济明显不同时才拆分。
- `commitment_class` 的取值说明：
  - `harm_limiting`：开发方为限制对他人的影响而作的承诺，是本表的核心口径。
  - `resource_allocation`：容量分配或费用分摊。
  - `public_side_obligation`：City/County 一方的义务，例如供水保证、短缺时的优先级、费率上限。
  - `incentive`：以奖励换取的表现（只有 Cedar Rapids 的灰水 credit）。
- 后三类之所以保留，是为了记录 `limits_on_public_side`，统计时与 `harm_limiting` 分开。
- `reference_type`：
  - "比法定要求更严"的数值（例如 Loudoun V.B 的"达到法定磷削减量的 80%"）记为 `ordinance`，在 reference_basis 中写明。
  - 按场地面积比例设定的要求记为 `intensity`。
  - 替换比例记为 `ratio`。
- `repeat_over_life`：只有在运营期内有周期性报告、持续计量或长期检查权时才记为 yes。只在许可或施工阶段核查一次的记为 no。原文没有写的记为 unclear。
- 原文不能确定的地方一律写 unclear 或 not stated，不做推测。

**重复文件**

| 文件 | 重复关系 | 处理 |
|---|---|---|
| `Lancaster-CBA-Draft.txt` | 与 `pdftext/lancaster.txt` 的相关文字相同（已逐条校验） | 以后者计页码 |
| `festus_combined.txt` | 包含 `festus.txt` 的相同段落 | 只按 `festus.txt` 记录 |
| `elpaso_combined.txt` | 与 `elpaso_312` / `elpaso_380` / `elpaso_road` 的命中行逐行相同，没有独有内容 | 不单独记录 |
| `stlouis_combined.txt` | termsheet + cup 的合并文件 | 分别按 `stlouis_cup.txt` 和 `stlouis_termsheet.txt` 记录 |
| `sources/pima/moa_CT2500000087.txt`、`camemo_binding_moa.txt`、`moa_agenda_item.txt` | 与 `pdftext/pima.txt` 的 MOA 第 1 节文字相同 | 只按 `pdftext/pima.txt` 记录 |

## 2. 项目汇总

### 2.1 Water

有 water 实质条款的项目共 **11 个**：

- 其中 9 个有 `harm_limiting` 条款：lancaster、loudoun_crossmill、deforest、festus、frederick、frye、hermantown、stlouis、pima_blue。
- 另 2 个只有容量分配、激励或公共方义务条款：cedar_google、desoto。

| project | instrument / 状态 | 主要 harm_limiting 条款 | reference_type | verification | repeat over life | 受保护对象（原文） |
|---|---|---|---|---|---|---|
| lancaster | CBA（公开草案） | 市政用水 ≤20,000 gpd/园区（3.4）；废水不超容量函（3.5）；闭环冷却、少用市政水、不加化学品（4.5.1）；雨水/灰水回用（4.6.1）；防止径流流向周边街道（4.6.2） | fixed, ordinance, technology_spec, qualitative | 全部 none：CBA 中没有任何计量、报告或审计条款 | no | 只有 4.6.2 写明"surrounding streets"，其余未写 |
| loudoun_crossmill | Rezoning proffers（已批准） | 冷却技术 V.A.a；低流量器具 V.A.b；LID 雨洪 V.B（≥80% 磷削减在场内完成，峰值流量 ×0.8）；不得直排 Sycolin Creek V.C；封堵既有井 V.G；接入公共供水 VIII.A | technology_spec, fixed, ordinance | approval_at_permit_only（每次 site plan 审批前提交合规资料） | no | Sycolin Creek（named_area）；其余未写 |
| deforest | Pre-annexation 草案（已撤回） | ≥40 英亩湿地 2(B)；费率稳定付款 5(C)；污水监测站 5(G)；1/4 英里内私井保护 5(H)；含"私人供水污染"的住宅收购保证 5(I)；闭环、无蒸发、不用村供水的冷却 5(T)(3)；可要求用水量 deed restriction；同意披露用水信息；禁止新建私井 5(T)(4)；净正入渗 5(T)(7)；灰水灌溉 | baseline_relative ×3, fixed ×2, technology_spec ×2, qualitative ×2, none ×2 | 混合：approval 3、none 3、unclear 2、inspection 2、complaint 1 | 3 yes（费率年付、监测站常设准入、披露同意）；2 unclear | 1/4 英里内私井户（distance）；I-39-90-94 以西 1/4 英里内住宅；公用事业费率缴纳人 |
| festus | Infrastructure & funding agreement（已批准） | 只向 City 购水、禁私井（允许公共井）I.F.1(ii)；Water Infrastructure Plan 设定最大 gpd I.F.3；"advanced cooling"并"不得不合理影响 City 供水"，由 City 工程顾问认定 I.F.6 | qualitative ×2, fixed | none ×2；independent ×1（City 工程顾问） | no / unclear | City's water supply |
| frederick | DRRA 提案（已被否决） | 再生水系统运行后，饮用水配额 1.5→0.3 MGD（3.2.B.2；6.3.B） | fixed | none | no | 未写明 |
| frye | Development agreement（已批准） | 永久禁止 Water-Based（蒸发式）冷却，扩建 CO 前必须拆除（2.1） | technology_spec | approval（CO）+ City 检查权（2.2） | yes（检查权持续整个永久期限，频率未定） | 未写明（recital：减少场内用水） |
| hermantown | Development agreement（公开草案） | 湿地限制声明（2.4(b)；Exh. J）；遵守雨洪规定并维护（3.6）；替代水源须与 City 系统隔离（4.17） | ordinance ×2, qualitative | inspection（SWCD）/ approval / none | 1 yes（SWCD 准入权） | 地块内湿地；City 供水系统 |
| stlouis | CUP 条件摘要 + 未来 CBA term sheet | 闭环 + 风冷 chiller；建筑许可前与 Water Division 签约，出资做水力模型并纠正对现有用户的不利影响；遵守 MSD 排放标准；term sheet：每年报告用水量（可公开） | technology_spec, baseline_relative, ordinance, none, qualitative | unclear 2、approval 2、scheduled_report 1 | 1 yes（年度报告）；3 unclear | existing customers（现有用水户） |
| pima_blue | Binding MOA（县未签字） | 风冷闭环、不用于工业冷却的用水；生活用水来自 ADWR 认可水源；满足县 PIWMP | technology_spec, ordinance | none / approval | no | 未写明 |
| cedar_google | Development agreement | （非 harm_limiting）灰水排放 credit 条件 6.8；每月报告；City 承诺容量 7.3–7.4(a)；第 3 年 Utilization Lookback 7.4(b)；扩容按比例分摊 7.5；计量 7.7 | fixed, baseline_relative, ratio, none | scheduled_report / independent（City 计量） | yes（月报、计量、每个新 DC 的 lookback） | City / 附近工业用户（灰水） |
| desoto | DA（IRB/PILOT），Exhibit H（已批准，部分涂黑） | （非 harm_limiting）Developer 资助全部水务设施；City 保证容量；短缺时项目优先；4 小时抢修；费率上限；Connection Fee | fixed, baseline_relative, ratio, qualitative, ordinance | 多为 none | — | 主要是 Developer；H.B(1) 提到"Additional City Water Demand" |

### 2.2 Trees / vegetation

有实质条款的项目共 **8 个**：lancaster、loudoun_crossmill、deforest、dekalb_vector、festus、frederick、stlouis、wallingford。另有 port_washington 为边缘项目（2004 年 BP 分区标准是否适用于数据中心不明），不计入下面的交叉表。

| project | 主要条款 | reference_type | verification | repeat over life | 受保护对象 |
|---|---|---|---|---|---|
| lancaster | Landscape Plan，在临街和邻接住宅/公园的边界设 ≥100 ft buffer yard，其他边界 ≥50 ft（4.1.2）；尽量用植被（4.1.3）；灌溉、土壤和养护计划，berm ≤3:1（4.1.4）；本地植物（4.6.2）；施工后恢复植被（4.6.3）；提交时限（11.2） | fixed, qualitative ×4, none | approval_at_permit_only（City 认可 Landscape Plan）×5；none ×1 | no（Landscape Plan 无更新要求，不同于 Lighting Plan 的 5 年年度更新） | 邻接的住宅/公园用地或分区（以 Effective Date 为准）；临街面 |
| loudoun_crossmill | 用 20 ft Type 3 道路缓冲带替代 15 ft Type 2（III.D）；100% 本地物种（V.D）；保留 TCA 内 ≥80% 现有树冠（V.E）；TCA 受损树 2:1 替换；Tree Conservation Easement；入侵种防治 3 年；9 株 specimen trees 的 CRZ 扩大到 1.5×DBH，受损按 4:1 替换（V.F）；RSCR 扰动按 1:1 面积补植（V.H）；造林计划，CO 后 5 年每年提交监测报告并补植（V.M） | fixed ×3, ratio ×3, ordinance ×2, baseline_relative, intensity, qualitative | approval ×6, inspection ×2（arborist/Urban Forester 判定受损）, self_certification ×1, scheduled_report ×1, none ×1 | 2 yes（入侵种 3 年、监测 5 年）；1 unclear（RSCR 按 FSM 维护） | TCA、specimen trees、RSCR、Reforestation Area、Sycolin Road 沿线（named_area） |
| deforest | 利用并恢复自然系统、植被与廊道（5(T)(7)） | qualitative | approval（site plan） | no | 野生动物廊道（未具名） |
| dekalb_vector | 按生效日的 UDO 绿化，"不得减少种植量或地表覆盖面积"（Exh. C item 7）；尽力遮挡来自公共道路和现有住宅的视线，可用 landscaped berms（item 10） | ordinance, qualitative | approval（City Manager） | no | 相邻公共道路、现有住宅（相邻工业用地除外） |
| festus | Ridge Area 不开发、不清表，允许的工程不得永久改变其"vegetative character"（I.D） | qualitative | approval（final site plan） | no | Ridge Area（Exhibit B） |
| frederick | 周边绿化护坡和步道，约 $10M（4.5.H）；约 433 英亩永久保护地役权（3.2.B.7；4.6.B） | fixed ×2 | approval / none | no | Tuscarora Stream Valley（named_area） |
| stlouis | 非建筑用地中 ≥30% 为绿化或透水面；设备用不透光围栏和绿化遮挡 | intensity | unclear（摘要未写） | unclear | 未写明 |
| wallingford | 面向住宅或距住宅地界 100 ft 内的建筑，用常绿树、绿篱等全年遮挡（27.A.2） | qualitative | none | no | 面向的住宅、100 ft 内的住宅（distance; adjacency） |
| port_washington（边缘） | 与住宅分区相邻的 30 ft 缓冲带，每 100 延英尺 ≥120 points；取得 occupancy permit 后 1 年内完成绿化 | intensity, ordinance | unclear | no | 相邻住宅分区 |

## 3. 计数

### 3.1 Water：`harm_limiting` 行（38 行，9 个项目）

| reference_type | 行数 | 项目 |
|---|---|---|
| fixed | 6 | deforest, festus, frederick, lancaster, loudoun_crossmill |
| baseline_relative | 4 | deforest, stlouis |
| intensity | 0 | — |
| ratio | 0 | — |
| technology_spec | 9 | deforest, frye, lancaster, loudoun_crossmill, pima_blue, stlouis |
| ordinance | 7 | hermantown, lancaster, loudoun_crossmill, pima_blue, stlouis |
| qualitative | 8 | deforest, festus, hermantown, lancaster, stlouis |
| none | 4 | deforest, loudoun_crossmill, stlouis（均为测量/报告行） |

| verification_mode | 行数 | 项目 |
|---|---|---|
| scheduled_report | 1 | stlouis（term sheet 年度用水报告） |
| independent_audit_or_inspection | 5 | deforest, festus, frye, hermantown |
| complaint_or_request | 1 | deforest（5(I) 收购主张） |
| self_certification | 0 | — |
| approval_at_permit_only | 14 | deforest, frye, hermantown, loudoun_crossmill, pima_blue, stlouis |
| none | 13 | deforest, festus, frederick, hermantown, lancaster, pima_blue |
| unclear | 4 | deforest, stlouis |

| repeat_over_life | 行数 | 项目 |
|---|---|---|
| yes | 7 | deforest（3）, frye（2）, hermantown（1）, stlouis（1） |
| no | 25 | deforest, festus, frederick, hermantown, lancaster, loudoun_crossmill, pima_blue, stlouis |
| unclear | 6 | deforest, festus, stlouis |

**reference_type × verification_mode（water，harm_limiting，38 行）**

| | scheduled_report | independent | complaint | self_cert | approval_at_permit | none | unclear | 合计 |
|---|---|---|---|---|---|---|---|---|
| fixed | 0 | 0 | 0 | 0 | 2 | 4 | 0 | 6 |
| baseline_relative | 0 | 0 | 1 | 0 | 1 | 0 | 2 | 4 |
| technology_spec | 0 | 1 | 0 | 0 | 4 | 3 | 1 | 9 |
| ordinance | 0 | 1 | 0 | 0 | 4 | 1 | 1 | 7 |
| qualitative | 0 | 1 | 0 | 0 | 2 | 5 | 0 | 8 |
| none | 1 | 2 | 0 | 0 | 1 | 0 | 0 | 4 |
| 合计 | 1 | 5 | 1 | 0 | 14 | 13 | 4 | 38 |

### 3.2 Water：非 harm_limiting 行（24 行，6 个项目：cedar_google, desoto, festus, frederick, hermantown, loudoun_crossmill）

- commitment_class：
  - resource_allocation 12 行
  - public_side_obligation 10 行（desoto 6、frederick 2、festus 1、hermantown 1）
  - incentive 2 行（cedar_google）
- reference_type：fixed 9、ordinance 4、baseline_relative 3、qualitative 3、none 3、ratio 2。
- verification_mode：none 16、scheduled_report 4、independent 1、complaint 1、self_certification 1、approval 1。
- repeat_over_life：yes 6（cedar_google 4、desoto 2）、no 18。

| | scheduled_report | independent | complaint | self_cert | approval_at_permit | none | 合计 |
|---|---|---|---|---|---|---|---|
| fixed | 2 | 0 | 1 | 0 | 0 | 6 | 9 |
| baseline_relative | 1 | 0 | 0 | 1 | 0 | 1 | 3 |
| ratio | 0 | 0 | 0 | 0 | 0 | 2 | 2 |
| ordinance | 0 | 0 | 0 | 0 | 1 | 3 | 4 |
| qualitative | 0 | 0 | 0 | 0 | 0 | 3 | 3 |
| none | 1 | 1 | 0 | 0 | 0 | 1 | 3 |
| 合计 | 4 | 1 | 1 | 1 | 1 | 16 | 24 |

### 3.3 Trees（25 行，8 个项目；不含 port_washington 的 2 行）

全部行的 commitment_class 都是 harm_limiting。

| reference_type | 行数 | 项目 |
|---|---|---|
| fixed | 6 | frederick, lancaster, loudoun_crossmill |
| baseline_relative | 1 | loudoun_crossmill（TCA 现有树冠的 80%） |
| intensity | 2 | loudoun_crossmill（CRZ 1.5×DBH）, stlouis（30% 非建筑用地） |
| ratio | 3 | loudoun_crossmill（2:1、4:1、1:1 面积） |
| technology_spec | 0 | — |
| ordinance | 3 | dekalb_vector, loudoun_crossmill |
| qualitative | 9 | deforest, dekalb_vector, festus, lancaster, loudoun_crossmill, wallingford |
| none | 1 | lancaster（提交时限行） |

| verification_mode | 行数 | 项目 |
|---|---|---|
| scheduled_report | 1 | loudoun_crossmill（V.M 年度监测报告） |
| independent_audit_or_inspection | 2 | loudoun_crossmill（arborist/Urban Forester 判定受损） |
| complaint_or_request | 0 | — |
| self_certification | 1 | loudoun_crossmill（入侵种防治完成证明） |
| approval_at_permit_only | 16 | deforest, dekalb_vector, festus, frederick, lancaster, loudoun_crossmill |
| none | 4 | frederick, lancaster, loudoun_crossmill, wallingford |
| unclear | 1 | stlouis |

| repeat_over_life | 行数 | 项目 |
|---|---|---|
| yes | 2 | loudoun_crossmill（入侵种 3 年；造林监测 5 年） |
| no | 21 | deforest, dekalb_vector, festus, frederick, lancaster, loudoun_crossmill, wallingford |
| unclear | 2 | loudoun_crossmill（RSCR 按 FSM 维护）, stlouis |

**reference_type × verification_mode（trees，25 行）**

| | scheduled_report | independent | complaint | self_cert | approval_at_permit | none | unclear | 合计 |
|---|---|---|---|---|---|---|---|---|
| fixed | 0 | 0 | 0 | 1 | 4 | 1 | 0 | 6 |
| baseline_relative | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| intensity | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 2 |
| ratio | 0 | 2 | 0 | 0 | 1 | 0 | 0 | 3 |
| ordinance | 1 | 0 | 0 | 0 | 2 | 0 | 0 | 3 |
| qualitative | 0 | 0 | 0 | 0 | 6 | 3 | 0 | 9 |
| none | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| 合计 | 1 | 2 | 0 | 1 | 16 | 4 | 1 | 25 |

port_washington 的 2 行：intensity × unclear 1 行，ordinance × unclear 1 行，repeat 均为 no。

### 3.4 若干事实性计数

- **Water 中没有任何 `intensity` 型标准**：没有 WUE，也没有"每 MW 用水量"的限值。
- **定量的用水上限只有 2 处**：
  - Lancaster 3.4：20,000 gpd，没有计量或报告条款配套。
  - Frederick 6.3.B：饮用水 0.3 MGD，以再生水系统建成为条件；该提案已被否决。
- Festus I.F.3 只约定将来在 Water Infrastructure Plan 中写入最大 gpd，计划本身不在 sources 中。
- **运营期内开发方向公共方报告用水的条款只有 2 处**：
  - St. Louis term sheet：年度报告，"may be made public"。
  - Cedar Rapids 6.8(b)：每月报告排放量，用于计费和 credit。
- DeForest 5(T)(3) 只是同意 Village 披露用水信息，不是报告义务。
- 其余条款要么只在 site plan 或 CO 时审查一次，要么根本没有核查条款。
- **Trees 中只有 Loudoun 有施工后的存活或维护监测**（5 年年报、入侵种 3 年）。Lancaster 4.1.4 只要求"maintenance plan"，没有监测期、存活标准或补植义务。

## 4. 有关键词命中但没有实质条款的文件

| 文件 | 命中内容 | 不纳入的原因 |
|---|---|---|
| `beaverdam.txt` | Data Center 定义中的 cooling systems；7(d) geothermal cooling 选项；7(i) 水管地役权；Exhibit E/F 水管分期；另有 Water and Sewer Agreement | 水务服务条款在单独的 Water and Sewer Agreement 中，不在 sources；open space 只是 Tax-Exempt Covenant 的例外 |
| `piqua.txt` | 多处提到 Water and Wastewater Agreement（Tier I、Notice to Proceed）；V.7 每年沟通水系统规划 | 实质水务条款在单独的 Water and Wastewater Agreement 中，不在 sources；年度沟通没有承诺内容 |
| `elpaso_312/380/road/combined.txt` | Water and Wastewater Agreement（与 EPWater）；impact fees；道路的 landscaped medians/parkways | 水务协议不在 sources；道路绿化属于公共道路设计，不是对他人影响的承诺 |
| `dekalb_vector.txt` 正文 | KWRD Waste Water Agreement；geothermal cooling 选项；6.3 水、污水、道路改善（有 performance security） | 污水协议不在 sources；6.3 是基础设施建设和担保，没有用水承诺。绿化条款已在 Exh. C 中编码 |
| `cedar_qts_full`（OCR）、`cedar_qts_resolution.txt` | water main / sanitary sewer 作为 City 建设的 Public Improvements；管线地役权 | 公共设施建设，没有用水或植被承诺；resolution 无命中 |
| `cedar_google.txt` | Data Center 项目描述中的 "landscaping" | 只是描述 |
| `desoto.txt` | 5.x 中 City 员工"建议" Planning Commission 对新规划住宅设 100' setback；`tree` 的命中都来自 "Street" | 不是绿化义务，而且是对未来住宅开发的建议 |
| `port_washington.txt` DA 正文 | II.K 动土前须签 stormwater management agreement；Public Improvements（City 的供水与污水升级）；Minor Alterations 定义中的 landscaping plans | II.K 是前置程序，没有承诺内容（不同于 Loudoun V.B）；Public Improvements 属于费用分摊（见第 5 节） |
| `hermantown.txt` | Exhibit（特别用途许可申请表）询问植被如何保留；3.3(b) 为 landscaping 提供地役权；4.19 将来的工业用水需求 | 申请表格不是义务；4.19 只约定将来另行协商 |
| `provo.txt` | Planning Commission 报告：申请人"proffered"每年 4,380,000 加仑的用水上限，"would be part of a development agreement" | 只是报告中的陈述，不是协议条款。registry 显示 rezoning 被否决 |
| `fortmeade_commerce_letter.txt` | 州商务部来函：SWFWMD consumptive use permit；最低需求 50,000 gpd | 是政府信函，不是协议 |
| `groton.txt` | 州法摘要："water conservation systems"属于免税设备 | 是法规说明，不是项目条款 |
| `stlouis_final.txt` | 2017 TIF 再开发计划中的 sewer/water 基础设施与道路红线内绿化（可报销费用） | 文件是 TIF 条例和再开发协议，不是数据中心承诺 |
| `liberty.txt` | 无相关条款（只有 "Site" 等误命中） | — |
| `sources/pima/acquisition_agreement_CT2500000038.txt` | 6.4 卖方（County）把井和水权转让给买方；10.2 卖方在交割前不得移除植被 | 是土地买卖中卖方的陈述和交割义务，不约束运营 |
| `sources/pima/` 其余 memos、`acc/*`、moratorium、zoning、BOH | 用水关切；改为风冷；"heavy water and power users" 尽调条例建议 | 是政策和程序文件。TEP 回复只说 "air-cooled" |
| `loudoun_crossmill.txt` III.B.c、III.C | 用硬景观或绿化分隔停车场；设备遮挡 | 目的是视觉和建筑设计（"To minimize the visibility"），没有植被数量或保护对象 |
| `lancaster.txt` 4.2 | 为降噪而设的 buffering/screening | 已在 noise 表中编码 |
| `x8.txt` | — | 学术论文 |

`middlesex_cba.txt`、`warrenton.txt`、`festus_2.txt`、`fortmeade_agenda_mar10.txt` 均为 0 命中。`festus_fas.txt` 没有文字。

## 5. 跳过的只涉及费用分摊的条款（简表）

只规定谁出钱建设或连接、没有用水量或容量承诺的条款，没有纳入 CSV。

- **deforest**
  - 5(A)：开发方自费建设全部公共基础设施（含水和污水）。
  - 5(B)：每年补偿加压站和泵站的运营成本。
  - 5(M)：Hickory Lane 污水管回收款 $1,064,163。
  - 另：5(N) Yahara River Watershed 基金每年 $100,000、为期 15 年，只是付款，没有履约指标，也未纳入。
- **festus**
  - I.F.1(i)：开发方自费建设水和污水设施。
  - I.F.7：公共设施的移交和验收。
  - I.F.8：另签 Water Department Letter Agreement（不在 sources）。
- **frederick**
  - 4.3：公共供水管延伸，按费率表缴纳 tap fees。
  - 9.3：各类 impact fees 和 capacity fees。
- **hermantown**
  - 3.1、4.1–4.16：公共设施建设、测试和移交。
  - 2.7、Exh. C：费用表（水费分档、hookup charge 等）。
- **cedar_google**
  - 7.6：为水和污水管线延伸提供地役权。
  - 7.7(a)(i)：电表费用由公司承担（已并入 7.7 计量行）。
- **desoto**
  - 4.2–4.3：污水服务和 Supplement 程序。
  - Exh. H.A：Flint 把管线延伸到接驳点。
  - Appendix 1：过渡期污水处理附加费（已在 H.G 行的 notes 中提及）。
- **beaverdam**：7(i) 水管地役权；Exhibit F 分期水管。
- **dekalb_vector**：6.3 水、污水、道路改善及履约担保。
- **port_washington**：City 的 Public Improvements（供水和污水升级，由 TIF 资金支持）；附件 2004 年协议中向 Knellsville 延伸供水和污水的条款。
- **elpaso_\***：water/wastewater impact fees。

## 6. 与 existing dataset 的差异

| stmt_id | 差异 |
|---|---|
| lancaster-044、-045 | page 记为 10，4.1.4 在物理第 9 页 |
| loudoun_crossmill-068 | 只记了 0.5 gpm；原文还规定 water closets 1.28 gpf、urinals 0.5 gpf |
| loudoun_crossmill-081 | page 记为 19，句子在物理第 18 页 |
| loudoun_crossmill-082 | page 记为 19，句子从第 18 页开始（轻微） |
| loudoun_crossmill-135 | page 记为 24，VIII.A 在物理第 25 页 |
| cedar_google-113 | t_frequency 记为 one_time；但 7.4(c) 规定每个新增 Data Center 都要做一次 Utilization Lookback |
| deforest-011 | verification 记为 city_inspection；原文只要求 Village 批准湿地计划，而且措辞是 "intends" |
| deforest-032、-033 | verification 记为 third_party；5(H) 没有说明由谁检测或判定受损，5(I) 是业主主张加争议仲裁 |
| deforest-078 | verification 记为 city_inspection；原文只与 site plan 审批挂钩 |
| frederick-013、-087、-206 | 原文单位是 million gallons/day（0.3、5.3、1.2），q_unit 却记为 gallons/day |
| frye-003、-004 | page 记为 1，2.1 在物理第 2 页 |
| festus-049 | page 记为 10，句子从第 9 页开始（轻微） |
| hermantown-009 至 -015、-026、-037 等 | 用的是印刷页码（3、4、5），对应物理页为 6、7、8。全项目系统性偏差 +3 |
| pima_blue-005 | verification 记为 city_inspection；原文是"as shown on the plans submitted for approval"（只在计划审批时） |
| port_washington-421 | q 记为 "1 days"，原文是 one year |
| port_washington-416、-430 | 被编码为项目义务。原文是 2004 年 City/Town 协议 Exhibit F 的 BP 分区标准，是否适用于数据中心不明（与 noise 表同一问题） |
| （未编码） | wallingford 整个项目不在 clauses_v1.1.csv 中，27.A.2 常绿树遮挡条款没有对应的 stmt_id |

**xlsx 覆盖范围**

- `noise_water_reforestation_clauses.xlsx` 的 "water" 表只有 Loudoun（3 行）、Lancaster（4 行）和 Cedar Rapids（22 行），漏掉了以下 Loudoun 条款：V.B（LID）、V.C（Sycolin Creek）、V.G（井）、VIII.A。
- "reforestation_landscaping" 表漏掉了：
  - Loudoun III.D（20 ft 缓冲带）、-084（pollinator）、-092（入侵种 3 次处理）、-102（RSCR 允许用途）；
  - Lancaster 的 11.2 已收录，但 4.1.4 页码有误（同上）。
- `clauses_v1.1.csv` 中已有 water 或 vegetation 相关行、但 xlsx 未收录的项目有：deforest、desoto、festus、frederick、frye、hermantown、pima_blue、stlouis、dekalb_vector、port_washington。

## 7. 未决问题

1. **草案与签署版本**
   - Lancaster、Hermantown 是公开草案。
   - DeForest 是已撤回的草案，并且只是对未来 Development Agreement 的条款约定（"The Development Agreement shall address ..."）。
   - Frederick 是被否决的提案，且未签署。
   - Wallingford 的执行日期空白、签名栏未签，且不在 registry 中。
   - Pima MOA 只有 Beale 签字，县的签字栏空白；措辞多为 "acknowledge each Party's understanding"。
   - St. Louis 只有 CUP 摘要和 CBA term sheet。
   - DeSoto 的 Exhibit H 标注为 trade secret，Appendix 1–4 的数值表为空。
2. **只能通过引用得知的标准或文件**（均不在 sources 中）
   - Lancaster 的 sewer authority 容量函。
   - Loudoun 的 FSM 造林和补植标准，以及 Type 3 buffer 的定义。
   - Cedar Rapids 的 Exhibit 6.8 / 7.1 / 7.3 容量和最低排放量。
   - Festus 的 Water Infrastructure Plan（最大 gpd）、Water Department Letter Agreement 和 City Code Title VII。
   - Frederick 的 Reclaimed Water MOU、APFO LOU 和 COMAR 26.17.07。
   - DeKalb 生效日版本的 UDO。
   - Hermantown 的 WCA 和 zoning Ch. 21。
   - Pima 的 PIWMP。
   - St. Louis 与 Water Division 的协议，以及 CUP 原文。
   - Port Washington 的分区 "points" 体系。
   - Beaver Dam、Piqua、El Paso、DeKalb 各自的单独水务或污水协议。
   - 因此这些项目的具体数值、受保护对象和监测频率无法核实。
3. **文本质量**
   - `festus.txt` 是 OCR 文本：I.F.3 的列表项 (a)(b)(e)(f) 部分丢失，有 "unreasonabie"、"consuitant"、"Deveioper" 等错字。quote 按原样保留。
   - `dekalb_vector.txt` 的 Exhibit C 单词粘连，plat 页是乱码。
   - `loudoun_crossmill.txt` 有断词，如 "cumulativ e"、"phosphoru s"。
   - `stlouis_*` 是一词一行的文本。
   - `cedar_qts_full` 需要 OCR，结果只放在 scratchpad。
4. **条款内部的交叉引用错误**
   - Loudoun V.C 引用 "Proffer V.A" 作为径流标准，应为 V.B。
   - Loudoun V.E 第二段写 "this Proffer V.D."，应为 V.E。
   - Lancaster 11.2 使用未定义的 "Developer"，触发条件只写了 LPW。
5. **措辞强度**
   - DeForest 2(B) 写的是 "Developer intends"。
   - Lancaster 4.5.1 写的是 "to the maximum extent possible"，4.6.1 写的是 "reasonably maximize"。
   - Festus I.F.6 只要求 "advanced cooling technologies"，没有定义。
   - Pima 第 1 节是描述性语句。
   - 这些条款的可执行性无法仅凭文本判断。
6. **Lancaster 3.4 用水上限的口径**：没有写明是日最大值还是平均值；也只限市政水，没有涉及井水或运水等其他水源。
7. **DeForest 5(H) 私井保护**：没有写明由谁检测、受损由谁判定、义务持续多久。CSV 中 verification 和 repeat 记为 unclear。
8. **Port Washington 的适用性**：2004 年 BP 分区标准是否约束 Vantage 数据中心，需要读分区批准文件来确认。

## 8. 更新（2026-10-11）：现有数据集的修正

第 6 节的 17 处已逐条对照原文核实。修正 84 行，记录在 `dataset/changelog_v1.1.csv`（agent = `20261011_water_trees_verify`）；只改 `extract_v1.1/` 中对应行（`.jsonl`、`.validated.jsonl`、`.mapped.jsonl`），重建 `clauses_v1.1.csv`、`CBA_clause_data.xlsx`、决策变量表。重建后与修正前相比只有这 84 行变化；受影响的 8 个项目重新校验均为 0 issues。

已修正：
- 页码：lancaster-044、-045（10 → 9），loudoun_crossmill-081（19 → 18），loudoun_crossmill-135（24 → 25），frye-003、-004（1 → 2），festus-049（10 → 9，句子完整位于第 9 页）。
- Hermantown：偏差不是统一的 +3，而是 +1、+2、+3、-1 混合。按每行原文在源文本中的位置逐行计算物理起始页，修正 70 行；3 行因原文在文本中出现不止一次而未改（hermantown-021、-151、-223）。
- 单位：frederick-013、-087、-206 改为 MGD；port_washington-421 改为 years。
- 核实方：deforest-032 由 third_party 改为 none_stated。
- 适用性：port_washington-416、-430 在 `uncertainty_flag` 中补充适用性不明的说明。

核对后未改：
- loudoun_crossmill-068：数据集已在 `value2` 中记录 1.28 gpf 和 urinals 0.5 gpf，原表的出入不成立。
- loudoun_crossmill-082：句子跨第 18–19 页，记为 19 在范围内。
- cedar_google-113：该行是 7.4(b) 的第一次 Lookback，one_time 正确；7.4(c) 的重复已单独编码为 cedar_google-116（per_event）。
- deforest-011、-078、pima_blue-005："计划经 City/County 审批"在数据集中被编码过两种方式：24 行 city_inspection，22 行 none_stated。这是编码规则不明确，不宜只改这三行；需要先定规则，再统一处理。
- deforest-033：争议由 Village 行政复议委员会或约定的中立方仲裁，third_party 可以成立。
- Wallingford：单独补编，进行中。
