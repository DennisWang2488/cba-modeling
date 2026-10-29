---
title: "和导师讲 α 模型：动机、justification、讲法"
date: 2026-10-29
---

# 0. 一句话定位

**这是一篇 OR/OM social-impact 的应用文章：用一个最小的信任状态 α，把"过程质量"变成可计算的量，解释 clause data 里的两个 pattern，并给 county 一组关于过程规则（谁出研究、承诺用什么形式、核查谁付钱）的 managerial insight。** 不做 contract design：county 的变量全部是 dataset 里已经编码的条款类型，我们比较的是观察到的配置，不推导最优机制。

# 1. 为什么从 α 开始（讲给导师的顺序）

先讲数据，再讲 α。导师提出 α 是因为那篇"consent is now the problem"的文章；我们的 dataset 恰好给出了 α 为什么重要的制度原因。

**Pattern 1：承诺大多不可核实。** 3,572 条编码语句里 3,208 条 `verification = none_stated`；有核查的只有 self_report 186、city_inspection 65、third_party 62、plan_approval 51。核查集中在两个 gate（plan approval、CO），运营期的重复核查只有 38 个 topic×project 对里的 12 个。

**Pattern 2：社区不能执行。** 24 份文件里 15 份明确排除 third-party beneficiaries；补救链是 notice → cure（15–60 天）→ lawsuit，只有 county 能走。De Soto 里 developer 可以用 specific performance 逼 city 守 freeze，city 不能逼 developer 建。

这两个 pattern 合起来说明：**CBA 里的大部分承诺，社区只能选择信或不信。** 承诺值多少，取决于社区对 developer 兑现的信心。这就是 α 的位置——不是我们想加一个 trust 变量，是数据说承诺的价值本来就依赖一个 credence。

然后再接 Frederick：9 月 1 日开价约 $110M，9 月 14 日被 County Executive 拒绝，公告引用公众意见。钱开出来了，principal 在反对下拒绝了。这是 α 的第二个 channel：它决定过程快慢、成本高低。

# 2. α 的定义，以及怎么 justify

**定义**：α ∈ [0,1] 是社区对 developer 所说（关于影响的 claims）与所承诺（CBA 里的 promises）会兑现的采信程度。它是一个 state：初值 α₀ 外生，被两类可观察行动抬高——研究来源（self / third-party / county）和承诺形式（无担保 / bond、LOC、escrow）。

**两条 channel，都来自导师 10/15 的原始 prompt**：

1. Drafting 阶段：adaptive（运营期才兑现、无核查）的承诺 b，社区按 q = α + (1−α)λ 折现，λ 是 fallback（cure、remedy、security）能兜底的概率。Verified 的 upfront 部分 w₀ 按面值算。这是 v0.1–v0.4 那条线。
2. Pre-agreement / review 阶段：α 决定反对强度 r，r 是 county（听证、诉讼、选举）和 developer（延迟）的成本。这是 10/28 那条线。

**预期质疑：α 没有微观基础。** 回答：对，它是 reduced-form。应用文章的办法是锚到实证文献，不是补贝叶斯推导。两支：risk communication 里的 source trust（同一份信息，来源不同采信不同——Siegrist & Cvetkovich 2000, Risk Analysis；Slovic 1993）；NIMBY 补偿的 crowding-out（Frey & Oberholzer-Gee 1997 AER）。p_M = (1−α)p₀ + α·p̂ 是"部分采信"的最简单写法。如果导师想要微观基础，那是另一篇文章（α 作为对 developer type 的 belief，signaling），审稿人和期刊都会换。今天要他明确不走那条路。

**预期质疑：α 不就是 noise 吗？** 回答：noise 是信号的属性，外生；α 是接收方的属性，被行动改变、跨 stage 携带、同时作用在信息和承诺上。可检验的区别：同一份研究，在不同历史下效果不同。

# 3. 模型每个部件的 motivation 和条款锚点

讲模型时按这张表讲，每个部件说一句"为什么有它、数据里对应什么"。不要讲推导。

