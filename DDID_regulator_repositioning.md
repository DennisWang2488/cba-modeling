# DDID 项目重定位：从"开发商选址"到"监管者电价设计"

日期：2026-09-05
用途：回应导师"不是应用驱动"的质疑；把 P1 保留为开发商行为模型，把客户改为 SCC / PUCO / FERC。

约定：
- 你给出的"已核实机构事实"照引不重推。
- 我新增的机构性事实标注 **[置信度：高/中/低]** 及来源。
- 全文不用 FERC Order 2023。

---

## 0. 先说结论（坦率版）

1. **重定位方向是对的，但"缺口"比你想的小一半。** "监管者上层 + 用户响应下层的 bilevel 电价设计"在 prosumer 网络电价文献里已经做了近十年，而且已经带分配公平考量；"押金 + 退出费筛选事后才知道自己类型的买家"在经济学里是 Courty–Li (2000) 的 sequential screening。你真正独占的只有一个东西：**下层是一个带成本、决策依赖、集合值信息（DDID）的鲁棒问题，上层用风险度量（CVaR）对第三方群体做公平聚合**。论文要卖的就是这一层，别把 bilevel 或 α-fairness 本身当贡献。
2. **可处理的重构只有一种：把 θ 网格化 + 价值函数（value-function）枚举。** KKT 对整数下层不可用；隐式微分只能在 w* 不翻转的局部区域内用，可以做敏感性分析，不能做全局设计。不要在提案里把 cvxpylayers 讲成主引擎。
3. **最能证的定理是"鲁棒开发商的保守性把信息噪声转化为谨慎"**：对固定 θ，非大负荷群体的搁浅成本暴露在 ε 上逐点（因此在任何一致风险度量下）单调不增。这是反直觉的、可证的、和 CVaR 天然衔接。"提高研究费改善公平聚合"的结果依赖 VoI 在开发商类型上的 single-crossing，先数值验证再证。
4. **数据上最强的辩护是 AEP Ohio 的前后对比**（12,219 MW 电价前签约 vs 5,642 MW 电价后签约，13,022.7 MW 付费研究），Dominion GS-5 要 2027-01-01 才生效，还没有"后"。

---

## 1. 文献核查

### (a) 大负荷 / 接入电价的 bilevel 或 Stackelberg 模型

| 文献 | 一句话贡献 | 是否已做你要做的事 |
|---|---|---|
| Schittekatte, Momber & Meeus (2018), *Energy Economics*, "Future-proof tariff design: recovering sunk grid costs in a world where consumers are pushing back" | DSO（上层）设计网络电价，prosumer（下层）以 PV/电池响应；明确讨论主动用户对被动用户的成本转移（公平） | **部分已做**：监管者-用户 bilevel + 分配公平已经有了。没有：大负荷、信息获取、鲁棒下层、合同/退出条款 |
| Schittekatte & Meeus (2020), *Energy Journal* 41(5), "Least-cost distribution network tariff design in theory and practice" | 同框架的方法论综述与实践对照 | 同上 |
| Askeland, Backe, Bjarghov & Korpås (2021), *Energy Economics*（bilevel 局部市场与电网电价）**[置信度：中，凭记忆]** | 电价设计 + 用户投资响应的 bilevel | 同上，规模更小 |
| arXiv 2510.20805 (2025) "Strategic Data Center Load Shifting" | 数据中心为上层、市场出清为下层的 bilevel，研究空间套利与输电价值 | 否：运行层面，不是电价设计，没有监管者 |
| arXiv 2606.26328 (2026) bilevel data center–grid coordination with DLMPs | 配电网三相 DLMP 下的数据中心调度 bilevel | 否：运行层面 |
| E3 (May 2026) *Large Load Tariff Whitepaper*（已通读）**[置信度：高]** | 对一个 25 MW 假想数据中心在 Dominion GS-4/GS-5、Georgia PLL-18、ComEd、Oncor 下做自下而上账单基准 | 否：纯账单计算，无行为响应、无搁浅成本模拟、无群体分配。注意其 Table 1 列 GS-5 "minimum capacity factor 75%"，与你给的 85% T&D / 60% 发电不同；以 SCC PUR-2025-00058 Final Order 为准，但见导师前查一遍 tariff sheet |
| LBNL (Jan 2025) *Electricity Rate Designs for Large Loads* | 大负荷电价设计要素的描述性综述 | 否 |
| Brattle (June 2026) for Alliant, *Potential Impacts of Large Loads on Electricity Prices* **[置信度：中，未通读]** | 大负荷对零售价格影响的情景模拟 | 否：无策略响应 |
| Beck, Ljubić & Schmidt (2023), *EJOR* 311(2):401–426, "A survey on bilevel optimization under uncertainty" | 综述：上下层数据不确定、下层鲁棒、悲观/乐观、近优下层解 | 不是应用论文，但**是你第 2 题重构的方法依据**（下层为鲁棒问题的 bilevel 归类于此） |

