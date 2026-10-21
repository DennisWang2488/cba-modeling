# 阅读笔记：Cruz & Marques (2013)、Xiong & Zhang (2016)、Chun et al. (2026)、Jones (2026)

日期：2026-10-21。从 `14_adversarial_cba_rights_review.md` Part A 抽出，单独存放；Part B–E（新颖性、扩展文献、最小模型、verdict）仍在 14 里。PDF 在 `lit/cruz2013.pdf`、`lit/xiong2016.pdf`、`lit/chun2026.pdf`；Jones 的 memo 尚未入库（`https://www.clime.rutgers.edu/s/CBA-Contract-Analysis_May-2026.pdf`）。

**标注约定。** [V] 我在原文对应页/行核对过；[A] 作者自己的主张；[H] 我的推断；[U] 未核实。四篇全部读了全文。

---

### 1. Cruz & Marques (2013), *IJPM* 31(3):473–483 — Flexible contracts to cope with uncertainty in PPPs

**1. 研究问题与动机。** PPP 合同期长（30–40 年甚至接近 100 年，§1 p.473）、沉没投资大、需求预测系统性偏误（Skamris & Flyvbjerg 1997 的 20–60% 高估，§2.3 p.475）。作者的假设："contractual flexibility may increase the project net present value (NPV)"（§1 p.474）[A]。问题是：把 managerial flexibility 写进 PPP 合同，项目价值增加多少？

**2. 主要贡献。** (i) 一个 flexibility 的二维分类矩阵（Table 1, p.477）：行为 scale（strategic / tactical / operational），列为 location（*interdependent* flexibility vs *individual* flexibility）。作者的核心区分（§3.4–3.5, pp.476–477）[A]：interdependent flexibility（收入保证、利率上限、step-in rights、EFR model）只是把 downside risk 从一方转给另一方，"the social economic welfare does not suffer a great improvement"；individual flexibility（容量模块化、切换服务组合）才创造价值。(ii) 一个葡萄牙医院 PPP 的 real options 案例（§4）：在医院内部把空间/资源在 inpatient 与 ambulatory 两条 production line 之间切换的期权。

**3. 经济主体、目标、决策、时序。** 两个主体：grantor（公共方）与 concessionaire。决策只有一个——concessionaire 在需求揭示后选择扩张哪条 production line（American option，§4.5 p.478）。公共方在模型里没有决策，只在 §4.1 (p.477) 被定性描述为"provides incentives to write detailed and complete contracts and assure compensations if it decides to change the contractual terms"。**没有第三方，没有居民，没有外部性。**

**4. 假设与信息结构。** 对称信息。需求 D_inp、D_amb 各自服从二叉树（§4.5）；30 年合同；决策须在容量达到 95% 之前 2 年做出；最后 5 年不允许投资（§4.6.2 p.479）。历史数据：inpatient 年均增长 2.7%、波动率 4.1%；ambulatory 3.1% / 4.5%；得到 u=1.25 / 1.19，p=0.59，d=0.80 / 0.84 [V p.479]。成本：初始投资 ≈ €45M（10,000 inpatient + 75,000 ambulatory 容量），上限 €165M（35,000 / 300,000）；投资成本服从截断 lognormal（Fig. 2）[V p.479]。

**5. 数学表述。** 全部是标准 real-options 工具，没有命题、没有证明：
- (1) $\text{Option Value} = NPV_{Flexible} - NPV_{Base\ Case}$ [p.478]
- (2)(3) $u = e^{\sigma\sqrt{\Delta t}},\ d = 1/u$（Cox–Ross–Rubinstein）
- (4) $p = \dfrac{e^{u\Delta t} - d}{u-d}$ —— 原文如此。指数位置应为无风险利率 $r$ 而不是 $u$，这是原文的排版错误 [V p.478]。
- (5) $\text{ExpOptionValue} = \mathbb{E}[NPV_{inflexible}] - \mathbb{E}[NPV_{flexible}]$ —— 原文的符号与 (1) 相反，应为笔误 [V p.479]。
- (6) $k_E = r_F + \beta_A (r_M - r_F)$，取 $r_F=6\%$，$\beta_A=0.6118$，MRP $=6\%$，得 $k_E = 9.67\%$ [p.479–480]
- (7) $WACC = k_E \frac{E}{D+E} + k_D(1-t)\frac{D}{D+E}$，$k_D=5\%$，$t=25\%$，$D/(D+E)=67\%$ [p.480]

