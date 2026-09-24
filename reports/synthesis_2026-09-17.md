# 数据中心 CBA 城市侧优化设计：综合研究方案（2026-09-17）

基于附件 `cba_research_20260917.zip` 与六个并行调研（语料核实、条款分类方法、OR/OM 建模文献、公平社会福利、理论稿审阅、偏好学习简报）的综合。引用均由子代理在 2026-09-17 联网核对，未核实项已标注。

---

## 0. 一页结论

1. **语料**：在 pilot 的 9 个项目之外，新核实 7 份可读原文（Pima、De Soto、Chandler Frye Road、Middlesex PAX-1、DeForest、Warrenton、Frederick 全文镜像），3 份扫描件待 OCR（Festus、Beaver Dam、DeKalb Project Vector），另有约 15 条新闻级线索。对照 FAS 2026-09-10 索引（全国仅找到 10 份已执行 CBA），我们已覆盖其中 9 份。估计公开语料覆盖率 75–85%。
2. **分类**：方法骨架定为 Nickerson 2013 + Kundisch 2022（IS 分类法开发与评估）+ Institutional Grammar 2.0（ADICO 语法）+ CUAD/MAUD 式证据片段抽取。目前尚无经同行评审的 “LLM + IG 2.0” 论文，这本身可作为 IS 侧贡献。
3. **决策变量抽象**：城市真实可控的只有五类：减害水平 x、投入分配 y_g、审计强度 q、担保/准备金 e 与违约赔偿表 p、替代履约菜单。其余为法定约束或开发商侧状态。
4. **模型**：理论稿的引理与反例经独立审核无误。已可把反例升级为定理：等权重下，群体福利底线只会通过预算渠道**降低**共同减害 m，且给出 price-of-fairness 的闭式积分与上下界；**非等权重下底线可反向提高 m**。这是相对 Bertsimas–Farias–Trichakis / Orgut 等“私有品分配”文献的可辩护新点：底线改变的是**公共品**的水平。
5. **下一步机制**：理论稿建议的 “按损害信号触发投入” 在语料中没有对应条款；真实条款几乎全部按**完工阶段 N** 触发付款并配担保。建议把信号设为 S = N，准备金 e 即担保金额，由此得到报童型 e*、阈值型触发规则、以及“硬条件底线下信息更多反而降低福利”的设计命题。
6. **偏好学习视角**（次要）：定位为 “带硬预算的多元对齐” 问题，PB 文献已有全部公理与规则；“高低成本同评价选低成本” 的答案是 knapsack 的 u/c 排序，但要警惕引导偏差、非可加性与比例代表性。

---

## 1. 语料：现状、增量与收口策略

### 1.1 范围内且已读原文的新增项目

| 项目 | 辖区 | 日期 | 文书 | 状态 | 关键条款 |
|---|---|---|---|---|---|
| Project Blue (Beale) MOA | Pima County, AZ | 2025-12 | 社区利益 MOA | Beale 已签，县签署栏空 | $15M 分阶段（Phase 1 CO 后 $5M）；闭环冷却；100% 可再生“商业合理努力”+第三方年度核验；**无损害赔偿、无强制履行**，只有 meet-and-confer→整改计划→非约束调解 |
| Mount Sunflower DA | De Soto, KS | 2025-09 | 开发协议 (IRB/PILOT) | 已批（涂黑版） | PILOT 表；特许费 3.75% 封顶 $5.5M/年 +1.5%/年递增；年度报告含租户穿透；本地用工“合理努力”带最低价例外；缺水时项目优先级仅次于居民/公共健康 |
| Frye Road DA | Chandler, AZ | 2024 | 开发协议 | 已批 | 纯环境条款：水冷禁令以 CO 为门槛 + 检查权；噪声基线随外部环境重置；永久期限；贷款人介入权 |
| PAX-1 CBA | Middlesex Twp, PA | 2026-08/09 | CBA + MDA + 附函 | 2-0 通过，公开件未签，诉讼中 | 6×$2.33M 按开工/首次占用触发；**诉讼托管**（款项由开发商律师托管至诉讼结束）；税收减免可抵扣 CBA 上限；covenant running with land；10 天补救 + 律师费转移 |
| QTS Project Greater Madison 预并入协议草案 | DeForest, WI | 2026-01 | 草案，项目已撤回 | 已撤回 | 保证最低评估价值 15 年；邻居 110% 评估价回购 + 仲裁；1/4 英里内私井修复；退役履约保证 / 自保 ≥$500M 资产；绿色建筑认证期限；电价 hold-harmless；环境基金 $100k×15、住房基金 $200k×5 |
| Crusoe Ch.100 计划 | Warrenton, MO | 2026-04 | Ch.100 计划 + 成本收益分析 | 4-2 通过 | 岗位缺额→追加 PILOT；付款以州项目批准为触发并在多个征税主体间分配 |
| Frederick DRRA | Frederick County, MD | 2026-09 | DRRA（FAS 可提取文本镜像） | 2026-09-14 被拒 | 已在 pilot；新镜像可全文编码 |

