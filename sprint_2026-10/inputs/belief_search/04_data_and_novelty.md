# 04 Data feasibility and novelty check

Date: 2026-10-15. Scope: (1) has anyone already done systematic work that overlaps our clause dataset (24 documents, 43-row registry) or the candidate quantifications Q1–Q5; (2) for each Q, what public data exists, cost, effort, and the main credibility threat.

Convention: 「文件/来源说」= what the source states; 「推断」= my inference. Every source below was opened or returned by search on 2026-10-15; items I could not open are flagged. Quotes are under 15 words.

---

## 0. Bottom line (judgment first)

判断：没有任何现有工作在做"条款级编码 + 量化"的事。最接近的是 FAS *Before Breaking Ground*（10 份协议的比较阅读，不是编码数据集，不报告任何 per-MW 指标）。在 Q1–Q5 中，Q5（电费归宿）已经非常拥挤，Q2（转移/替代选址）有一个付费的行业分析（SemiAnalysis）抢占了"暂停令到底挡住了多少 MW"这一相邻问题，但没有人做"被拒项目去了哪里、那里更穷吗"。Q1（社区拿到的 vs 场地价值）和 Q3（规则变更前的申请抢跑）没有找到任何现成的系统性工作，而且两周内可以做出第一个数。

两周内最可行且最可能"意外"的两个数：

1. **Q1**：社区收益 per MW 相对于开发商的"延误成本 per MW-月"。粗算（推断，见 §2）：纽约州推荐的 $1M/MW 社区投资基准约等于 4 个月的延误成本；Pima Project Blue 的县有土地售价约 $60–73k/MW，**不到一个月的延误成本**（约 $237k/MW-月）。如果 24 份协议中大多数的社区支付折算后低于"1–3 个月延误成本"，这就是一个可直接挑战"社区在谈判中拿走了大量价值 / CBA 是开发商的重负"的数。
2. **Q3**：Loudoun 县 LOLA 公开 ArcGIS 接口带 `PlanApplicationDate` 字段，我已实际查询（§4）。初步关键词计数显示 2023-12 和 2024-12 两个月是各自年份的峰值（13 份，邻月均值约 4–6 份）。这可以直接量化"祖父条款催生抢跑"的规模，进而挑战"收紧规则就能减少未来项目"的信念。

会改变我判断的证据：若 FAS 或 NLC 在近期发布其协议编码数据（FAS 页面未提到发布计划）；若 Data Center Watch 付费报告中已有 relocation 分析；若 LOLA 的 `PlanApplicationDate` 实为"受理日"而非"提交日"，或"data center"关键词严重漏检，Q3 的峰值可能是假象。

---

## 1. Novelty check: existing systematic work

### 1.1 FAS, *Before Breaking Ground* (Sept 2026)
- URL: https://fas.org/publication/before-breaking-ground/ ; PDF https://fas.org/wp-content/uploads/2026/09/Before-Breaking-Ground.pdf ; companion blog "How We Found Eight Data Center Community Benefit Agreements and Why It Matters" (https://fas.org/?p=47528, 2026-08-11).
- 来源说：三部分——42 个地方条例/投票措施（24 州，33 个在 2026 年通过；其中 14 个暂停令、23 个分区行动）、12 个州级行动、6 个县的财产价值数据（Loudoun、King、Cook、Montgomery OH、Maricopa、Fulton），以及 **10 份已执行协议**的比较。方法：桌面研究、公共记录请求、访谈（Chatham House 规则）、按政策领域（税、环境、问责、交易结构）比较条款。报告逐案列出金额（Lancaster $20M 基金 + $250K；Festus $40M；St. Louis $30/sq ft 约 $16M；Frederick >$110M；Cedar Rapids $18M betterment fund 与约 $529M 20 年返还；El Paso Phase 1 约 $110M 激励）。噪声：Frederick 55 dBA、Festus 60 dB、Franklin Park 白天 67 dB。受访者不知道有任何数据中心真正被拆除，即退役条款未经检验。**未报告任何 per-MW 指标**。博客未提到发布数据集或编码。
- 与我们的重叠（推断）：(a) 我们 registry 的 `fas_indexed` 已映射其 10 份中的大部分；FAS 是"读+比较"，我们是 3,572 条陈述级编码（义务人、触发、验证、救济等），粒度不同。referee 会问"你比 FAS 多什么"——答案必须是"条款结构 + 量化"，不能是"更多协议"。(b) 对 Q1：FAS 给了分子（金额），没给分母（MW、延误成本），Q1 正好补上。对 Q4：FAS 列了噪声阈值，没算覆盖了多少户。对 Q2/Q3/Q5：基本不涉及。