**6. 实证证据与局限。** 5,000 次 Monte Carlo：$\mathbb{E}[NPV]$ inflexible €13.2M vs flexible €33.9M；$P(NPV<0)$ 分别为 0.36 与 0.23（§4.7, Fig. 3–4, p.480–481）[V]。作者自己承认（§4.7）结果依赖波动率，低波动或高切换成本下期权可能不值 [A]。§4.8 的一个有意思的附带计算：实际合同把 30 年基础设施特许与 10 年临床服务合同拆开重招标，要保住 flexible design 的收益，每次重招标需省下 4.6% [V p.481]。局限：单案例、参数全部来自 10 家葡萄牙医院的历史数据、加权平均处理服务组合（§4.6.3 承认这是"questionable assumption"）、没有任何策略互动。

**7. 对 data center CBA 的含义。** 这篇文章与我们的问题只有一个连接点，而且是反向的：它研究的是给**开发商**的 flexibility（在需求揭示后调整），我们关心的是**政府**保留还是放弃的 regulatory flexibility。它的 Table 1 可以直接借用来给 DRRA 条款分类：Frederick 9.1 的 freeze 是 "interdependent / strategic"（把 regulatory risk 从开发商转给县），而不是 "individual" flexibility；按作者自己的标准，这类条款只做 risk shifting，不创造价值（§3.5）[A→H]。这是 C1 的一个定性版本，但作者没有推导。

### 2. Xiong & Zhang (2016), *JCEM* 142(8):04016021 — The real option value of renegotiation in PPPs

**1. 研究问题。** 在 renegotiation-allowed 合同（incomplete contract）下，重谈这个"期权"值多少？作者声称（Literature Review, p.2 末）"to the best of authors' knowledge, there is no research conducted to evaluate the value of renegotiations in PPP projects" [A]。

**2. 主要贡献。** 一个三步模型：binomial lattice 刻画风险 → Nash bargaining 决定重谈 payoff → 按 real option 求值（p.4 "Model"）。案例结论（Abstract 与 Conclusions）[A]：(1) contractor-led renegotiation 在特许早期很可能发生（Project A 平均概率 ≈0.6，峰值在 Year 5），government-led renegotiation 概率低于 0.1 且只在中期；(2) 存在 opportunistic renegotiation（hold-up），应由合同条款防止；(3) 不确定性越高重谈期权越值钱（Fig. 6）。

**3. 主体、目标、决策、时序。** 两个主体：private party（contractor）与 government。五个风险区间（Fig. 1, p.4）：$R^{++}$（极不利）、$R^{+}$、$\bar R$、$R^{-}$、$R^{--}$（极有利）。Renegotiation-proof 合同下：$R\in R^+\cup R^{++}$ → 项目破产提前终止；$R\in R^-\cup R^{--}$ → **政府建一个竞争项目分流利润**。Renegotiation-allowed 合同下：$R\in R^+$ → contractor-led 重谈（补贴、涨价、延期），$R\in R^-$ → government-led 重谈（分享超额利润）。决策按年离散（$\Delta t = 1$），每方整个特许期只有一次重谈机会（p.7 "Approach A"）。**没有第三方，没有外部性，没有居民。**

**4. 假设与信息结构。** 对称信息、风险中性（折现率 WACC）；风险只有一个状态变量 $R_t$（交通量）；重谈 payoff 由 Nash bargaining 决定，bargaining strength 用双方利率代理（$s^1_t = 8\%$，$s^2_t = 4\%$，p.7–8）；威胁点是提前终止（contractor-led）或建竞争项目（government-led）。