**结论 (a)**：没有任何论文让监管者选择 (研究费, 押金, 最低收费比例, 合同期, 退出费, 附加费) 并以内生信息获取的开发商为下层。但"带公平的 bilevel 电价设计"不是空白，你必须把新意压在信息结构上。

### (b) 电力成本在用户类别间分摊的公平性

| 文献 | 一句话贡献 | 是否已做 |
|---|---|---|
| Bonbright (1961) 及 embedded cost-of-service 分类分摊 | 监管者现行的"公平"机制：按 allocator 把 revenue requirement 分到各 rate class | **这是在位方法**。监管者不缺公平概念，缺的是前瞻性的**风险**分配 |
| Borenstein, Fowlie & Sallee (2021), Energy Institute WP 314 | 加州住宅电价的分配后果，效率与公平改革 | 否：住宅侧、无战略进入者 |
| Burger, Knittel, Pérez-Arriaga, Schneider & vom Scheidt (2020), *Energy Journal* 41(1) | 住宅电价设计的效率与分配效应；固定费设计可缓解分配冲击 | 否：同上 |
| Martin & Peskoe (2025), Harvard ELI, *Extracting Profits from the Public* | 审阅近 50 个监管程序，记录数据中心成本转移到公众的机制 | 否：法律/制度分析，无模型，但**是你问题陈述最好的引文** |
| JLARC Report 598 (Dec 2024)，E3 为其做的类别分摊与住宅账单情景 | 确定性情景下的类别分摊与搁浅风险 | 否：无行为、无优化，但提供 allocator 与基准 |
| Zolezzi & Rudnick (2002), *IEEE TPWRS*; Junqueira et al. (2007), *IEEE TPWRS*（Aumann–Shapley） | 合作博弈（Shapley/nucleolus）分摊输电成本 | 否：事后分摊，没有事前筛选与策略进入 |
| arXiv 2403.15616 "Balancing Fairness and Efficiency in Energy Resource Allocations"; arXiv 2604.27669 (2026) "Fairness for distribution network operations and planning"; arXiv 2510.22321 能源社区 Nash bargaining/Shapley | α-fairness、Nash bargaining、price of fairness 在能源资源分配中的应用与综述 | 否：分配的是资源或收益，不是**搁浅成本风险**，也没有监管者电价杠杆 |

**结论 (b)**：把 α-fairness / Nash / maximin 套到三个用户群上是直接移植，单独不构成贡献。能构成贡献的是：公平的对象是 **CVaR 度量的风险暴露**（而不是实现成本），且风险由下层 DDID 行为内生决定。这恰好用到你博士论文的工具。

### (c) 针对投机性接入申请的筛选 / 押金机制