### 1.2 "The Cloud Next Door" (arXiv 2506.03367, 2025)
- URL: https://arxiv.org/abs/2506.03367 ; ACM DOI https://dl.acm.org/doi/10.1145/3715335.3736324
- 来源说：Ngata, Bashir, Westerlaken, Liote, Chandio, Olivetti（MIT 等），ACM COMPASS 2025 Late Breaking Work；北弗吉尼亚 mixed-methods，涉及健康、用水、噪声、基础设施压力、经济负担，以及谁受益谁承担。摘要不含数字，也不讨论合同或协议。
- 重叠（推断）：低。它是影响记录，不是协议研究；对 Q4 有动机价值（Loudoun 噪声），但没有"受保护户数"的计算。

### 1.3 Data Center Watch (10a Labs)
- URL: https://datacenterwatch.org/report ; Substack briefings https://datacenterwatch.substack.com
- 来源说：2025 报告：两年内 $18B 被阻止、$46B 被延误（研究窗口 2024-05 至 2025-03），覆盖 28 州 50 MW+ 项目。后续季度：2026 Q1 至少 75 个项目约 $130B，Q2 约 45 个项目约 $68B（"disrupted"＝阻止+延误）；843 个反对团体，49 州。报告自己承认把延误全归因于反对是简化。项目级清单在付费报告里，公开页面只有个案；个案中有 Tract（AZ）撤回后在 Buckeye 另提项目的例子。报告方法上把"附近的新提案"计为新项目。
- 重叠（推断）：对 Q2 是最直接的上游数据，但不公开；它本身没有做"去哪儿了"的系统分析。它的美元数字是项目宣称投资额，容易被 referee 视为夸大。

### 1.4 SemiAnalysis, "Everyone Says Datacenter Moratoriums Are Killing the US Buildout..." (2026-09-15)
- URL: https://newsletter.semianalysis.com/p/everyone-says-datacenter-moratoriums
- 来源说：用其 6,000+ 设施项目管线 + 400+ 地方工具的暂停令库，逐地块、逐 MW 检验约束是否真正生效。约 20 GW 位于受限边界内，但只有约 1,525 MW 被真正延误（约 7.6%），且几乎全由三个项目构成；全国合计约 2.3 GW。文章称开发商通常可以迁址、重新设计或起诉，举 Brownsville 444 英亩在暂停令前 deannex 的例子。迁址量化（若有）在付费墙后。数据库不公开。
- 重叠（推断）：**这是已被推翻的一个"普遍信念"**（"暂停令在扼杀建设"），由行业分析机构完成。我们不应再去做"暂停令影响多少 MW"。但它也给 Q2 留了空间：它说可以迁址，却（公开部分）没量化迁到哪里、迁入地是否更弱势。

### 1.5 Good Jobs First
- "Money Lost to the Cloud" (2016)：11 个大型交易，平均约 $1.95M/永久岗位。"Cloudy with a Loss of Spending Control" (2025)：10 州每年各损失 >$100M 销售/使用税豁免，合计约 $3B+/年；少数州自评每补贴 $1 损失 52–70 美分。"Cloudy Data, Costly Deals"：只有 11 州披露受益公司。URL: https://goodjobsfirst.org/most-states-fail-to-disclose-which-data-center-companies-get-huge-tax-breaks/ ；Bloomberg Tax 摘要 https://news.bgov.com/esg/state-losses-from-data-center-tax-breaks-top-3-billion-annually
- 重叠（推断）：州级税收支出，不是地方协议条款。对 Q1 提供"对侧"数字（公共让渡），可与社区收益比较；"每岗位成本"是 referee 熟知的标准结果，不新。