**5. 数学表述（逐条转录，p.4–6）。**
- (1) $\phi(R_t) = CF(R_t)\times\dfrac{1-(1+\rho)^{-(T-t)}}{\rho}$：风险 $R_t$ 对剩余期的影响（年金化）。
- (2) $\rho = WACC = k_E\frac{E}{D+E} + k_D(1-a)\frac{D}{D+E}$。
- (3) $u = e^{\sigma\sqrt{\Delta t}},\ d = e^{-\sigma\sqrt{\Delta t}},\ p = \dfrac{e^{\sigma\sqrt{\Delta t}}-d}{u-d}$。注意：按此式 $p = 1$ 恒成立（分子 $= u - d$）。案例中作者直接取 $p = 0.6$（p.6），所以 (3) 的第三式在正文中并未真正使用 [V]。
- (4) $P(R_t = R_0 u^i d^{t-i}) = \binom{1}{i} p^i (1-p)^{1-i}$ —— 原文如此；应为 $\binom{t}{i}p^i(1-p)^{t-i}$，排版错误 [V p.4]。
- (5) $e^1_t = C - v_t$，(6) $e^2_t = D\times\dfrac{1-(1+\rho)^{-(T-t)}}{\rho} - C$：contractor-led 重谈失败→提前终止时双方的威胁点；$C$ 为终止补偿，$v_t$ 剩余特许价值，$D$ 年折旧。
- (7) $b^1_t = (1-\lambda)v_t$，(8) $b^2_t = \lambda v_t - D'\times\dfrac{1-(1+\rho)^{-(T-t-m)}}{\rho}\times\dfrac{1}{(1+\rho)^m}$：government-led 重谈失败→政府建竞争项目时的威胁点，$\lambda$ 为被分流的运营利润比例（案例取 0.5），$m$ 为竞争项目建设期。
- (9) $v_{t_0} = \mathbb{E}_{t_0}\Big[\sum_{t=t_0+1}^{T}\sum_{i=1}^{T-t_0} CF^i_t\, p(R^i_t|R_{t_0})(1+\rho)^{t_0-t}\Big]$。
- (10)–(13) 非对称 Nash bargaining：$F^*(x_t,y_t) = \arg\max (x_t-e^1_t)^{s^1_t}(y_t-e^2_t)^{s^2_t}$ s.t. $x_t+y_t = \phi(R_t)$，一阶条件给出 (13) $\dfrac{y_t - e^2_t}{x_t - e^1_t} = \dfrac{s^2_t}{s^1_t}$。
- (14) $M(t_0) = \arg\min_t \sum_{i=1}^{T-t} y^i_t\, p(R^i_t)(1+\rho)^{-t}$（contractor-led 期权对政府的成本），(15) 同式 $\arg\max$（government-led 期权对政府的价值）。**注意**：这两式把"期权价值"定义为对 $t$ 取极值的政府份额折现和，而不是一个最优停时问题；期权持有者的行权策略没有被真正优化，这是模型的一个结构性弱点 [H]。
- (16) $C = CF_t\times\dfrac{1-(1+\rho)^{-(T-t)}}{\rho}$（案例中的终止补偿规则）。
- (17)(18) 代入 $s^1=8\%, s^2=4\%$：$x_t = \tfrac{2}{3}\phi(R_t)+\tfrac13 e^1_t-\tfrac23 e^2_t$，$y_t = \tfrac13\phi(R_t)-\tfrac13 e^1_t+\tfrac23 e^2_t$。

Table 2 (p.9) 把每个 (year, node) 的 $(x_t, y_t)$ 分成三类：believable（双方同号）、opportunistic（一方正一方负：hold-up）、unbelievable（发起方自己亏）。

**6. 实证证据与局限。** 只有一个 illustrative case（Project A，$7bn 收费公路，Table 1 p.6）：contractor-led 重谈期权价值 $800M（$t_0 = 11$），government-led $25M（$t_0=14$），"renegotiation-allowed contract has a value of $775 million more than a renegotiation-proof one for the private party"（p.8）[A]。作者自己列出的局限（p.8 "Limitations"）：没有比较两类合同的 transaction cost，所以不知道何时 renegotiation-allowed 更优。我补充的局限：(i) 没有任何命题；(ii) (14)(15) 不是最优停时；(iii) (3)(4) 有笔误；(iv) 政府的"regulatory action"只有一种——建竞争项目——而且它的成本由 bargaining 内生，不是合同规定的补偿。

**7. 对 data center CBA 的含义。** 这是四篇里唯一一篇把**政府的事后行动**和**对开发商的补偿**放进同一个模型的。但它的结构与 Frederick 恰好相反：Xiong–Zhang 里政府事后行动的代价由 Nash bargaining 决定（威胁点是双方的外部选项），而 Frederick 8.2/8.3 用合同把这个代价**事先固定**（"fixes the consequences"）。换句话说，Frederick 试图把 Xiong–Zhang 的 government-led renegotiation 变成一个 renegotiation-proof 的 liability rule。这篇文章可以作为 C2 的 "bargaining 版本" 基准，但它对 C3–C5 没有任何内容。

### 3. Chun, Paul, Wheaton, Atkinson, Echarte & Susskind (2026), *ERSS* 138:104843 — From promise to practice