QTS Cedar Rapids 的完整 Amended & Restated DA 也已在 FAS 镜像出现，可补上 pilot 中“完整重述协议未取得”的缺口。

### 1.2 待处理

- **OCR**：Festus（$3M/年→$5M/年，以减免为条件；居民诉讼）、Beaver Dam Meta TIF（2024-12）、DeKalb Project Vector（2025）。
- **新闻级线索**（无原文）：St. Louis 最终方案 2026-09-15 通过（开发商 09-17 起诉）；Columbia County GA Google MOU（$40M/年×7，65 dB，11 月公投）；Meta El Paso CBA 谈判中；OpenAI Effingham GA $80M；Fluidstack Cameron County TX $20M；AWS Marysville OH CRA（$15M/年×15，FAS 索引中唯一未覆盖的已执行 CBA）；Loudoun Cross Mill proffers（文件超 10MB 未抓取）。
- **政策层**（单独归档，不计入项目协议）：NJ LFN 2026-13；MA EO 658 + OEJE 2026-03 指南（>25 MW 须提交 CBA）；IL DCEO 2026-06 CBA 指令；Memphis 条例（数据中心房产税 25% 定向 5 英里内，未核实）。
- **剔除**：Wurldwide El Paso（2023-12）、Microsoft Goodyear（2023）、QTS Digital Gateway North（2023，2026-07 被法院撤销）、Gotspace/Waterford（2021–23）、Meta DeKalb（2020）、非美国三项。

### 1.3 收口策略

按议程日期直接抓 Legistar / CivicClerk / Granicus / CivicPlus DocumentCenter，而不是关键词搜索；德州 Ch.380/381 登记库与密苏里 Ch.100 计划是 incentive 型合同的系统来源；9–10 月监测 St. Louis、Frederick、Columbia County、Cameron County、El Paso。语料“完整”的可验证定义：三大索引（policyframeworks、FAS、futurepickleballcourt）交叉后无新增 + 连续 5 份新文件不出现新的 level-1 功能类型（Nickerson 终止条件）。

### 1.4 对建模有直接意义的新条款类型（pilot 未覆盖）

- 执行强度谱：从 Pima 的“无赔偿、无强制履行”到 Middlesex 的 10 天补救 + 律师费，再到 Hermantown 125% 担保。→ 变量 p（赔偿表）与 e（担保）必须分开。
- 诉讼托管与税收减免抵扣：付款的**实际到账**依赖外部状态（诉讼、减免批准、州项目批准）。→ 状态转移不只是完工阶段。
- 邻居回购、私井修复、电价 hold-harmless：按**距离带**定向的定向补偿，天然对应 y_g 按空间分组。
- 退役保证、保证最低评估价值：长期尾部风险的担保。→ 准备金 e 的多期版本。
- 噪声基线重置、CO 门槛技术强制：减害要求 x 的可核验性与时间结构。

---

## 2. 条款分类：定稿方案

**元特征**（Nickerson 要求显式声明）：“一条合同条款如何改变城市的决策问题：选择集、约束、信息或状态动态。”

**终止条件**：最近 ≥5 份文件无新 level-1 类型；每个单元格 ≥1 条或说明为空；level-2 维度互斥。

**Level 1 功能角色**（每条原子陈述唯一）：R1 物理减害（技术/行动输入）、R2 绩效上限（可测结果阈值）、R3 社区投入、R4 财政分担、R5 信息/核验、R6 担保/救济、R7 条件性适应（替代履约路径、暂停、替代、缺水优先）、R8 治理、R9 定义/范围（constitutive）。相对 pilot codebook 的修改：新增 R9；替代路径从 R2 移入 R7 并链接到基础 R2；R6 拆为担保 e 与救济表 p 两个属性。