### 1.6 其他追踪器与政策报告（均无条款级编码）
- NLC Data Center Local Action Tracker（至少 76 个地方尝试暂停/禁令）：https://www.route-fifty.com/artificial-intelligence/2026/08/many-localities-have-tried-data-center-moratoriums-tracker-finds/415696/
- GatherGov 会议记录追踪（1,030 个辖区有讨论，632 个有具体行动）：见 credaily / gathergov 页面（未打开原始方法）。
- Pew (2026-04-13)：Data Center Map 数据，67% 规划中数据中心在农村，87% 运营中在城市；38% 美国人住在运营数据中心 5 英里内。https://www.pewresearch.org/short-reads/2026/04/13/most-new-data-centers-in-the-us-are-coming-to-rural-areas/
- Columbia Sabin Center 博客（CBA 2026-05-28；暂停令 2026-05-27）：https://blogs.law.columbia.edu/climatechange/2026/05/28/community-benefits-agreements-and-data-center-development/
- NY ESD Community Investment Framework（$1M/MW 自愿基准）：https://esd.ny.gov/communityinvestmentframework
- Rainey Center, Overby, *The Community Benefits of Data Centers* (Aug 2026)：Eagle Mountain UT 案例（未细读）。
- Carbon Direct, *Community Opposition to AI Data Centers: Lessons Learned* (2026, gated)：定性。
- arXiv 2511.22037（用 LLM agent 模拟民意）、arXiv 2602.10526（Georgia 水/能源/社区政策）：与协议条款无直接重叠。
- 法律评论：搜索未发现以数据中心 CBA/开发协议为主题的 law review 文章（未查 HeinOnline，不能排除）。

### 1.7 Novelty 结论
- 条款级编码数据集：未发现竞争者。FAS 最近，但没有陈述级结构、没有发布数据。风险：FAS 跟进发布 coded table，或 NLC tracker 加入协议文本。
- Q5 很拥挤（§6）；Q2 的邻近问题已被 SemiAnalysis 回答；Q1、Q3、Q4 未发现现成量化。
- referee 会认为标准的：Good Jobs First 式 cost-per-job、hedonic 房价（GMU 2025、NAR 2026 已做，均未发现负效应）、"暂停令影响有限"（SemiAnalysis）。

---

## 2. Q1. Value captured by host communities vs value of the site

信念：社区通过 CBA "拿走了大量价值"（或反过来：社区拿到的都是零头）。量化：社区支付 per MW ÷ 开发商延误成本 per MW-月（或 ÷ 场地价值 per MW）。

数据（来源说）：
- 分子（我们自有）：`dataset/money_terms.csv`（212 行金额条款）+ registry；Wallingford 按 MW 分档每栋 $0.5M/$1.0M/$1.5M（<16 MW / 16–32 / ≥32）。FAS 报告给出 10 份协议总额。分母 MW 需要逐案从新闻/电力协议补（例：Pima Project Blue TEP 电力协议 286 MW，可扩到 350 MW）。
- 基准：NY ESD CIF 推荐 "$1 million for every megawatt of utility demand"（自愿）。
- 土地：Pima 290 英亩县有地评估价 $20,875,000（县收益合计 $27.2M 含射击场搬迁款），2025-12-24 交割（KVOA、Tucson Sentinel、DCD）。Loudoun Twin Creeks 97 英亩 $615M（2025-11-03，约 $6.3M/英亩；卖方四年前 $57M 买入），Loudoun Now https://www.loudounnow.com/business/data-center-sale-sets-new-loudoun-price-record/article_d392a250-e672-46c2-b2d2-f0ad3424a100.html 。Avison Young（经 Bisnow/TechTarget）：2026 H1 数据中心土地交易约 $6B，同比 +79%。
- 建设成本：Cushman & Wakefield 2026 Data Center Development Cost Guide（2026-09-03），二手报道称美加全成本 $8.9–23.3M/MW（不含芯片），较 2024Q4 +21%；场地取得约占 7%。（未打开原报告。）
- 延误成本：STL Partners（2025-03-27）对 60 MW 美国项目估算每月 $14.2M，即约 $237k/MW-月；IRR 从 17.1% 降至 15.5%（1 个月）、12.6%（3 个月）。Kaizen 拆分：约 $10.8M 租金损失、$2.2M 人工管理、$1.2M SLA 罚金。https://stlpartners.com/press/delays-in-data-centre-construction/