| 部件 | 现实对应 | 数据锚点 |
|---|---|---|
| 需求 X、gap G | 55 dBA 标准、实际需要的缓解量 | Loudoun III.E（base model 已有） |
| 研究来源 σ ∈ {无, self, third-party, county} | 谁出的 study | `verification` 字段五个取值 |
| upfront 核实部分 w₀ | plan approval 时检查的措施 | `plan_approval` 51 条；Loudoun bond before site plan |
| adaptive 承诺 b | 运营期才兑现的付款/纠正/in-kind | F8 contingent rows；Frederick 4.5.A 学校款；Lancaster clean-energy fund |
| 承诺形式 κ ∈ {无, 担保} | bond / letter of credit / escrow | DeForest 退役 bond；Hermantown LOC；Lancaster LOC；**Middlesex-019：legal challenges 期间 incremental payments 进 escrow** |
| fallback 有效性 λ | cure + remedy 能不能兜底 | F3 enforcement rungs；cure 15–60 天；15/24 无 third-party beneficiary |
| county 的工具 m₀, σ̲, κ̲, τ | 要求什么措施、什么研究、什么担保、多长 cure | 全部是编码字段 |
| 反对 r 和 county 成本 ℓ_C·r | 听证、诉讼、公投、选举 | 公开记录：Frederick 拒绝与暂停、Prince William rezoning 被法院撤销（待核实） |
| 社区福利 W_M | 实际危害、实际到账的补偿和保护 | **目前模型里没有，必须加** |

Middlesex-019 值得单独讲：它是 dataset 里直接把"社区反对"（诉讼）和"承诺形式"（escrow）连起来的条款，两条 channel 在同一句话里。

# 4. 现在有的结果，以及哪些是标准的

按 CLAUDE.md 的要求，对导师要 blunt。

**站得住、值得讲的：**

- 补偿溢价：固定信号下让社区接受所需的 T 随 1/α 增长，α → 0 时任何有限 T 都不够。一行公式，直接回答"钱为什么不够"。
- 面值膨胀（v0.2）：固定保护目标下，adaptive 承诺的面值要写成 P̄/q，期望短缺 P̄(1−q)。这和 Frederick 大数额 + 大量 contingent 条款的结构一致。
- 替代效应（10/28）：固定行动时加钱不会增加反对（证明了）；但 developer 重新优化后，加钱让项目在软承诺下就能过 county 的门槛，于是撤掉 escrow，county 批了、社区不接受。这是"approval ≠ acceptance"的机制。
- 谁的约束 bind 决定节约归属（v0.3）：county 做 principal 时信任带来的成本节约转化为社区保护；developer 做最小成本优化时社区只拿 reservation。

**标准的、不能当贡献的：**

- Prop 1（developer 的 newsvendor 条件）、Prop 2（principal 推到参与约束）——base model 自己已经标了。
- v0.1 的 Prop 1（q 改变 upfront/adaptive 组成）是 LP 的 corner。
- 10/28 的 waiting 被支配、三种承诺情况分析——教科书。
- 九段式 m* 表——离散菜单的伪影。

**依赖一个参数的：** 10/28 所有反转都来自 ℓ_D ≪ ℓ_C（developer 不在乎反对、county 很在乎）。要变成有名字的参数做 sensitivity，否则是插图不是结果。

# 5. 太简单还是太复杂：处理原则和清单

**原则：每个部件对应一个条款类型或一个公开记录里的行动；对应不上的删。** 这是 CLAUDE.md 的标准，也是应用文章审稿人的标准。

删：
- e = 2 "developer 出资、county 委托独立研究"——两个案例都没出现。现实是 county 用法规强制 applicant 付费的研究（Frederick Bill 25-05），那是 county 的 σ̲，模型已经有。
- 内生 m* 的九段表。
- 两种研究信息量相同的假设——保留为 robustness，不做主文。

加：
- 社区福利 W_M。没有它，模型只能说 county 怎么做对 county 好。核心表应该是：每种过程规则下 W_C 和 W_M 各多少，标出两者推荐不同规则的区域。
- 担保 κ 的真实效果：κ = 担保时 λ 上升（fallback 变有效）。这在动态和冻结两组都要保留，否则冻结对照里担保是 by construction 无用的。
- ℓ_D/ℓ_C 作为显式参数。