**1. 研究问题。** "what ensures that CBA promises are delivered?"（§1）。作者把 "successful enforcement" 定义为 "the complete and timely delivery of negotiated commitments"，而不是 legal enforceability（§1, 引 Belongie & Silverman）[A]。

**2. 主要贡献与结果。** 72 份 CBA（WRI 与 Sabin Center 数据库；RE 23、real estate 26、other 23，Table 1）的文本编码 + 24 次半结构化访谈（Table 2–3）。核心发现 [A]：(i) 正式法律条款的有无"did not consistently predict successful implementation"（§7）；(ii) 决定执行的是 process 与 post-signing 的制度能力：有 institutional "home" 的 monitoring、有经费的 staff、neutral mediator / community liaison；(iii) 统计（§4.1.2, Fig. 4–6）：50%（36/72）没有任何 dispute-resolution 机制；54%（39）有 reporting，36%（26）有 committee，22%（16）没有任何 monitoring；40%（29）写明 enforceable in court，13%（9）有 financial penalties，51%（37）没有可执行的法律条款；64%（46）是 public（有政府签约方），36%（26）private；只有 8 份（11%）既有政府又有社区签约方。RE 子样本（22 份）：21/22 public，只有 4/22 有 third-party signatory，9/22 无 monitoring，9/22 无 dispute resolution（§4.1.2 p.16）[V]。

**3. 主体、目标、决策、时序。** 定性，但隐含三方：developer、local government（常是唯一签约方，HCA 形式）、community coalition（private CBA 下是签约方，public CBA 下不是）。作者明确区分 private CBA（社区组织有 legal standing）与 public CBA / HCA（并入 permitting，执行责任转给 regulator，"limits the direct political recourse available to community groups"，§2.2）[A]。时序：negotiation → signing → monitoring → contestation（§1 末段）。

**4–5. 模型与数学。** 无。这是一篇定性/文献分析论文，**不应给它归属任何方程**。

**6. 实证证据与局限。** 三个 vignette（§1）：Block Island（reimbursement clause + community liaison，海缆外露后开发商自行赔付）；Calverton Solar（2023 年镇政府**扣发 certificate of occupancy** 直到开发商履约——"the town used its regulatory power to withhold permits"）；Hunter's Point（SF ACORN 解散后监督委员会被开发商控制）。作者自列局限（§6）：样本偏向 CA/NY/MA/RI，按全文可得性选样；访谈样本 42% 是 advocacy org、25% developer，缺少无组织居民；"successful enforcement" 无法客观测量——数据区分不了"未交付"、"交付但未记录"、"从未打算交付"（§6.2）。他们的 Table 5 对 "Legal Enforcement" 一栏的编码只区分 "enforceable in court / financial penalties / not specified"，**没有编码谁有 standing**，所以这个数据集不能直接检验 C3。

**7. 对 data center CBA 的含义。** 三点直接相关：(a) Calverton 案例是 C4 的一个反面实例——政府用 permitting leverage 执行 community benefits，而 Frederick 9.4 恰恰把"withholding permits"定义为 de facto moratorium 并触发退款（见 Part D 的 Direction B）；(b) 作者的访谈金句 "If the agreement is baked into a regulatory order, enforcement has a home. If no institution retains jurisdiction, enforcement gets tricky"（§4.2.2.2）说的就是：community-benefit enforcement 的最便宜技术是 regulatory jurisdiction——这正是 freeze 所放弃的东西；(c) RE 子样本 "21/22 public, 4/22 third-party signatories, 直接现金补偿为主、monitoring 薄"（§4.1.1–4.1.2）与 Jones 的 NJ 发现一致，也与 repo 中"15 of 24 coded documents exclude third-party beneficiaries"（`06` 2026-10-19）一致。但 Chun 的数据里**没有 freeze / stabilization 变量**，所以无法检验 freeze 与 enforcement 的相关性。

### 4. Jones (2026), Rutgers CLiME memorandum — CBAs as contracts: NJ EMERGE & ASPIRE

**定性。** 法律政策备忘（学生研究员），18 页，非同行评审，无模型。

**1. 问题。** NJ 2021 年成为第一个在税收激励项目中法定要求 CBA 的州（ERA, P.L. 2020 c.156）；已执行的 EMERGE/ASPIRE CBA 是否达到了"让开发收益流向现有居民"的目的？（Part I, p.2）