粗算（推断，只作情景）：
- NY 基准 $1M/MW ÷ $237k/MW-月 ≈ 4.2 个月延误；≈ 4–11% 的建设成本。
- Pima 土地 $20.9M ÷ 286–350 MW ≈ $60–73k/MW ≈ 0.25–0.3 个月延误成本。
- Wallingford 最低档 $0.5M/栋，若一栋 15 MW，≈ $33k/MW ≈ 0.14 个月。
- 推断：如果样本中多数协议的社区收益现值 < 2–3 个月延误成本，"社区抽走了项目价值"的信念就站不住；反之，若 per-MW 收益集中在 NY 基准附近，则 "speed-to-power 溢价" 是社区议价的真实来源，这与模型中"开发商参与约束"直接对接。

获取成本与工作量：全免费（协议、新闻、县土地记录）；C&W 指南需注册下载。分母（MW）逐案补齐约 4–6 天；现值化（多年支付、税收减免抵消）约 3–4 天。合计约 1.5–2 周。
最大可信度威胁：(1) MW 口径不一（公用事业需求 vs IT 负载 vs 宣称的园区上限）；(2) 延误成本只有一个供应商模型，且被反复转引；(3) 社区支付常与税收减免捆绑，净值可能为负（例：Cedar Rapids $18M 基金 vs 约 $529M 返还），不做净额就会被批评；(4) 样本是草案为主，只能作情景，不能推断。

---

## 3. Q2. Displacement after moratoria or denials

信念：地方拒绝/暂停令把项目"挡住了"（或：把项目推到更穷、更弱势的地方）。

数据（来源说）：
- Data Center Watch：被阻止/延误项目，公开个案 + 付费清单（季度报告）。
- SemiAnalysis：项目管线与暂停令库，付费，不公开。
- NLC Local Action Tracker、GatherGov、Georgia Tech EPIC（GA 近 40 个暂停令）、Ohio Capital Journal（OH 125+ 活跃暂停令，2026-09-18）：免费，交互式，导出格式未确认。
- 个案：Capital B / Canary Media（2026-01-14）报道 Weyerhaeuser 方面的开发商在一个以白人为主的 Georgia 县未成后转向 Colleton County, SC（文章未明确命名 GA 县）。https://www.canarymedia.com/articles/data-centers/data-center-developers-eye-black-area 。Tract 在 AZ 撤回后另提 Buckeye 项目（DCW）。Texas Tribune 报道 Hill County 暂停令，项目流向无分区的未建制地区。Electric Choice 称 DeKalb GA 暂停后项目流向周边县（二手、无方法）。
- 人口特征：Census ACS（免费）；PNNL Data Center Atlas（免费下载，DOI 10.57931/2550666）。EDGI（2025-10）：550 个 EPA 监管数据中心 1 英里内社区空气污染负担更高；Research Square 预印本（十州）发现数据中心所在地区收入与教育更高。

获取成本与工作量：免费数据只能支持手工追踪。需要把被拒项目的开发商（常为 LLC）匹配到后续提案，约 20–40 例，2–3 周，且大概率 n 很小。
最大可信度威胁：开发商 LLC 不透明，"迁址"难以确认是同一项目；选择偏差（新闻只报道冲突案例）；反事实缺失（不拒绝它会不会也去别处）。SemiAnalysis 已经说"通常可以迁址"，所以"项目会迁走"本身不新；新的只能是"迁入地更弱势"这一层，而现有证据只有个案。判断：两周内不可行到可信程度。