| 文献 | 一句话贡献 | 是否已做 |
|---|---|---|
| Courty & Li (2000), *REStud* 67(4), "Sequential Screening" | 买家签约后才知道自己的估值，退款/违约条款菜单可以筛选类型 | **抽象层面已做**：押金 + 退出费 = 退款合同。你的差异：信息是有成本、决策依赖、集合值（鲁棒）的，且委托人关心第三方群体而非自己的收入 |
| Johnston, Liu & Yang (2023, NBER w31946; 2024 更新), "An Empirical Analysis of the Interconnection Queue" | 发电侧排队的结构计量模型；反事实：统一入场费或替代排队机制提高完工容量 | **最近的实证表亲**：他们用漏斗矩校准结构模型，你应照搬这个校准思路。差异：发电不是负荷；计量而非鲁棒优化。注：你记的 Gonzales–Ito–Reguant 是 2023 年市场整合投资效应的论文，不是排队论文 |
| LBNL *Queued Up 2025* | 2000–2019 申请容量仅 13% 投运、77% 撤回 **[置信度：高]** | 描述性；给你先验 |
| E3 (Dec 2025) *Forecasting Large Loads*; RMI (2025/26) 负荷预测不确定性工具 | 从业者建议：只用已验证负荷做预测、分情景测试 | 否 |
| MISO DPP 改革（2024 起押金翻倍 + 自动撤回罚金）**[置信度：中]** | 发电侧的实务类比 | 否 |
| FERC 2026-06-18 §206 show-cause 命令（Bracewell 摘要）**[置信度：高]** | 要求六个 RTO 就研究流程、成本分摊透明、共址、灵活负荷给出说明；正文回复 8 月 17 日，资源充裕度报告 7 月 20 日；**未提出任何具体押金/罚金参数** | 否，这正是你的空间 |

DDID 方法侧（你已知，列出便于引用）：Vayanos, Georghiou & Yu (*Management Science*, 2025; arXiv 2004.08490)；Paradiso, Georghiou, Dabia & Tönissen (*IJOC* 37(6), 2025) 精确与近似方案；DRO-DDID (*Math Programming*, 2026; arXiv 2404.05900)；组合 DDID (OJMO 2024)；robust selection with information discovery (arXiv 2501.02510)。检索 "decision-dependent information discovery" + bilevel/Stackelberg/mechanism design **无命中** [置信度：中，未穷尽 arXiv]。

**结论 (c)**：缺口真实存在但比你想的窄："有成本内生信息 + 鲁棒偏好 + 分配目标"的筛选没人做过；"押金筛选"本身有 25 年历史。

---

## 2. 监管者的上层问题（沿用 P1 记号）

### 2.1 记号

- 群体 k ∈ K = {L, R, P}：L 大负荷用户（开发商），R 现有住宅与小商业，P 低收入 / 高能源负担家庭（P ⊂ R 但单列，因为 Oregon 的附加费只流向 P）。
- 电价参数 θ = (θ_f, θ_L, θ_m, θ_T, θ_x, θ_s) ∈ Θ：研究费表、押金/抵押、最低收费比例、合同期、退出费规则、附加费。
- 开发商 j ∈ J，类型 τ_j（项目真实落地概率、项目价值尺度）。每个 j 解 P1(θ)：

  min_{w,q} c₀(w,q; θ_f, θ_L) + max_{ξ̄} min_{y} max_{ξ∈Ξ(w,s)} C(y, ξ; θ_m, θ_T, θ_x, θ_s)

  其中 y = (z, q̂) 是对信号 s 的决策规则；Π_i 由 (θ_m, θ_T, θ_x) 决定，V_i 含 θ_s。记响应 (w*_j(θ), q*_j(θ), y*_j(θ; s))。K-adaptability 给出的 y* 是有限个应急方案，所以上层评估 y*(s) 是查表，不需要再解优化。

- 监管者的不确定性与开发商不同：开发商对 ξ 取最坏情况，监管者对 ξ = (ξ_1,…,ξ_n, ξ_D) 取分布 P（或自己的模糊集），并对每个群体用风险度量 ρ_k（CVaR_β）。注意 ξ_D 对所有 j 共同，这产生跨开发商相关的搁浅成本，是 CVaR 而不是期望的理由。

### 2.2 群体成本函数

对给定 (θ, w*, y*, ξ)：