**2. 主张与证据** [A，数字 V]：Fiserv 获 $109,229,575 税收抵免，CBA 只要求一次性 $150,000（占 $86M 项目成本的 0.17%），无 local hiring、无 monitoring（p.6）；Nokia Bell Labs 获 $103,934,885，CBA 要求 $1.5M 进市政信托账户（0.29% of $526M），"full municipal discretion over expenditure"（p.6）。ASPIRE 项目的 community benefits 平均占项目成本 0.17–0.50%（p.8）；Fulton Street 最高（0.50%，含 120% 罚金）；Fiserv 折合 $50/job。结构性缺陷（Part III）：improper parties（市政府签约但无权承诺 local hiring，p.9）；undefined beneficiaries（"slush funds"，p.9–12）；vague terms（"support workforce development" 等无可测标准，p.10）；**residents function as third-party beneficiaries without standing**（Part III.C, p.11）；oversight committee 全部由批准项目的市政首长任命（p.11）；enforcement 只有一次性付款核验（p.11）。法定 workaround：P.L. 2021 c.160 允许用 redevelopment agreement 替代 CBA；2025 ASPIRE 修正豁免 Special Mission Nonprofit（p.12–13）。全国对比（Part III.G）：Milwaukee Bucks、Nashville MLS（社区组织是合同当事人且有 enforceable rights）成功；Atlantic Yards 失败——NY 在开发商威胁诉讼后**豁免了 $5.25M 罚金**（p.14）。

**3. 隐含的主体与激励**（p.4）[A]：developer 想以最低成本满足法定要求；municipality 欢迎投资、不愿施加条件；residents 承担影响但无保证。p.14："developers can credibly threaten to abandon a project or move to a different municipality ... while communities lack comparable leverage" —— 这是 exit threat。

**4–5. 无模型。** 法律框架：Restatement (Second) §§ 71–79（consideration）、302（intended beneficiary）、318（delegation）；Nollan/Dolan exactions（nexus & rough proportionality）；NJ 宪法 Art. VIII §III ¶3。

**6. 局限。** 样本为 NJ 已执行的 2 份 EMERGE + 约 7 份 ASPIRE 协议（文件 "on file with NJEDA"，未公开），数字无法复核；规范性结论强于证据。

**7. 对 data center CBA 的含义。** Jones 为 C3 提供了最直接的**法律**表述：居民是 intended beneficiary 但无 standing，这在 contract law 上是一个可选的 drafting choice（Restatement §302 允许明示授予），而 NJ 协议一律不授予。Part IV.C 的建议（express third-party beneficiary provisions、performance bonds 10–15%、independent monitors）相当于把 Part D 的 $e$ 从 0 调到 1。但 Jones 没有问：**为什么**开发商和市政府都选择不授予？本报告 Part D 的 Direction A 给出一个与 regulatory commitment 相连的答案。

### 5. 比较矩阵

| | Cruz & Marques 2013 | Xiong & Zhang 2016 | Chun et al. 2026 | Jones 2026 |
|---|---|---|---|---|
| 类型 | real options 案例 + 分类框架 | real options + Nash bargaining 模型 + 案例 | 文本编码 72 份 + 24 访谈 | 法律备忘，约 9 份 NJ 协议 |
| 主体 | grantor, concessionaire | government, private party | developer, local govt, community coalition（定性） | developer, municipality, residents（定性） |
| 谁有事后行动 | concessionaire（切换服务） | 双方（重谈；政府可建竞争项目） | 政府（扣 permit, Calverton）；社区（诉讼，仅 private CBA） | 市政（一次核验）；居民无 |
| 不确定性 | 需求（二叉树） | 交通量（二叉树） | 无形式化 | 无 |
| 外部性 / 第三方 | 无 | 无 | 有（定性） | 有（定性） |
| 对政府行动的补偿 | 定性提到（§4.1） | 内生（Nash bargaining, eq. 13） | 无 | 无 |
| 居民 enforcement rights | 无 | 无 | 区分 private/public CBA | 明确：无 standing |
| 命题/证明 | 无 | 无 | 无 | 无 |
| 可为本问题提供的基准 | Table 1 分类；"risk shifting ≠ value creation" | C2 的 bargaining 版基准 | C3、C4 的经验背景；Calverton 反例 | C3 的法律表述 |
| 对 C1–C5 的覆盖 | C1 定性 | C2 部分 | C3 经验，C4 间接 | C3 |

**结论（Part A）。** 四篇文献中没有一篇含有可以被我们"扩展"的三方模型；两篇定量文献是双方 real-options 估值，两篇定性文献描述 C3 但不解释它。要找理论前驱必须到 Part C 的经济学文献里去。