---

## 4. Q3. Application rushes before rule changes / grandfathering

信念：收紧规则（取消 by-right、暂停令）会减少新增项目。可能的意外数：宣布到生效之间的申请激增，使收紧在短期内反而锁定了更多项目。

数据（来源说 + 我的实测）：
- Loudoun LOLA ArcGIS REST：`https://logis.loudoun.gov/gis/rest/services/Projects/LOLA_DATA/MapServer/0`，字段含 `PlanNumber, PlanApplicationDate, PlanType, PlanStatus, PlanDescription`，支持 Query，免费。全库 20,538 条；`PlanDescription LIKE '%DATA CENTER%'` 返回 486 条（2026-10-15 实测）。
- 实测月度计数（仅关键词过滤，推断性）：2023 年 12 月 13 条（同年其余月份 1–7）；2024 年 12 月 13 条（同年其余月份 1–11，均值约 6）；2025 年 1–2 月各 3 条。2023-12 的条目集中在 12-01 至 12-14（含 12-13 当天 4 条），与 2023-12-13 祖父决议日期吻合；2024-12-06 一天有 7 条 Zoning Correspondence（推断：可能是 by-right 资格确认函，需核实）；2025-02-12（公开听证日、祖父截止）当天有 2 份 Engineering Plan。较早年份 12 月无明显峰值（2018–2022 的 12 月为 4、1、3、5、1），可作安慰剂对照。
- Loudoun 背景：2025-03-18 以 5-4 通过祖父决议，2025-02-12 前提交的申请按旧规则；被保护申请约 23–25 份、约 1,700 万平方英尺（Fox5、Loudoun Now、Virginia Business）。2026-09 董事会一致要求法律分析是否终止祖父条款；随后颁布暂停（loudoun.gov 声明）。
- Prince William：2026-09-22 一致通过分区修正，overlay 从约 9,698 英亩缩至约 3,654 英亩，**90 天宽限期**（约至 2026-12 下旬）内被受理的方案可按旧规则（Venable 2026-09；Bisnow）。这是一个正在发生的自然实验，可前瞻记录。
- Fairfax：未检索到可比的公开 API（未核实）。

工作量：Loudoun 抓取与清洗 2–3 天；关键词扩展（"DATA CENTRE"、项目名、地块与 zoning district 交叉）与人工核对 3–4 天；PWC 案件系统需另查（可能需 FOIA）。约 1.5–2 周可出 Loudoun 的事件研究图。
最大可信度威胁：(1) `PlanApplicationDate` 的语义（提交 vs 受理 vs 系统录入），以及 12 月是否有年终季节性（2023、2024 两个 12 月都高，2025-12 尚无数据）；(2) 关键词漏检和误检（描述里提到邻近数据中心的非 DC 项目）；(3) 抢跑的申请不等于抢跑的建设，需要跟踪状态（Approved/In Review）；(4) 规模单位：申请份数 ≠ MW。

---

## 5. Q4. Who is protected

信念：CBA/开发协议保护了周边居民（例如在相邻地界 55 dB(A)）。可能的意外数：住在数据中心 X 米内的户数中，受合同（而非条例）噪声保护的比例很小。

数据（来源说）：
- 位置：PNNL IM3 Data Center Atlas（2026-01-21 发布，免费下载，许可未明示）https://www.pnnl.gov/publications/mapping-future-data-centers-new-public-tool-illuminates-whats-next ；Data Center Map（Pew 使用，商业）；OSM。
- 住宅：Microsoft US Building Footprints（免费，开源，常识，未在本次核实）；县地块/地址点（Loudoun GeoHub 免费）。
- 人口基准：Pew 38% 美国人住在 5 英里内；"约 400 万人住在 1 英里内"出自 Capital B 报道，原始来源未能核实。
- 保护条款（自有）：在 `clauses_v1.1.csv` 中按 dB/decibel 关键词只命中 2 个项目（loudoun_crossmill 5 条、frederick 1 条）（推断：关键词检索，可能漏检以文字描述的噪声条款）。FAS 列出 Frederick 55 dBA、Festus 60 dB、Franklin Park 67 dB。
- 影响记录：Cloud Next Door（北弗吉尼亚噪声）；GMU 2025 与 NAR 2026 均未发现邻近对房价的负效应（这一点本身是另一个"被推翻的信念"，但已有人做了）。