- 公用事业投资：ESA 站点 i 触发升级 C_i(q̂_i)。实现负荷 ℓ_i = ℓ_i(q̂_i, ξ_D)。
- 开发商支付 P_j(θ, w*, y*, ξ) = 研究费与押金 + 最低收费 m·q̂·r·min(T, 实际留存期) + 退出费 + 附加费 + 已支付的升级费。
- 未回收残差 Res(θ, ·, ξ) = Σ_i C_i(q̂_i) + 研究成本 − Σ_j P_j。JLARC 的类别 allocator a_k 把残差分到 R、P（a_L 对 L 通常为 0，因为 L 已按合同付费）。
- 有益负荷项 B(θ, ·, ξ)：高负荷因子的新负荷摊薄固定成本，JLARC 已指出目前未观察到成本转移。**不加这一项模型会系统性偏向最大筛选**，审稿人一定问。

  g_L = Σ_j [ c₀ + Π_j + 附加费 − V_j ]（开发商净负担，或写成负剩余）
  g_R = a_R · Res − a_R · B
  g_P = a_P · Res − a_P · B − S(θ_s, ℓ) / |P|，其中 S 为附加费收入（Oregon Schedule 111）

### 2.3 公平聚合与上层问题

取分歧点 d_k = ρ_k[g_k(θ⁰, ·)]，θ⁰ 为现状电价（Dominion 为 GS-4；AEP 为 DCT 前 60% ratchet）。这让 Nash bargaining 的分歧点有真实制度含义。定义群体收益 u_k(θ) = d_k − ρ_k[ g_k(θ, w*(θ), y*(θ;·), ξ) ]。

  max_{θ∈Θ}  F_α(u(θ))
  s.t.  (w*_j, q*_j, y*_j) ∈ argmin P1_j(θ), ∀j
        Σ_j E[ z*_j ] · q̂ ≥ Z_min      （参与约束：不能把投资全赶走，这是政治约束）
        收入充足性、法定上下界 θ ∈ Θ

F_α：α = 0 功利、α = 1 Nash（Σ log u_k）、α → ∞ maximin（min_k u_k / d_k）。

### 2.4 哪种重构可行

| 重构 | 判断 |
|---|---|
| KKT | **不可行**。下层有二元 w, z；固定 w 后的内层是决策依赖不确定集 Ξ(w,s) 上的鲁棒 LP，Vayanos et al. 的重构本身是带 big-M 的 MILP，整体没有 KKT |
| 价值函数 + θ 网格枚举 | **唯一可用的主引擎**。Θ 天然离散：θ_m ∈ {60, 75, 85, 90}%，θ_T ∈ {10, 12, 14, 15, 20, 30}，θ_x ∈ {1, 2, 3 年最低费, 剩余义务}，θ_f 三档，θ_s ∈ {0, 1¢}。|Θ| 约 10³，开发商类型约 10 个，10⁴ 个 P1 MILP，每个已有 K-adaptability 求解器，可并行。上层就是对每个 θ 做 Monte Carlo 评估 + 取 F_α 最优。价值函数约束 C_j ≤ φ_j(θ) 用于处理下层多解：建议取悲观（对监管者最坏）的 tie-breaking，Beck et al. (2023) 有讨论 |
| 隐式微分 | **只能做局部敏感性**。固定 w* 后，对连续分量 (θ_L, θ_m, θ_s) 可通过 cvxpylayers 对内层鲁棒 LP 求导，得到 ∂u_k/∂θ 在当前 w-区域内的梯度。但 w* 随 θ 离散翻转，F_α 分段。用途：在枚举得到的最优 θ 附近给监管者"每提高 1 个百分点最低收费，各群体 CVaR 变化多少"的表。别把它讲成设计引擎 |

---

## 3. 值得证的理论结果

### 命题 A（推荐主证）：鲁棒开发商下搁浅成本暴露在 ε 上逐点单调

设定：盒式不确定集 Ξ_i(s_i, ε_i) = [s_i − ε_i, s_i + ε_i]；Π_i 与 C_i 在 q̂_i 上单调、跨站点可分；开发商在 CLOA 阶段的签约规则由内层鲁棒问题给出。