**Level 2 属性**：deontic 强度（shall / reasonable efforts / may）、数量{值、单位、分母、上限}且用 tagged union 区分 stated/absent/ambiguous/cross_ref、触发/时间{起算事件、期限、频率}、付款人/受益人、核验机制、救济/执行人、替代路径/例外、Ostrom 规则类型、**控制方（city / developer / fixed_legal / joint）**。

**方法支撑**：IG 2.0（Frantz & Siddiki 2021, *Public Administration*；arXiv 2008.08937）A-D-I-B-Cac-Cex-O 到字段的映射；Scott & Triantis 2006 的前端精确 vs 后端核验，为把“reasonable efforts”编码为有意选择的标准而非弱义务提供理论；MAUD（EMNLP 2023）的 deal-points 设计是最接近的 NLP 类比，CUAD 的证据片段是幻觉控制。此前 CBA 编码工作（Gross 2005、Been 2010、Wolf-Powers 2010、Marantz 2015 JAPA、Sabin Center 数据库、FAS 2026、WRI 2026）都没有形式语法与信度报告。

**LLM 抽取流程**：按章节切块→两阶段（陈述切分、槽填充，每个非空字段附原文 span 并程序校验 substring）→冻结前沿模型少样本，不微调（~25 份协议、600–1500 条陈述不够且有项目泄漏）→双人标注 ≥100 条分层样本，Krippendorff α ≥ 0.80，按项目划分折→报告逐字段 P/R/F1、幻觉率、弃答率、三种提示改写下的稳定性。

**映射到模型对象**：

| 分类单元 | 模型对象 | 控制方 |
|---|---|---|
| R2 + 数量 + 上限 | x（连续或阈值）；g(x) ≤ q | 城市定水平，上限常为州法先占 |
| R1 技术强制 | 离散 x∈{技术集}；c(x) | 城市定要求，开发商实施 |
| R3 + 付款人 + 分母 + 时间 | y_{g,t}；Σy ≤ Y | 城市定分配/定向，总额为谈判结果（本模型视为 K） |
| R3 按楼/阶段触发 | y(N_t)，N = 完工阶段 | 开发商控制状态，城市定映射 |
| R5 | 信号 S 的频率/精度；检测费用 | 城市定审计强度 q |
| R6 担保 + 释放条件 | e ≥ κ·成本；p(缺额) | 城市在法定上限内 |
| R7 替代路径 | 菜单 {A, B}；期权价值 | 开发商选路径，城市设计菜单 |
| R7 暂停/替代 | 状态转移 + 义务重置 | 外生触发 |
| R4、R8、R9 | 预算平衡/归宿参数；信息与聚合规则；参数定义 | 多为固定 |

---

## 3. 决策变量的抽象定义（城市视角）

固定：选址、规模、法定底线 R̄、开发商可承担总成本 K（未知时做情景）。

- **x ∈ X**：减害要求向量（水上限、清洁能源比例、噪声、冷却技术）。成本 C(x) 凸。
- **y_g ≥ 0**：对群体 g 的定向投入（基金、回购、井修复、电价补偿），效用 v_g(y_g/n_g) 凹。
- **e ≥ 0**：担保/准备金；**p**：缺额赔偿表。
- **q**：监测/审计强度（信号 S 的精度与频率）。
- **y(S)**：按可观测信号触发的条件投入规则，Σ_g y_g(S) ≤ e。
- **菜单 M**：替代履约路径集合。

群体 g 的定义：空间距离带 × 人口统计交叉单元作为目标函数的基本单位；报告与约束用聚合矩阵映射到重叠群体（避免重复计数）。

目标：Σ_g n_g w_g U_g，或对增益 (U_g − D_g) 取 α-公平 / Kolm–Pollak 均等分布等价福利。约束：预算 C(x)+Σy_g+e ≤ K；物理底线 R_{gk}(x) ≤ R̄_{gk}（不可补偿）；群体福利底线 U_g ≥ τ_g（可补偿）。

---

## 4. 模型路线与定理清单

### 4.1 阶段 1：风格化模型（已可证）

设定：单一共同减害 m∈[m_min, m_max]，C 凸可微；U_g = −d_g + a_g m + t_g，t_g ≥ 0；预算 C(m)+Σ n_g t_g ≤ K；底线 U_g ≥ τ_g；目标 Σ n_g w_g U_g。记 A = Σ n_g a_g，r_g(m)=[τ_g+d_g−a_g m]_+，F_τ(m)=C(m)+Σ n_g r_g(m)（凸），m^0 为无底线最优，m^τ 为有底线最优。