工作量：单县（Loudoun 或 Prince William）距离缓冲区户数 3–4 天；把协议/条例的噪声阈值和适用范围映射到地块 4–5 天。约 2 周，仅限 1–2 个县。
最大可信度威胁：距离不等于暴露（设备、地形、昼夜）；大多数噪声保护来自县条例而非合同，若分母设定不当会制造假意外；我们的协议样本几乎不在高密度县，覆盖率低可能只是样本选择。

---

## 6. Q5. Electricity bill incidence

已有工作（来源说）：
- Harvard Electricity Law Initiative, Martin & Peskoe, *Extracting Profits from the Public* (2025-03)：特殊合同、成本社会化三条路径。https://eelp.law.harvard.edu/extracting-profits-from-the-public-how-utility-ratepayers-are-paying-for-big-techs-power/
- LBNL/Brattle, *Electricity Rate Designs for Large Loads: Evolving Practices and Opportunities 2026 Update* (Aug 2026, Frick, Cappers et al.)：55 个大负荷电价（Halcyon tracker 为底）设计要素分类。https://eta-publications.lbl.gov/sites/default/files/2026-08/rate_designs_large_loads_2026.08.10.pdf
- LBNL 零售电价更新（2026）：2025 年全行业零售价名义 +5.3%；2019–2025 高负荷增长州的平均零售价反而下降，PJM 例外（二手摘要）。
- Columbia CGEP 文献综述（负荷增长对电价影响）；Dallas Fed（批发发电成本 +5–15%）；E3 为 CloudHQ 做的 Dominion 回溯（利益相关方资助）。
- 追踪器：SEPA DELTa（2026-03-31：77 个电价/规则，60 家公用事业，36 州）https://sepapower.org/knowledge/u-s-data-center-gold-rush-drives-surge-in-new-utility-tariffs/ ；Halcyon Large Load Tariff Tracker。

与地方协议的连接（推断）：几乎没有。我们的 3,572 条陈述中按 ratepayer/tariff/utility rate 关键词只命中 1 条（deforest）。电价归宿由州 PUC 决定，地方协议基本不涉及。可以做的"意外数"是"地方协议对电费零约束"这一事实本身，但它是负结果，且 Harvard ELI 已论证机制。判断：Q5 新颖性最低，不建议作为主线。

---

## 7. Ranking (judgment)

| | 可行性（2 周） | 意外性 | 新颖性 | 主要风险 |
|---|---|---|---|---|
| Q1 | 高 | 高 | 高（FAS 无 per-MW） | 延误成本单一来源；净额 vs 毛额 |
| Q3 | 高（Loudoun 已实测） | 中高 | 高 | 日期语义、季节性、关键词 |
| Q4 | 中（限 1–2 县） | 中 | 中 | 距离≠暴露，条例 vs 合同 |
| Q2 | 低 | 高 | 中（SemiAnalysis 邻近） | n 小、LLC 不透明 |
| Q5 | 中 | 低 | 低 | 已拥挤，与地方协议脱节 |

（此表仅作排序摘要，理由见各节正文。）

我可能错的最强理由：Q1 的"意外"可能只是口径错配——社区收益是 20 年现金流，延误成本是一次性月度损失，若开发商的真实替代选项是"换县"而非"等待"，则正确的分母是跨县场地价差而非延误成本，那时比较的数可能不再惊人。数据无法排除：未公开的附函/NDA 中存在额外支付（FAS 明确提到 NDA 普遍存在）。