断言：对固定 θ 与任一 ξ 的实现，若 ε' ≥ ε（逐分量），则签约集合 {i : z*_i(s; ε') = 1} ⊆ {i : z*_i(s; ε) = 1}，从而 Res(θ, ·, ξ; ε') ≤ Res(θ, ·, ξ; ε)。因为不等式对每个 ξ 逐点成立，对任何单调风险度量（CVaR、期望、最坏情况）都成立：ρ_R, ρ_P 在 ε 上单调不增。同时被放弃的项目价值单调不减，所以 u_L 在 ε 上单调不增。

证明路线：Ξ(w,s) 在 ε 上集合单调 ⇒ 内层 max 逐点单调 ⇒ 签约的鲁棒判据 min_z max_ξ 满足 Topkis 意义的 single-crossing（对 z_i ∈ {0,1} 只需两点比较）⇒ 签约集合单调收缩。研究决策 w 的部分：更大的 ε 降低信息价值，w* 的支持也收缩（需要 c₀ 在 w 上可加，P1 已满足）。

意义：**信息质量对公平的效应方向取决于谁承担错误**。鲁棒开发商把噪声转化为谨慎，噪声保护了 R、P，伤害 L。这给监管者第二个杠杆：研究深度（Dominion 9–12 个月）本身是分配工具。这个结果反直觉、可证、和期望值模型的结论相反（期望值开发商在噪声下会犯更多两类错误）——也就是你必须保留 DDID 结构的理由。

### 命题 B（有趣但有风险，先数值再证）：提高研究费改善公平聚合的条件

设开发商类型 τ 的单站信息价值 VoI_τ,i(ε; θ) 在 τ 上满足 single-crossing（认真的开发商更愿意为信息付费）。则提高 θ_f 先淘汰低 τ 类型，∂ρ_R/∂θ_f ≤ 0，∂ρ_L/∂θ_f ≥ 0。于是存在阈值 α̂，使得 α ≥ α̂ 时 dF_α/dθ_f > 0；在 maximin 下应提高研究费直到 L 成为最差群体。

风险点：single-crossing 可能不成立。P1 里"投机"恰恰表现为在低费用下研究很多站点，投机者对**便宜的**信息估值可能更高（组合期权价值）。这是 DDID 特有的微妙之处，也可能变成一个更好的结果："研究费是筛选工具当且仅当 ε 足够小"。先在 AEP 校准实例上画 VoI_τ(θ_f) 曲线再决定证哪个版本。

---

## 4. θ 分量与三套真实电价参数的映射

| θ 分量 | Dominion GS-5（Virginia, PJM） | AEP Ohio DCT | PGE Schedule 96（Oregon） |
|---|---|---|---|
| 适用门槛 | ≥ 25 MW **[高，E3 Table 1]** | > 25 MW **[高]** | > 20 MW；≥ 100 MW 触发附加费 **[高，Utility Dive / OPUC]** |
| θ_f 研究费 | 由 $250k ELOA 押金覆盖研究（已核实） | $10k / $50k / $100k 按 MW 档（已核实；档位断点需在 PUCO 24-508-EL-ATA 确认） | **未找到**，应在 Rule I（New Connections, Line Extensions, System Upgrades）内 **[低，未核实]** |
| θ_L 押金 / 抵押 | ELOA $250k；ESA 阶段约 $1.5M/MW 抵押；CLOA 取消 = 补偿 Dominion（已核实） | ESA/LOA 签署后提供 security（金额未在公开来源找到）**[中]** | **未核实** |
| θ_m 最低收费比例 | 85% T&D / 60% 发电（已核实；E3 表列 75%，需对账） | 85%，4 年 ramp 后（已核实） | 90%，发电与输电 **[高]** |
| θ_T 合同期 | 14 年（已核实） | 12 年，含 4 年 ramp **[高]** | 10 年起，随规模递增至 30 年（≥ 220 MW）**[高]** |
| θ_x 退出费 | GS-5 exit fee（已核实存在，公式按 Final Order） | 3 年最低费（已核实） | 剩余需量义务 + 未摊销的新配电投资 **[高]** |
| θ_s 附加费 | 0 | 0 | 1¢/kWh，≥ 100 MW，进入 Schedule 111 Targeted Energy Support Program；资金管理方式留待后续程序（OPUC 员工报告 2026-07-01）**[高]** |
| 升级成本责任 | GS-5 / CIAC | 取消或延迟 > 12 个月则 100% 补偿（已核实） | 100% 配电升级由用户承担 **[高]** |
| ε 的制度对应（研究深度 / 时长） | 9–12 个月 ELOA 研究返回 (基础设施、通电日期、成本估计)（已核实） | service plan 后 60 天签约窗口（是决策窗口，不是研究时长；研究时长未核实） | 未核实 |
| P1 中 s 到 y 的时间窗（建议新增 θ_w） | CLOA 90 + 90 天 | 60 天 | 未核实 |
| 生效 | 2027-01-01 **[高，E3]** | 2025-07-23 **[高]** | 2026-07-08，数据中心类平均涨价 29%，住宅降 1.3% **[高，OPUC 员工报告]** |

其他可作为第四套参数的：Pennsylvania PUC 2026-04-30 / 05-13 示范电价框架（自愿；> 50 MW 单体或 100 MW 合计；"but-for" 升级成本标准；允许自建）**[高]**。PG&E Rule 30（已核实）适合作为"申请人预付输电"的极端对照。

---

## 5. 导师 pitch（一页，四节，无公式；英文版供直接使用）

**1. Who the client is**
A state utility commission staff team, concretely Virginia SCC (Case PUR-2026-00011) or PUCO (extension of the AEP Ohio Data Center Tariff statewide, House bill introduced March 2026), and secondarily FERC and PJM, which must respond to FERC's June 18, 2026 show-cause orders on large-load tariffs. The client is not the developer. The developer already has consultants. The regulator has no one modeling how developers will react to the terms the regulator is about to set.

**2. What decision they must make in 2026–2027**
Whether to keep, tighten, or copy a specific vector of contract terms for loads above 20–25 MW: the study fee and deposit, the minimum-charge percentage (60%, 85%, or 90%), the contract length (12, 14, or up to 30 years), the exit-fee formula, and whether to add an Oregon-style surcharge that funds low-income programs. Every one of these has a live docket. Dominion's GS-5 takes effect January 1, 2027. Oregon's Schedule 96 took effect July 8, 2026. Pennsylvania's model tariff is voluntary and utilities are deciding whether to adopt it. RTO responses to FERC were due August 17, 2026 and compliance filings will follow.

**3. What they currently use to make it**
Embedded cost-of-service studies that allocate realized costs to classes after the fact; utility-supplied bill-impact spreadsheets of the E3 type that compute what one hypothetical data center pays under each tariff; cross-state benchmarking from tariff trackers; and settlement negotiation. None of these predicts how the pipeline changes when terms change. The live dispute in Ohio shows the gap: AEP tells PUCO the tariff "is working" because binding contracts fell from 30 GW of requests to 5.6 GW, while the Ohio Manufacturers' Association says the remaining 13 GW in study is still inflated by roughly 3.3 GW. Both sides argue about a counterfactual funnel that nobody has a model for.

**4. What this model gives them that they do not have**
A behavioral model of the developer as a decision-maker who pays to learn about sites, learns imperfectly, and only then decides whether to sign, calibrated so that it reproduces the observed funnels at AEP Ohio and Dominion. On top of it, a regulator's problem that asks, for each candidate set of terms, how stranded-cost risk and cost-shift risk are split among large-load customers, existing residential and small-commercial ratepayers, and low-income households, measured as tail risk rather than average cost, and scored by an explicit fairness criterion the commission can choose. The outputs are tables a staff witness can put in testimony: the predicted funnel under each term set, the tail exposure of each group, and the term set that is best under each fairness standard. One result is already provable and counterintuitive: because developers behave conservatively under uncertainty, coarser site studies reduce ratepayer exposure and shift the cost of uncertainty onto developers, which means study depth is itself a distributional instrument, not just an engineering choice.

---

## 6. 实验数据

### 6.1 需要什么

1. 漏斗各阶段容量（请求 → 付费研究 → 有约束合同 → 投运）及时间戳。
2. 三套 θ 的真实参数（第 4 节）。
3. 类别 allocator 与 revenue requirement 基线（把残差分到 R、P）。
4. 站点级 ξ_i：升级成本、通电日期；ε_i：研究误差。
5. 开发商类型分布：项目价值 V、落地概率、站点组合规模。
6. 合同后需求 ξ_D 的分布及跨站点相关性。
7. 低收入群体规模与能源负担基线。

### 6.2 公开可得

| 项 | 来源 | 置信度 |
|---|---|---|
| Dominion 存量：30.1 GW ELOA / 7.1 GW CLOA / 9.8 GW ESA（2025-07），对比 16.6 GW 2046 预测 | Manual 19 Attachment B (Jan 2026)（已核实） | 已核实 |
| AEP Ohio：30,000 MW 请求 → 13,022.7 MW 付费研究 → 5,642 MW 电价后签约（截至 2026-02-12）；另有 12,219 MW 电价前签约；合计 17,861 MW，2035 年前逐步投运；系统峰值约 8,000–10,500 MW | AEP Ohio 新闻稿（2026-02） | 高 |
| OMA 反驳：PJM 预测中至少 3.3 GW 高估；ratchet 从 60% 提到 85% | Utility Dive (2026-02) | 高 |
| 三套电价参数 | 第 4 节 | 见表 |
| 类别分摊与住宅账单情景 | JLARC 598 及 E3 附录（已核实） | 已核实 |
| 发电侧漏斗先验：13% 投运 / 77% 撤回 | LBNL Queued Up 2025 | 高 |
| 大负荷电价参数分布：77 份 filing，33 份有数值最低账单，均值约 80% | DELTa 数据库 2026-03-31 更新（CoBank 报道） | 中 |
| 类别销售、用户数、收入 | EIA-861、FERC Form 1 | 高 |
| 升级单位成本 | 公用事业 IRP、SCC/PUCO 案卷中的成本估计 | 中 |
| 低收入 / 能源负担 | ACS、LIHEAP、Oregon Schedule 111 设计文件 | 高 |

### 6.3 必须合成

- 站点级 ξ_i 与 ε_i（没有任何公开的站点级研究结果）。
- 开发商类型分布与项目价值 V_i。
- ξ_D 的分布与相关结构。
- Dominion 的"电价后"漏斗（GS-5 尚未生效）。

### 6.4 对 OR 审稿人的辩护

1. **矩匹配校准**：合成分布的参数由"P1 聚合后重现观察到的阶段比率"确定（方法与 Johnston–Liu–Yang 一致），报告拟合的矩与残差。
2. **承认识别不足**：多组 (ε, V) 能重现同一个漏斗。不要报点估计，报识别集；主结果写成对 θ 的比较静态而非点预测。
3. **跨公用事业外推检验**：在 AEP Ohio 校准，预测 Dominion 的 ELOA/CLOA/ESA 比率（或反向）。这是最有说服力的一条。
4. **存量 vs 流量**：Dominion 的 30.1/7.1/9.8 GW 是某一时点的存量，不是单一队列的流量，存在删失（ELOA 仍在研究中）。要么建模为稳态，要么用 AEP 的时间序列（PUCO 案卷有季度更新）。
5. **有益负荷项**：必须包含并做敏感性，否则最优解退化为"最大筛选"。
6. **唯一的准自然实验**是 AEP Ohio 电价前后（60% → 85% ratchet，加退出费与研究费）。把它作为模型的第一个验证目标，然后再做反事实。
7. **鲁棒 vs 期望值**：作为消融，同时跑一个期望值开发商，展示命题 A 的方向在期望值模型下反转。这直接回答"为什么不用简单模型"。

---

## 附：核实来源

- FERC show-cause：Bracewell 摘要（2026-06）；McGuireWoods、Akin、RMI 摘要。
- Oregon：OPUC Order 26-154（2026-05-07）；OPUC 员工报告 UM 2377 / Advice 26-24（2026-07-01）；Utility Dive（2026-05）。
- AEP Ohio：AEP Ohio 新闻稿（2026-02）；Utility Dive（2026-02）；Ohio Capital Journal（2026-02-20）。
- Pennsylvania：PA PUC 新闻稿 2026-04-30 与 2026-05-13；Utility Dive。
- E3 Large Load Tariff Whitepaper（2026-05）：已下载通读。
- 文献：Schittekatte et al. 2018；Schittekatte & Meeus 2020；Beck, Ljubić & Schmidt 2023；Johnston, Liu & Yang 2023；Courty & Li 2000；Borenstein, Fowlie & Sallee 2021；Burger et al. 2020；Martin & Peskoe 2025；Vayanos, Georghiou & Yu 2025；Paradiso et al. 2025；LBNL Queued Up 2025。