审核结论：理论稿引理与反例正确；需显式写出的隐含假设：t_g 非负、无上限、组内均一；τ_g 可直接并入 d_g；第 2–3 节隐含 w_g ≡ 1。

- **命题 1（无底线）**：W_0(m) 凹，m^0 = min{m_S, m_K}，m_S 满足 Samuelson 条件 w̄ C'(m) = Σ n_g w_g a_g。
- **命题 2（降维）**：有底线问题等价于 max W_τ(m) s.t. F_τ(m) ≤ K，可行集为区间 [m_L, m_U]，m^τ = proj(m̂)，m̂ 满足广义 Samuelson 条件：仍受损群体的边际价值按 w̄ 计（每单位 m 释放补偿资金）。
- **命题 3（底线与减害水平）**：m^τ = min{m̂, m_U}，下端 m_L 永不绑定。**等权重时 m^τ ≤ m^0**，严格当且仅当 F_τ(m^0) > K ≥ K_min；机制纯粹是预算渠道，目标函数不变。**非等权重时可反转**：若受损群体权重低但 n_g a_g 大，底线使每单位 m 节省强制补偿，m̂ 上升。
- **命题 4（比较静态）**：m^τ 关于 K 非减且凹，K ≥ F_τ(m̂) 后为常数；关于 a_g 非减；等权时关于 d_g、τ_g 非增；关于受损群体 n_g 的符号依赖于处于预算约束区还是 Samuelson 区。
- **命题 5（price of fairness，等权）**：PoF = ∫_{m^τ}^{m^0} (A − C'(u)) du ≥ 0；若 μ ≤ C'' ≤ L 则 (μ/2)Δm² ≤ PoF ≤ (L/2)Δm²，Δm 由“补偿缺口” F_τ(m^0) − K 除以净边际保护成本 C' − Σ_H n_g a_g 控制。反例中 PoF = 1，下界取等。
- **命题 6（非绑定条件）**：K ≥ F_τ(m^0)，或 m_min ≥ max_g (d_g+τ_g)/a_g。
- **命题 7（线性成本与离散菜单）**：C 线性时为 LP，顶点上 m 取 {m_min, m_max, m_U, (d_h+τ_h)/a_h}；离散菜单为 MILP，含 0-1 背包，补偿项为模函数的凸函数因而超模，保护同一受损群体的选项之间呈互补。

与文献的关系：Bertsimas–Farias–Trichakis (OR 2011, MS 2012) 的 PoF 界针对福利函数族而非外生底线，不直接适用；Hooker–Williams (MS 2012) 的效用阈值与 Orgut et al. (IIE Trans 2016, EJOR 2018) 的“公平底线限制总吞吐”是最近的形式祖先，但都是**私有品分配**。本项目的新点是底线改变**公共品** m 的水平，两个子代理独立检索均未发现该陈述（标注为待新颖性审计）。

公平形式建议（阶段 1 二选一）：(a) 相对基线的底线 τ_g=0（即对增益的 leximin）配合以上命题；(b) 对增益的 α-公平福利，目标定理：m*(α) 关于 α 非增，且 K ≥ F_τ(m^u) 时对所有 α 都取功利水平，给出连续于 BFT 2012 的 PoF-α 曲线。

### 4.2 阶段 2：加入一个不确定性与一个信号

**语料校正**：pilot 与新语料中没有任何条款按“测得损害”触发社区付款；真实触发几乎全是完工/占用阶段 N（Cedar Rapids Google $400k/楼/年、QTS $300k/阶段/年、Middlesex 按开工/占用、Pima 按 Phase 1 CO）并配担保（Hermantown 125%）。因此把信号设为 **S = N**，d_g(N) 与义务 πN 同时随 N 缩放，第一阶段准备金 e 就是担保金额。

形式：阶段 1 选 (m, e, t⁰)，C(m)+e+Σ n_g t⁰_g ≤ K；观察 S；阶段 2 选 y_g(S) ≥ 0，Σ n_g y_g(S) ≤ e。底线改为条件期望底线 E[U_g|S] ≥ τ_g，或软底线罚 λ。未用准备金回流开发商（否则 e 的选择退化）。

- **P8**：阶段 2 值函数为右端仿射的 LP 值，联合凹；阶段 1 为凹规划。
- **P9（信号价值）**：软底线下信号越细福利越高；**硬条件底线下更多信息可严格降低城市福利**（塔性质：条件底线蕴含无条件底线，反之不然，信息制造义务）。这是一个可写入论文的设计命题，直接对应 Pima 式“第三方核验”条款的取舍。
- **P10（报童准备金）**：e* 为 R(m,S)=Σ n_g r_g(m,S) 的 λ/(w̄+λ) 分位数；R 关于 m 非增，故 e* 关于 m 非增：减害与准备金是替代品（Topkis）。Hermantown 的 125% 即一种分位数选择。
- **P11（阈值规则）**：E[d_g|S] 关于标量 S 单调（MLRP）时，y_g*(S) 在阈值 S_g* 以下为 0、以上非减；准备金不足时按固定优先序分配。
- 可借用：Rawls–Turnquist (TR-B 2010) 两阶段预置结构；El Housni–Goyal (MOR 2021) 仿射策略最优性，用于论证“每完工一栋付 X”的线性条款形式是近似最优的（作为**合同形式可解释性**而非新优化结果来写）；Avriel–Williams (OR 1970) 的 EVPI 作为信号价值的形式定义。
- 工具选择的第二条线：Lancaster 的“清洁能源目标 + 未达标付款”是 Roberts–Spence (1976) 的数量 + 罚价混合工具。可证：对有物理底线 R̄ 的指标数量工具占优，对可补偿指标价格/混合占优（Weitzman 1974 框架加城市福利目标；Kang arXiv 2026 给出仅有损害边界时的鲁棒版本）。

### 4.3 阶段 3：完整问题

多期 t=1..T；随机完工过程 N_t 与损害冲击 ξ_t；连续 x、离散菜单 z、替代履约路径（P02/P16 的析取）、按阶段付款配单栋与项目上限（P08/P10/P15）、两个付款人无连带（P05/P06）、担保 σ 与释放规则（P12）、按缺额的约定赔偿（P14）、暂停与等值替代状态（P17/P18）、财政净额（P09/P19）、缺水优先（P11）、检测选择 q_t（P07/P13）、诉讼托管与减免抵扣（Middlesex）。

可解性：确定性多期版本为 LP/MILP；固定信息结构下的随机版本为两/多阶段 SP，SAA + L-shaped 可解；监测选择导致决策依赖信息发现（Vayanos et al. MS 2025；Jin et al. 2026），需两阶段近似或仿射决策规则；策略性违约不属于 SP，留待第二篇引入激励约束。

### 4.4 文献定位表（每类只列最应读的）

| 原型 | 关键文献 | 借用什么 |
|---|---|---|
| 公平资源分配 | BFT OR 2011 / MS 2012；Hooker–Williams MS 2012；Chen–Hooker Ann OR 2023 综述；Manshadi et al. MS 2023；Orgut et al. 2016/2018 | PoF 证明几何；效用阈值的 MILP 表示；瓶颈群体论证 |
| 环境规制工具 | Weitzman 1974；Roberts–Spence 1976；Pizer 2002；Kang arXiv 2026；Drake et al. POM 2016 | 数量 vs 价格 vs 混合的比较优势公式 |
| 两阶段 SP/RO | Rawls–Turnquist TR-B 2010；El Housni–Goyal MOR 2021；Vayanos et al. MS 2025 | 预置结构；仿射 recourse；DDID |
| 检查/审计（去博弈） | Varas et al. REStud 2020 信息分支；Kim OR 2015；Fallah–Jordan EC 2024 | 周期审查；作为第二篇的激励版本 |
| 阶段承诺/实物期权 | Chronopoulos et al. JEDC 2015、EJOR 2011 | 按观测阶段的阈值付款 |
| 选址公平 | Marsh–Schilling 1994；Mostajabdaveh et al. IISE 2019；Lam et al. AAMAS 2024 | h_g 的距离衰减形式；Gini/EDE 目标 |
| PPP 绩效合同 | Zhu–Cui POMS（双层）；Kim–Cohen–Netessine MS 2007（博弈） | **空白**：无 INFORMS 论文以政府为唯一优化者设计绩效合同 |
| 数据中心与社区 | Wang (Yale 2026) 电价归宿；Han et al. arXiv 2412.06288 健康负担；ter Mors 2012 实物补偿偏好 | 校准 b_g、d_g；群体定义 |

### 4.5 新颖性主张与已知边界

可辩护：① 底线作用于公共品而非私有品；② 不可补偿底线下的工具选择置于城市福利目标；③ 条件性 CBA 条款作为带准备金的仿射决策规则（可解释性）；④ 硬条件底线下信息的负价值。**不新**：监测周期结果（Varas、Kim 已有）；PoF 界本身；两阶段预置结构。

---

## 5. 公平的引入

- 目标函数基本单位用**交叉单元**（距离带 × 人口统计），约束与报告用聚合矩阵，避免重叠群体重复计数（Kearns et al. 2018、Hébert-Johnson et al. 2018 的多群体公平类比）。
- 风格化模型：基线相对底线或 α-公平；完整模型：Kolm–Pollak / Atkinson EDE 福利（Horton et al. TR-B 2024 线性化；Ogryczak 2009 Pigou–Dalton 一致），保持凸性、尊重 Pareto 改进（Gini 不满足）、只有一个可辩护的厌恶参数。
- 数据：EJScreen 于 2025-02 下线（PEDP v2.3 重建）、CEJST 于 2025-01 下线（PEDP v2.1）、ACS 仍可用；Memphis 5 英里 25% 条例是距离带定向的现实先例（未核实）。

---

## 6. 偏好学习视角（讨论）

**“对齐”的三种定义**互不等价，必须先选：福利对齐（distortion，Boutilier 2015；Anshelevich 2018）、代表性对齐（core / EJR / priceability；Method of Equal Shares，Peters–Pierczyński–Skowron NeurIPS 2021；Peters–Skowron EC 2020 证明福利主义规则不满足 core）、感知公平（Rosenfeld–Talmon 2021 用户研究）。CBA 的自然选择是混合：受影响社区的比例代表 + 有界福利损失（Baychkov–Brill–Peters AAAI 2026 给 MES 的功利保证）。

**与 AI 对齐的联系**是真实的：RLHF 就是 Bradley–Terry 奖励学习 + 优化；Conitzer et al. ICML 2024、Ge et al. NeurIPS 2024、Gölz–Haghtalab–Yang 2025 已把 PB 的公理与 distortion 引入对齐。CBA 是“带硬预算的多元对齐”，可做的反向输出是：RLHF 式主动比较询问 + MES 式成本感知聚合。经济学侧用离散选择实验估计 v_g、a_g、w_g（Johnston et al. JAERE 2017），假设性偏差 2–3 倍需校正。

**高低成本问题**：若居民对高成本项 H 与低成本项 L 报告相似效用，预算下按 u/c 排序应选 L，Benade et al. (MS 2021) 的 value-for-money 排名正是引出该比值。三个警告：无成本信息的问卷可能根本没考虑成本，有成本信息又可能锚定；H 可能是阈值品，可加效用误定价；少数群体强烈偏好 H 时比例规则会资助 H。偏好匹配与福利最大化在报告有噪声或策略性时分离，方法必须声明目标并显式建模报告渠道。

与主线的接口：引出的 v_g、a_g、w_g 作为鲁棒参数进入第 3 节模型；比例约束转化为最低支出保证。可选 RQ：主动比例引出算法（有界 distortion）；learn-then-optimize 管线；带成本的公理化奖励学习。

---

## 7. 建议的时间分配

1. **最多时间：阶段 1 定理 + 决策变量抽象**。命题 1–7 已有证明骨架，两周内可写成完整节；同步用语料的 level-1 频率（非因果）支撑“为什么是这五类变量”。
2. **其次：语料收口到可辩护的“完整”**。OCR 三份扫描件、拿 Marysville 与 Cedar Rapids 全文、按议程日期扫 Legistar/Granicus；启动 ≥100 条双人标注并报告 α。语料的角色是**识别功能类型与合同形式**，不是估计参数。
3. **然后：阶段 2 以 S = N 与担保 e 为唯一新增机制**，避免同时引入损害信号、替代、连带责任。
4. 偏好学习只保留一段讨论与接口定义，不进入本篇。

## 附：子代理原始报告与提取文本

`reports/01_corpus.md`、`02_classification.md`、`03_or_modeling.md`、`04_fairness.md`（完整 1900 词）、`05_theory_review.md`、`06_preference.md`；原文提取 `pdftext/*.txt`（pima、desoto、frye、middlesex_cba、deforest、warrenton、frederick_cba_fas 等）。