## Sources (opened or returned by search, 2026-10-15)
- FAS report: https://fas.org/publication/before-breaking-ground/ ; blog https://fas.org/?p=47528
- Cloud Next Door: https://arxiv.org/abs/2506.03367
- Data Center Watch: https://datacenterwatch.org/report ; Q2 2026 coverage https://political.org/2026/09/21/68-billion-in-data-center-projects-blocked-or-delayed-in-q2-2026-as-local-opposition-reaches-843-groups-across-49-states/
- SemiAnalysis: https://newsletter.semianalysis.com/p/everyone-says-datacenter-moratoriums
- Good Jobs First: https://goodjobsfirst.org/most-states-fail-to-disclose-which-data-center-companies-get-huge-tax-breaks/ ; https://www.datacenterdynamics.com/en/news/research-us-state-subsidies-pay-2-million-per-data-center-job/
- NY ESD CIF: https://esd.ny.gov/communityinvestmentframework
- STL Partners delay cost: https://stlpartners.com/press/delays-in-data-centre-construction/ ; Kaizen https://kaizen.com/us/insights-us/america-data-center-missing-dates/
- C&W cost guide coverage: https://irei.com/news/cushman-wakefield-releases-2026-data-center-development-cost-guide-citing-21-rise-in-per-mw-construction-costs/
- Land: https://www.loudounnow.com/business/data-center-sale-sets-new-loudoun-price-record/article_d392a250-e672-46c2-b2d2-f0ad3424a100.html ; https://www.datacenterdynamics.com/en/news/arizona-land-parcel-rezoned-and-sold-to-develop-project-blue-data-center/ ; https://www.tucsonsentinel.com/local/report/120525_project_blue/ ; https://www.bisnow.com/national/news/data-center-development/data-center-sites-are-warping-the-market-for-developable-land-134771
- Loudoun LOLA REST: https://logis.loudoun.gov/gis/rest/services/Projects/LOLA_DATA/MapServer/0 ; grandfathering: https://www.loudounnow.com/news/by-right-data-centers-eliminated-in-loudoun-existing-applications-grandfathered/article_130515be-0478-11f0-ab4f-7771b6b47f71.html ; https://www.fox5dc.com/news/loudoun-county-considers-ending-grandfathering-23-data-center-projects ; https://www.loudoun.gov/DocumentCenter/View/222331/Statement---Loudoun-Board-Enacts-Pause-on-Data-Centers
- Prince William: https://www.venable.com/insights/publications/2026/09/the-window-for-by-right-data-center-development ; https://www.bisnow.com/news/washington-dc/data-center/prince-william-county-drastically-shrinks-by-right-data-center-map
- Displacement case: https://www.canarymedia.com/articles/data-centers/data-center-developers-eye-black-area ; https://www.texastribune.org/2026/05/12/texas-hill-county-approves-data-center-construction-pause-ai/
- Trackers: https://www.route-fifty.com/artificial-intelligence/2026/08/many-localities-have-tried-data-center-moratoriums-tracker-finds/415696/ ; https://ohiocapitaljournal.com/2026/09/18/ohio-now-has-over-125-active-moratoriums-on-data-centers-see-where-they-are/
- Proximity: https://www.pewresearch.org/short-reads/2026/04/13/most-new-data-centers-in-the-us-are-coming-to-rural-areas/ ; https://envirodatagov.org/?p=12595 ; PNNL atlas https://www.pnnl.gov/publications/mapping-future-data-centers-new-public-tool-illuminates-whats-next ; GMU https://schar.gmu.edu/news/2025-11/study-home-prices-are-higher-when-house-near-data-center
- Electricity: https://eelp.law.harvard.edu/extracting-profits-from-the-public-how-utility-ratepayers-are-paying-for-big-techs-power/ ; https://eta-publications.lbl.gov/sites/default/files/2026-08/rate_designs_large_loads_2026.08.10.pdf ; https://www.energypolicy.columbia.edu/publications/the-effects-of-load-growth-on-electricity-prices-in-the-united-states-a-literature-review/ ; https://sepapower.org/knowledge/u-s-data-center-gold-rush-drives-surge-in-new-utility-tariffs/
- Other: https://blogs.law.columbia.edu/climatechange/2026/05/28/community-benefits-agreements-and-data-center-development/ ; https://arxiv.org/abs/2511.22037