推迟：
- Waiting（信息版）。Frederick 的暂停动机公开记录分不清，不要拿它当例子。
- Stage 3 的 α 更新，先当 terminal value。
- 多群体 α_j。v0.4 已经算了两组分配，放附录。

主文的模型应该是：σ ∈ {self, third}，κ ∈ {无, 担保}，w₀ 和 b 两种承诺，county 选 (σ̲, κ̲) 然后批/停。三个公式讲清楚：p_M（信任过滤信息）、P^cred = w₀ + q·b（信任折现承诺）、U_C = ωW_M + Φ − ℓ_C·r（反对进审批）。

# 6. 为什么这不是 contract design

导师会问。准备好的回答：

- 我们不解最优机制。T 给定，条款类型给定（就是 dataset 里编码出来的那几种），county 在有限的、观察到的配置里选。
- 我们不设计 information structure。研究来源是三个离散选项，对应 verification 字段。
- 问题的形式是"给定这些条款类型，哪种配置在什么 α 下对社区更好"，不是"什么是最优合同"。前者是 operations 的问题（配置选择），后者是 mechanism design。
- 如果他仍然觉得像 contract design，退一步：把 county 的选择进一步缩到只有 σ̲（研究来源），κ 由 developer 选。这时 county 只做一个行政要求，连 composition 都不碰。

# 7. 预期问题

**Q：这和 v0.4 什么关系？** 同一个 α，v0.4 是 drafting 阶段的 channel（q），10/28 是 review 阶段的 channel（r）。统一 notation 已经写好（`notation_v1.tex`），设 β_p = 0 回到 10/28，设 ℓ_C = ℓ_D = 0 回到 v0.4。

**Q：能用数据验证什么？** 只能验条款组成和面值结构（P1、P2 的条件形式），不能验 α 本身，也不能验 welfare——数据记录的是承诺不是结果。这是整个项目的根本限制，10 月 sprint 已经确认。文章要在 limitation 里明说。

**Q：Frederick 的 $110M 能当数据吗？** 不能当"补偿已给、社区仍拒"的观测，那是被拒的草案。它支持的是 political-cost channel：低信任下开出的价被 principal 在公众意见后拒绝。

**Q：novelty 在哪？** 不在机制。在三件事：clause-level dataset（24 份文件、3,572 条）；把"过程质量"写成一个能同时折现信息和承诺的状态；approval 与 acceptance 分叉的机制和对应的政策建议（管过程不管金额）。

**Q：为什么社区不是 player？** 数据里社区没有行动（15/24 排除 third-party beneficiary）。它成为 player 的条件是研究 complaint channel 或诉讼，那是扩展。

**Q：结论是不是常识？** "钱买不到接受"是常识；"因为 developer 把钱当承诺形式的替代品、而 county 只看钱"不是，而且指向一个具体的政策错误。应用文章的价值在拆开常识找到不是常识的那个环节。

# 8. 今天要拿到的三个决定

1. **文章类型**：过程规则的政策建模（α 是工具）还是信任理论（α 是 belief，走 signaling）。前者的下一步是加 W_M 和担保的真实效果；后者的下一步是重写 α 的微观基础。两条路不能同时走。
2. **W_M 进不进模型**。我的建议是必须进。
3. **主文用哪个 channel 做 headline**：q（承诺折现，锚条款数据）还是 r（反对成本，锚公开记录）。我的建议是 q 做主、r 做 county 决策的成本项，因为 q 能被 dataset 验证组成，r 不能。

# 9. 风险，先说出来

- 数据只有承诺没有结果。所有"welfare 提高"的结论都是模型内的，不是实证的。
- α 不可观测。任何 calibration 都是假设下的算术。
- 冻结对照目前部分 by construction（担保只抬 α）。修法在第 5 节。
- 案例事实（Frederick 时间线、Prince William 判决）来自 agent 核实，我们自己没有逐条打开原文。用进论文前要抽查。
- 如果加了担保的真实效果后 α 的增量消失，文章变成 information-and-enforcement model，"trust"从标题里拿掉。这不是失败，是一个结果；但要提前和导师说。
