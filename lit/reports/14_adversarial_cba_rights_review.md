# 对抗性文献评审：Community Benefits Agreements 中的合同权利配置与 regulatory commitment

日期：2026-10-21。写入 `lit/reports/`。讨论用中文；技术术语、符号、公式保留英文。

**标注约定。** [V] 我在原文（论文 PDF 或 `sources/pdftext/` 的合同文本）对应页/行核对过；[A] 作者自己的主张（原文中的 claim，我不为其真伪背书）；[H] 我的推断；[U] 未核实的猜想；[L] 子检索 agent 开过网页/摘要但我本人没有读全文。全文可得性：四篇全部读了全文（Paper 1–3 为上传的 PDF；Paper 4 为 Rutgers 站点上的 PDF 全文，共 18 页）。没有任何部分不可读；Paper 2 的 Fig. 3–6 只有图没有底层数据表，Table 2 的数字我按原文转录。

**与 repo 已有工作的关系。** 本报告的研究问题与 `sprint_2026-10` 的 R2-1（"pricing the government's change of mind"）和 red team `04` §6.3 的 "lopsided commitment" 发现是同一个对象。红队的原话是："A proposition in which the *combination* of property-rule protection of the public promise and option-like private obligations reverses a standard limited-commitment result. I see none [H]." Part D 就是对这句话的正面回答：我试着构造这样一个命题，并报告哪些成立、哪些塌缩成标准结果。

---

## Part A. 四篇文献的重构

### A.1 Cruz & Marques (2013), *IJPM* 31(3):473–483 — Flexible contracts to cope with uncertainty in PPPs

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

### A.2 Xiong & Zhang (2016), *JCEM* 142(8):04016021 — The real option value of renegotiation in PPPs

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

### A.3 Chun, Paul, Wheaton, Atkinson, Echarte & Susskind (2026), *ERSS* 138:104843 — From promise to practice

**1. 研究问题。** "what ensures that CBA promises are delivered?"（§1）。作者把 "successful enforcement" 定义为 "the complete and timely delivery of negotiated commitments"，而不是 legal enforceability（§1, 引 Belongie & Silverman）[A]。

**2. 主要贡献与结果。** 72 份 CBA（WRI 与 Sabin Center 数据库；RE 23、real estate 26、other 23，Table 1）的文本编码 + 24 次半结构化访谈（Table 2–3）。核心发现 [A]：(i) 正式法律条款的有无"did not consistently predict successful implementation"（§7）；(ii) 决定执行的是 process 与 post-signing 的制度能力：有 institutional "home" 的 monitoring、有经费的 staff、neutral mediator / community liaison；(iii) 统计（§4.1.2, Fig. 4–6）：50%（36/72）没有任何 dispute-resolution 机制；54%（39）有 reporting，36%（26）有 committee，22%（16）没有任何 monitoring；40%（29）写明 enforceable in court，13%（9）有 financial penalties，51%（37）没有可执行的法律条款；64%（46）是 public（有政府签约方），36%（26）private；只有 8 份（11%）既有政府又有社区签约方。RE 子样本（22 份）：21/22 public，只有 4/22 有 third-party signatory，9/22 无 monitoring，9/22 无 dispute resolution（§4.1.2 p.16）[V]。

**3. 主体、目标、决策、时序。** 定性，但隐含三方：developer、local government（常是唯一签约方，HCA 形式）、community coalition（private CBA 下是签约方，public CBA 下不是）。作者明确区分 private CBA（社区组织有 legal standing）与 public CBA / HCA（并入 permitting，执行责任转给 regulator，"limits the direct political recourse available to community groups"，§2.2）[A]。时序：negotiation → signing → monitoring → contestation（§1 末段）。

**4–5. 模型与数学。** 无。这是一篇定性/文献分析论文，**不应给它归属任何方程**。

**6. 实证证据与局限。** 三个 vignette（§1）：Block Island（reimbursement clause + community liaison，海缆外露后开发商自行赔付）；Calverton Solar（2023 年镇政府**扣发 certificate of occupancy** 直到开发商履约——"the town used its regulatory power to withhold permits"）；Hunter's Point（SF ACORN 解散后监督委员会被开发商控制）。作者自列局限（§6）：样本偏向 CA/NY/MA/RI，按全文可得性选样；访谈样本 42% 是 advocacy org、25% developer，缺少无组织居民；"successful enforcement" 无法客观测量——数据区分不了"未交付"、"交付但未记录"、"从未打算交付"（§6.2）。他们的 Table 5 对 "Legal Enforcement" 一栏的编码只区分 "enforceable in court / financial penalties / not specified"，**没有编码谁有 standing**，所以这个数据集不能直接检验 C3。

**7. 对 data center CBA 的含义。** 三点直接相关：(a) Calverton 案例是 C4 的一个反面实例——政府用 permitting leverage 执行 community benefits，而 Frederick 9.4 恰恰把"withholding permits"定义为 de facto moratorium 并触发退款（见 Part D 的 Direction B）；(b) 作者的访谈金句 "If the agreement is baked into a regulatory order, enforcement has a home. If no institution retains jurisdiction, enforcement gets tricky"（§4.2.2.2）说的就是：community-benefit enforcement 的最便宜技术是 regulatory jurisdiction——这正是 freeze 所放弃的东西；(c) RE 子样本 "21/22 public, 4/22 third-party signatories, 直接现金补偿为主、monitoring 薄"（§4.1.1–4.1.2）与 Jones 的 NJ 发现一致，也与 repo 中"15 of 24 coded documents exclude third-party beneficiaries"（`06` 2026-10-19）一致。但 Chun 的数据里**没有 freeze / stabilization 变量**，所以无法检验 freeze 与 enforcement 的相关性。

### A.4 Jones (2026), Rutgers CLiME memorandum — CBAs as contracts: NJ EMERGE & ASPIRE

**定性。** 法律政策备忘（学生研究员），18 页，非同行评审，无模型。

**1. 问题。** NJ 2021 年成为第一个在税收激励项目中法定要求 CBA 的州（ERA, P.L. 2020 c.156）；已执行的 EMERGE/ASPIRE CBA 是否达到了"让开发收益流向现有居民"的目的？（Part I, p.2）

**2. 主张与证据** [A，数字 V]：Fiserv 获 $109,229,575 税收抵免，CBA 只要求一次性 $150,000（占 $86M 项目成本的 0.17%），无 local hiring、无 monitoring（p.6）；Nokia Bell Labs 获 $103,934,885，CBA 要求 $1.5M 进市政信托账户（0.29% of $526M），"full municipal discretion over expenditure"（p.6）。ASPIRE 项目的 community benefits 平均占项目成本 0.17–0.50%（p.8）；Fulton Street 最高（0.50%，含 120% 罚金）；Fiserv 折合 $50/job。结构性缺陷（Part III）：improper parties（市政府签约但无权承诺 local hiring，p.9）；undefined beneficiaries（"slush funds"，p.9–12）；vague terms（"support workforce development" 等无可测标准，p.10）；**residents function as third-party beneficiaries without standing**（Part III.C, p.11）；oversight committee 全部由批准项目的市政首长任命（p.11）；enforcement 只有一次性付款核验（p.11）。法定 workaround：P.L. 2021 c.160 允许用 redevelopment agreement 替代 CBA；2025 ASPIRE 修正豁免 Special Mission Nonprofit（p.12–13）。全国对比（Part III.G）：Milwaukee Bucks、Nashville MLS（社区组织是合同当事人且有 enforceable rights）成功；Atlantic Yards 失败——NY 在开发商威胁诉讼后**豁免了 $5.25M 罚金**（p.14）。

**3. 隐含的主体与激励**（p.4）[A]：developer 想以最低成本满足法定要求；municipality 欢迎投资、不愿施加条件；residents 承担影响但无保证。p.14："developers can credibly threaten to abandon a project or move to a different municipality ... while communities lack comparable leverage" —— 这是 exit threat。

**4–5. 无模型。** 法律框架：Restatement (Second) §§ 71–79（consideration）、302（intended beneficiary）、318（delegation）；Nollan/Dolan exactions（nexus & rough proportionality）；NJ 宪法 Art. VIII §III ¶3。

**6. 局限。** 样本为 NJ 已执行的 2 份 EMERGE + 约 7 份 ASPIRE 协议（文件 "on file with NJEDA"，未公开），数字无法复核；规范性结论强于证据。

**7. 对 data center CBA 的含义。** Jones 为 C3 提供了最直接的**法律**表述：居民是 intended beneficiary 但无 standing，这在 contract law 上是一个可选的 drafting choice（Restatement §302 允许明示授予），而 NJ 协议一律不授予。Part IV.C 的建议（express third-party beneficiary provisions、performance bonds 10–15%、independent monitors）相当于把 Part D 的 $e$ 从 0 调到 1。但 Jones 没有问：**为什么**开发商和市政府都选择不授予？本报告 Part D 的 Direction A 给出一个与 regulatory commitment 相连的答案。

### A.5 比较矩阵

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

---

## Part B. 五个候选 claim 的新颖性检验

分类用四档：**已确立 / 直接扩展 / 可能新但未验证 / 无支撑**。证据来自 Part A 的四篇、Part C 的检索（标 [L]，我本人只读了 agent 转述的摘要或片段）、以及 `sources/pdftext/frederick_cba_fas.txt`（标 [V]）。

### C1. Regulatory commitments can create costly constraints on future government action — **已确立**

- 正式模型：Innes (1997, *JLE*) 证明司法补偿要求导致"too little land-use regulation" [L]；Kohler & Stähler (2019, *JIE*) 证明 ISDS 补偿使第二期管制 $s_2$ 在阈值以上被压低（chill）[L]；Horn & Tangerås (2021, *JIE*) Cor. 2：Pareto-optimal agreement 产生 domestic regulatory chill [L]；Levine, Stern & Trillas (2005, *OEP*) 与 Blackman & Zeckhauser (1992, *Yale J. Reg.*) 从相反方向（承诺的价值与成本）给出同一结论 [L]。
- 四篇指定文献只有定性版本：Cruz & Marques §4.1（政府"assure compensations if it decides to change the contractual terms"，导致成本上升）[V]；Xiong & Zhang 的 government-led renegotiation 需要向私人方支付 $y_t$（eq. 15, 18）[V]。
- 文本：Frederick 8.3 把一长串县行动定义为 breach，9.4 用 90 天 aggregate 触发全额退款 [V]。
- 结论：C1 是 liability-rule / regulatory-chill 文献的标准命题。单独陈述没有贡献。

### C2. Contracts can preserve formal regulatory authority while discouraging its exercise through compensation exposure — **已确立**

- 这是 Calabresi & Melamed (1972) 的 liability rule 定义：权利可被侵犯，但须付客观定价的补偿。Miceli & Segerson (1994, *JLS*) 的 threshold rule、Hermalin (1995, *JLEO*)、Aisbett, Karp & McAusland (2010, *Econ. Record*) 的 police-powers carve-out $\chi(k)$ 加补偿 $\theta(k)$ 都是这个结构的正式版本 [L]。**最接近 Frederick 的是 Horn & Tangerås (2021) 的 "carve-out compensation"**：$\theta\le C(k)$ 时全额补偿 foregone profit，$\theta>C(k)$ 时零补偿，并证明它在一个 IC 条件下实现 joint efficiency、弱优于任何 fractional scheme [L]。Frederick 9.1B（"essential to ensure the health, safety, or welfare ... County-wide, generally applicable"）+ 8.3（"does not limit the authority ... instead fixes the consequences"）就是一个 carve-out 加 liability rule 的组合 [V]。
- 一个细节值得记录：Md. Land Use §7-304(b) 的法定例外不限于 county-wide 措施，而 Frederick 草案把它收窄到 "County-wide, generally applicable" 且 "no greater restriction than the health or safety condition requires"（`:1152-1160`）[V; 法条部分 L]。这说明 C2 在实务中还有第三层：合同不仅给行使权力定价，还**收窄法定例外的适用范围**。这一层是法律问题，不是 OR 问题。
- 结论：C2 已确立。它在数据中心语境下的具体化（health/safety carve-out + 市值损失赔偿 + 退款）是 Shemberg (2008) "hybrid clause" 的一个实例（repo `13` §1.2 已做此映射）。

### C3. Developers and communities receive asymmetric contractual enforcement rights — **已确立（作为经验/法律事实）；作为待解释现象"可能新但未验证"**

- 经验与法律：Jones Part III.C "residents function as third-party beneficiaries without standing" [V]；Chun §2.2 public CBA 把执行责任转给 regulator 并"limits the direct political recourse available to community groups"，RE 子样本 third-party signatory 仅 4/22 [V]；Stephan (2022) 审阅 15 份 CBA，无一把 general residents 列为 intended beneficiaries，部分明示排除 [L]；Been (2010) "community groups are on their own" [L]；Frederick 10.13 明示排除 [V]；repo 统计 15/24 coded documents 排除 third-party beneficiary（`06` 2026-10-19）[V]。不对称的另一半——开发商对县的 specific performance 权利——红队 `04` §6.3 已核对（DeSoto `:792-797`，DeKalb `:641-642`，El Paso `:1068-1073`）[V]。
- 理论：没有任何模型**推导**出这个不对称。Segal (1999, *QJE*) 把"非签约方承受外部性"当作假设 [L]；Laffont & Tirole (1991, *QJE*) Prop. 3 证明消费者群体在政治上无力，但机制是 lobbying 而非合同权利 [L]；Ossa, Staiger & Sykes (2023, *JIE*) 把 standing 当作设计变量，但投资者与国家之间，不涉及国内第三方 [L]。
- 结论：C3 作为描述已确立；"为什么不对称"是开放的。Part D 命题 2 给出一个候选解释（hostage 需要可收回），尚未验证。

### C4. Regulatory protection and community-benefit enforcement may be jointly endogenous contract-design variables — **可能新但未验证；且在最自然的设定下塌缩**

- 没有任何文献同时含有 (a) 政府对沉没投资者的 commitment 程度和 (b) 授予第三方受益人的执行权。两个最近的是：Spiller & Moszoro (2014)——政府选择合同刚性 $R$，第三方以 $\sigma(R)$ 挑战，有沉没投资扩展；但第三方是对手不是受益人，$\sigma$ 是外生技术而非授予的权利 [L]。Ossa–Staiger–Sykes (2023)——standing 内生，但无第三方受益人 [L]。
- Part D 命题 1 表明：在可转移效用 + 参与约束取等下，两者只通过一个标量 $K$ 进入福利，"jointly endogenous" 的内容是一比一替代。**所以 C4 若只是"把两者放进同一个模型"，审稿人会说这是 Horn & Tangerås 的 $C(k)$ 多了一项。** 它只有在打破塌缩的额外假设下才有内容（命题 2 的 $\tau>0$ 或命题 3 的 permit leverage）。
- 结论：作为"联合设计问题"的提法可能新；作为定理，默认是平凡的。

### C5. Strengthening community enforcement can alter the optimal degree of regulatory commitment and vice versa — **可能新但未验证；符号不确定**

- 最接近的符号结果：Spiller & Moszoro 隐含**替代**（第三方挑战能力越强，政府选的刚性越高——注意这是"刚性"而不是"对投资者的承诺"，方向要小心）[L]；Heyes & Oestreich (2018, *JRE*) 证明 EPA 与 NGO 压力可以是 strategic complements 或 substitutes，取决于 Fudenberg–Tirole 分类 [L]；Langpap (2007, *JRE*) 证明 regulator 的执行强度随 citizen-suit 罚金变化 [L]；Blackman & Zeckhauser (1992) Prop. 8：最优承诺是内点，因为更强承诺增加 moral hazard [L]。这些都没有"对投资者的承诺"与"受益人执行权"之间的交叉偏导。
- Part D 给出两个相反符号：deterrence 维度替代（命题 2），delivery 维度互补（命题 3）。因此 C5 的内容不是"有交叉效应"，而是**交叉效应的符号由 benefits 的时间结构决定**。这一点我在文献里没有找到。但它离"定理"还有距离：它是两个标准结果的拼接，净符号要靠数据。
- 结论：可能新但未验证。要成为贡献，必须 (i) 在一个模型里同时推出两个符号并给出切换条件（$b_0/b_1$、$w$、$c_C$），(ii) 用 clause data 显示 freeze 交易确实前置现金并排除居民权利，(iii) 与 Spiller–Moszoro 的替代结果明确区分。

### 对 C4/C5 是否产生"genuinely new theoretical implications"的直接回答

有一个，而且只有一个：**freeze 内生地选择 benefits 的形式**（前置、现金、付给政府、可退还、排除居民权利），因此 Jones 描述的 "slush fund" 模式和 Chun 描述的 "RE/HCA 薄执行" 模式有一个与 capture 不同的解释——它们是 commitment technology 的副产品。这个 implication 的理论部分是标准结果的组合；它的价值在于给出了一个与 capture 解释可区分的预测（非 freeze 的政府签约 CBA 应当没有这个模式）。

---

## Part C. 扩展文献检索

**方法与可信度。** 三个并行检索 agent（投资条约/takings 线；common agency/第三方执行线；Frederick 事实核查与数据中心政策文献线）。它们开了全文的标 [L-full]，只开了摘要或 RePEc 页的标 [L-abs]，凭记忆未核的标 [U]。我本人没有打开其中任何一篇论文。期刊覆盖：JIE、QJE、RES、RAND、JPubE、JLE、JLS、JLEO、OEP、IJIO、JEEA、JPET、Econ. Record、JRE；OR/OM 期刊（MS、MSOM、OR、EJOR）的 PPP/三方责任文献 repo 的 `lit/reports/13` 已覆盖，这次只补了 Silaghi & Sarkar、Plambeck & Taylor、Orsdemir et al. 的复核，没有新发现。

### C.1 最接近的理论前驱（按与研究问题的距离排序）

| # | 文献 | 模型要素 | 已确立的 claim | 缺什么 |
|---|---|---|---|---|
| 1 | **Horn & Tangerås (2021), *JIE* 131:103433** [L-full] | 东道国与 $H$ 个外国企业；不可逆投资 $k_h$；shock $\theta\sim F$ 可验证；东道国选择 permit 或 regulate 并按规则 $T$ 补偿；协议由 Nash bargaining 决定。P1：carve-out compensation（$\theta\le C(k)$ 全额补偿，否则零）在 IC 条件下实现 joint efficiency；P3 弱优于任何比例补偿；Cor. 2：domestic chill 但无 joint chill | C1, C2；Part D 命题 1 的 $K^*$ 是其 $C(k)$ 的一维化 | 第三方明示排除；standing 只在附录；无 benefits 转移；harm 可验证 |
| 2 | **Aisbett, Karp & McAusland (2010), *Econ. Record* 86(274)** [L-full] | 投资者选 $k$；regulator 有 fiscal illusion $b<1$ 私下观察 harm $H$；法院看噪声信号，按 carve-out $\chi(k)$ 与补偿 $\theta(k)$ 判决。P1：$\theta(k)=\pi(k)/G(\chi/S)$ 诱导 ex post 有效管制 | C2（police-power carve-out + 补偿的正式模型） | 无合同谈判、无第三方、法院规则外生 |
| 3 | **Ossa, Staiger & Sykes (2023), *JIE* 145** [L-full, 部分] | 东道国、单一外国投资者（沉没 $I^*$）、外国政府；standing（ISDS vs SSDS）在 stage 0 设定；法院有噪声。Lemma 2：法院质量决定 chill 与 excess；投资者 standing 导致 over-filing，ISDS 最优当且仅当 over-filing 成本 < under-filing 成本 | 把"谁有执行权"作为设计变量 | 无国内第三方、无 benefits、无补偿（用 cease-and-desist） |
| 4 | **Spiller & Moszoro (2014, MPRA 101592); Spiller (2008, NBER w14152)** [L-full] | 公共方选合同刚性 $R$；第三方以 $\sigma(R)$ 挑战、$\tau(R)$ 成功；$E(T)$ 递减凸、$K(R)$ 递增凸 → 内点 $R^*$；沉没投资扩展中 expropriation risk $\psi(R)$ 随刚性下降。隐含：第三方挑战能力与灵活性是替代品 | 最接近 C4/C5 的结构 | 第三方是对手非受益人；$\sigma,\tau$ 外生；无外部性；启发式而非完整博弈 |
| 5 | **Innes (1997), *JLE* 40(2)** [L-abs] | 异质业主、政府先征未开发地；补偿要求 → too little regulation | C1（chill 的第一个明确结果） | 无合同、无第三方 |
| 6 | **Miceli & Segerson (1994, *JLS*; 1996 book)** [L-abs via survey] | BRS + 政府决定是否管制，$B\sim F$；threshold rule：政府在 $B<V(x^*)$ 时管制则全额补偿，否则零；双边有效 | C2 最干净的形式 | 无合同、无第三方、法院完美 |
| 7 | **Blackman & Zeckhauser (1992), *Yale J. Reg.* 9(1)** [L-full] | 企业沉没电厂；消费者选 regulator 类型；无承诺下只有 pro-industry regulator 能诱导投资；Prop. 8：有效承诺 < 完全承诺；承诺由"未来投资需求"这一 hostage 维持 | 内点最优承诺；hostage 维持承诺 | 消费者非签约方、无执行权 |
| 8 | **Kohler & Stähler (2019), *JIE*** [L-full] | 两期；$\theta_2$ 不可验证；ISDS 奖 $\rho E[\mu](\pi(s_1)-\pi(s_2))$；P2：第一期管制水平成为策略变量（设定补偿基准） | C1 的跨期版本 | 无第三方、无重谈、无执行成本 |
| 9 | **Heyes & Oestreich (2018), *JRE* 54(3)**; **Heyes (1997), *JPubE* 63(3)**; **Langpap (2007), *JRE* 31(1)** [L-abs/full] | 公共执行者 + 私人执行者（NGO / citizen suit）；planner 内生选择对私人执行者的赋能；复合压力可为互补或替代 | "执行权作为设计变量"（C4 的一半）；公私执行的符号问题（C5 的一半） | 无对投资者的承诺、无沉没投资 |
| 10 | **Evans, Levine & Trillas (2008), *IJIO* 26(1)** [L-abs] | regulator 无承诺；投票 + lobbying；委托给"sufficiently but not excessively" pro-industry regulator 或限制对选民透明度可恢复投资 | 制度设计替代承诺 | 选民通过政治而非合同行动 |
| 11 | **Laffont & Tirole (1991), *QJE* 106(4)** [L-full] | 三层：Congress–agency–firm + 利益集团（producer, environmentalists）；Prop. 3：消费者无政治力量因为他们想要完全信息 | 社区群体在政治上无力的正式表述（C3 的 lobbying 版） | 无沉没投资、Congress 完全承诺、无执行权工具 |
| 12 | **Dewatripont (1988), *RES* 55(3)** [L-abs] | 与内部人签合同以对外部人承诺；对称信息下重谈破坏承诺价值 | "与一方的合同对另一方构成承诺"——DRRA 的基本结构 | 第三方是对手；无投资 hold-up |
| 13 | **Segal (1999), *QJE* 114(2)** [L-abs] | 一委托人多代理人；双边合同对非签约方有外部性 | C3 作为假设的形式化 | 无投资、无承诺、无授权工具 |
| 14 | **Guasch, Laffont & Straub (2006 *RIO*; 2007 *JAE*; 2008 *IJIO*)** [L-full WP] | 企业私人成本；政府执行支出 $x$ → 执行概率 $\pi(x)$；重谈概率 $(1-\nu-\varepsilon)(1-\theta\pi(x))$；选举 | C1 的经验/结构版 | 无补偿规则、无外部性、无第三方 |
| 15 | **Engel, Fischer & Galetovic (2013, *JEEA*)**; **Iossa & Martimort (2015, *JPET*; 2012, *RAND*)**; **Hart (2003)**; **Bennett & Iossa (2006)**; **Martimort & Pouyet (2008)** [L-abs] | PPP 标准模型：bundling、风险分担、重谈 | C1 只在 weak-commitment 小节 | 无 takings、无第三方 |
| 16 | **Williamson (1983), *AER* 73(4)** [U, 凭记忆] | hostage 支持交换 | Part D 命题 2 的机制来源 | 方向相反（见 D.2） |

**检索为空的方向** [L]："stabilization clause" + 形式经济模型（只有 Shemberg 2008 等法律/政策文献）；"development agreement / vested rights" 经济学（只有法律评论）；"community benefits agreement / host community agreement" + 博弈论（无）；2025–26 年关于数据中心 host agreement 的 OR/经济学 working paper（无；FAS *Before Breaking Ground* 2026-09 是唯一做 clause-level 实证的来源，Hochard & Bogus 2026 *Issues in S&T* 与 Kreps 2026 *ProMarket* 是经济学框架的评论）。

### C.2 Frederick 案情核实（修正 assignment 的描述）

- **法律工具**：不是独立的 CBA，是 Md. Code Land Use §7-301 et seq. 与 Frederick County Code §1-25 下的 Development Rights and Responsibilities Agreement（DRRA）；县与媒体用 "community benefits agreement" 作标题 [L-web]。
- **否决方式**：没有投票。County Executive Jessica Fitzwater 于 2026-09-14 单方否决，未经 Planning Commission、公听会或 County Council [L-web: frederickcountymd.gov newsflash 5885; WYPR 09-15]。她同日把数据中心申请 moratorium 延至 2027-07-01；开发商 Quantum Maryland LLC（Catellus）于 2026-10-08 起诉（C-10-CV-26-000874）[L-web]。
- **金额**：县新闻稿 "more than $110 million"，分项合计 $111M（$30M 学校、$40M 社区中心、$14.5M 职业培训、$10.5M 农地保护、$10M 隔离带、$5M 社区太阳能、$1M 消防车）；草案文本写 "approximately $100,000,000"（recital 12，`:92`）[V]。差异来源未解 [U]。
- **三个特征**：(a) freeze——9.1A [V]；(b) health/safety 权力保留但行使触发补偿——9.1B + 8.3 + 8.2 [V]，检索 agent 未能从二手来源确认的这一点，repo 的原文已经确认；(c) 居民无执行权——10.13 [V]。Assignment 的描述在这三点上是准确的；"rejected" 的主体和 "CBA" 的名称需要修正。
- **否决理由**（Fitzwater 信与视频）[L-web]：成本"too great for our community"；行业变化太快，不能"shield the developer from future local laws"；"I will never sign an agreement that undermines our ability to protect our community and hold data centers accountable"。她 2026-11 面临改选；政治动机是开发商诉状的核心指控 [L-web]。红队 `04` §2.1 已指出：Frederick 的否决不是"screening worked"的干净证据。

### C.3 对本报告的含义

1. C1/C2 的理论前驱比 assignment 列的四篇强得多，而且不在 PPP 文献里，在投资条约/takings 文献里。任何以 C1/C2 为核心的论文会被 Horn & Tangerås 与 AKM 直接覆盖。
2. C4/C5 确实没有前驱同时含有"对投资者的承诺"与"授予受益人的执行权"。但两个最近的前驱（Spiller–Moszoro 的替代、Heyes–Oestreich 的符号不定）已经占据了"两个工具互动"这个一般性陈述。剩下的空间是：交叉偏导的符号由什么决定。

---


---

## Part D. 最小模型

**先说结论。** 三方最小模型里，"regulatory commitment" 与 "community enforcement" 两个设计变量在最自然的设定下**塌缩成一个充分统计量**（Proposition 1）：两者是完全替代品，联合设计问题退化为选一个 deterrence level。要让两者分开，必须加一条额外假设；我找到两条，各给出一个方向，两个方向对 C5 的符号预测**相反**。这就是本报告对 C4/C5 的主要判断：它们不是一个机制，而是两个互相对冲的机制，净效应是经验问题，不是理论问题。

### D.0 动机条款（每个部件对应一条 Frederick DRRA 原文，`sources/pdftext/frederick_cba_fas.txt`）

| 模型部件 | 条款 | 行 |
|---|---|---|
| 开发商先沉没投资，再换取 freeze | 9.1C "Owner has already made substantial capital investments ... in reliance on the County's commitments ... will undertake further substantial capital investments" | `:1162-1172` [V] |
| freeze：县承诺不改 zoning | 9.1A "the County Zoning Laws shall be the County Zoning Laws in force on the Effective Date"；recital 12 "$100,000,000 ... in exchange for the County's commitment to refrain from changing the County Zoning Laws" | `:1148-1149`, `:89-98` [V] |
| 保留 health/safety 权力，但行使触发补偿 | 9.1B（县可依 §1-25-9(B) 适用新规，若 "essential to ensure the health, safety, or welfare"）+ 8.3 末句 "This Section does not limit the authority of the County Council ... to legislate ... It instead fixes the consequences" | `:1152-1160`, `:1085-1091` [V] |
| 补偿 = 已交付 benefits 的价值 + 物业市值下降 | 8.2(3) damages "shall specifically include ... the value of all Community Benefits delivered ... and an amount equal to the reduction in the market value of the Property" | `:1056-1063` [V] |
| 退款 hostage：县造成的 moratorium 超过 90 天则退还全部现金 | 9.4 "Should any moratorium ... caused by the County ... last more than ninety (90) days in the aggregate, Owner shall be entitled to a return of all funding provided to the County pursuant to Sections 4.5 and 4.6" | `:1212-1215` [V] |
| 扣发 permit 本身就是 moratorium | 9.4 定义 de facto moratorium 包括 "preventing the Owner from ... obtaining any ... building permit"；8.2 把 "imposition of any de facto moratorium" 列为县违约 | `:1198-1207`, `:1047-1049` [V] |
| 居民无 enforcement rights | 10.13 "not intended to create in the public or any member thereof, third party beneficiary status" | `:1353-1357` [V] |
| 补偿承诺本身不可信 | 10.14 Appropriation Contingency：县的财务义务 "contingent upon sufficient appropriations" | `:1359-1360` [V] |

最后一行很关键：8.2 的损害赔偿承诺受 10.14 约束，而 9.4 的退款对象是已经收到的现金。这就是下文 $\kappa$ 与 $s$ 的区别所在 [H]。

### D.1 基本设定

**主体。** 政府 $G$，开发商 $D$，社区 $C$（基线中被动，其福利进入 $G$ 的目标）。

**时序。**
- $t=0$：$G$ 提出合同 $\Gamma=(b,\varphi,s)$，$D$ 接受或退出。
- $t=1$：$D$ 沉没投资 $I$，支付 community benefits $b\ge 0$（现金）。其中份额 $s\in[0,1]$ 由 $G$ 持有且**可退还**（对应 cash to county + 9.4 refund + 10.13 exclusion）；份额 $1-s$ 直接归属社区且**不可退还**（对应 express third-party rights 或已交付的实物，如 Frederick 的 228 acres 土地转让）。
- $t=2$：外部性状态 $\theta\sim F$ 揭示，支撑 $[0,\bar\theta]$，密度 $f>0$；若项目不受限制运营，社区承受 harm $H(\theta)$，$H'>0$，$H(0)=0$。
- $t=3$：$G$ 选择 $a\in\{0,1\}$。$a=1$（动用 health/safety 权力）消除 harm，使 $D$ 的项目价值从 $V$ 降到 $(1-\delta)V$。若 $a=1$：$G$ 向 $D$ 支付补偿 $\varphi\delta V$，其中只有比例 $\kappa\in[0,1]$ 可信（10.14）；并退还 $s b$。

**支付。** $\mu\ge1$ 为公共资金的影子成本（Laffont–Tirole 意义上的 $1+\lambda_{\text{LT}}$，为避免与下文 $\lambda$ 冲突记作 $\mu$）；$\nu>0$ 为 $G$ 退还 $s b$ 时每美元的成本（若钱已花在学校上，退款等于从预算里再拿钱，$\nu=\mu$；若还在账上，$\nu$ 是社区失去这笔钱的政治成本 $\lambda$）；$\lambda>0$ 为 $G$ 对社区福利的权重。

$$U_G^{\text{ex post}}(a;\theta)=\lambda\big[(1-as)\,b-(1-a)H(\theta)\big]-a\,\big(\mu\kappa\varphi\delta V+(\nu-\lambda)s b\big)$$

（写成这样是为了让 $a=1$ 的净成本为 $K\equiv\mu\kappa\varphi\delta V+\nu s b$。）

$$\Pi_D=V-I-b-q\big[\delta V-\kappa\varphi\delta V-s b\big],\qquad U_C=b(1-qs)-\int_0^{\hat\theta}H\,dF,$$

其中 $q$ 为管制概率。纳税人总福利（社区 + 预算）：
$$W=b(1-qs)-q(1+\tau)\kappa\varphi\delta V-\int_0^{\hat\theta}H\,dF,$$
$\tau\ge0$ 为公共资金的无谓损失（$\mu=1+\tau$）。

**ex post 管制规则。** $G$ 管制当且仅当 $\lambda H(\theta)\ge K$，即 $\theta\ge\hat\theta(K)\equiv H^{-1}(K/\lambda)$；$q(K)=1-F(\hat\theta(K))$，$q$ 严格递减于 $K$。这一步就是 C1 与 C2：$K>0$ 使得管制在 $\theta\in[H^{-1}(0),\hat\theta)$ 上被"冷却"，而 $G$ 的法律权力并未被剥夺。**这是 liability rule 的定义**（Calabresi & Melamed 1972），不是新结果。

**ex ante 设计。** $G$ 在 $t=0$ 最大化 $W$，约束 $\Pi_D\ge0$，$\varphi\in[0,\bar\varphi]$，$s\in[0,1]$，$b\ge0$。

### D.2 Proposition 1（塌缩）

**命题 1.** 令 $\tau=0$。在参与约束取等的任何最优合同下，$W$ 只通过 $K$ 依赖于 $(\varphi,s)$；最优的 $K^*$ 实现 first-best 管制规则 $\hat\theta^*=H^{-1}(\delta V)$，即 $K^*=\lambda\delta V$。任何满足 $\mu\kappa\varphi\delta V+\nu s b=\lambda\delta V$ 的 $(\varphi,s)$ 都是最优的。

*证明.* 参与约束取等：$b(1-qs)=V-I-q\delta V(1-\kappa\varphi)$。代入 $W$（$\tau=0$）：
$$W=V-I-q\delta V(1-\kappa\varphi)-q\kappa\varphi\delta V-\int_0^{\hat\theta}H\,dF=V-I-q(K)\,\delta V-\int_0^{\hat\theta(K)}H\,dF.$$
补偿与退款作为 $G\to D$ 的转移在 $W$ 中完全抵消（它们只改变 $D$ 愿意支付的 $b$）。对 $K$ 求导：
$$\frac{dW}{dK}=\big[\delta V-H(\hat\theta)\big]f(\hat\theta)\,\frac{d\hat\theta}{dK},\qquad \frac{d\hat\theta}{dK}=\frac{1}{\lambda H'(\hat\theta)}>0,$$
在 $H(\hat\theta)=\delta V$ 处为零且由正变负，故 $\hat\theta^*=H^{-1}(\delta V)$，$K^*=\lambda H(\hat\theta^*)=\lambda\delta V$。$\square$

**驱动假设。** 可转移效用 + 参与约束取等。两者缺一则 $K$ 不再是充分统计量，但那只是因为 $D$ 的租金分配进入了 $W$，与"联合设计"无关。

**管理含义。** 在这个层面上，"是否给居民 enforcement rights"和"freeze 补偿多少"是同一个问题的两种说法：都只是在给县的事后管制定价。C4 成立但平凡——两者"jointly endogenous" 的方式是**彼此可以一比一替换**；C5 成立但平凡——$\partial\varphi^*/\partial s<0$ 沿着一条等 $K$ 线。

**最接近的已有定理。** (i) Calabresi & Melamed (1972)：liability rule 保留权利人的行动自由但要求事后补偿；(ii) Blume, Rubinfeld & Shapiro (1984, *QJE*) 与 Kaplow (1986, *Harv. L. Rev.*)：对政府行动的补偿决定政府的事后行为与私人的事前投资；BRS 的 $K$ 是 compensation level，这里多了一个 $s b$ 项但同样进入一个标量。(iii) 退款 hostage 的那一项：Williamson (1983, *AER*) "Credible commitments: using hostages to support exchange"——不同之处只在方向（hostage 由不会违约的一方交给可能违约的一方，违约则返还），这是 Williamson 模型里 "reciprocal exposure" 的镜像，不是新机制 [H]。

**命题 1 的一个推论（有限承诺）。** 若 $\kappa=0$（10.14 使损害赔偿不可信），则 $K=\nu s b\le\nu b$。由参与约束，$b\le \bar b\equiv (V-I-q\delta V)/(1-qs)$。若 $\lambda\delta V>\nu\bar b|_{s=1}$，则 $K^*$ 不可达：$s=1$ 是角点解，县仍然"过度"管制。承诺能力受 hostage 规模限制——这是 Thomas & Worrall (1994) obsolescing bargain 与 Kletzer & Wright (2000) 自执行主权合同的标准结构。**它给出一个可检验预测：freeze 交易中的现金 benefits 规模应与被保护的项目价值 $\delta V$ 成比例**，而不是（如 Jones 所示 NJ 非 freeze 交易那样）与项目成本的 0.17–0.50% 成比例。Frederick 的 $100M 对 15M sq ft 校园是否符合这一比例，我没有估算 [U]。

### D.3 Proposition 2（Direction A：公共资金有影子成本时，hostage 挤出补偿）

**额外假设 A.** $\tau>0$（公共资金有无谓损失）或等价地 $\mu>\nu$。

**命题 2.** 在假设 A 下，任何最优合同满足：$\varphi^*>0\Rightarrow s^*=1$。即县优先用"可退还的现金 benefits + 排除 third-party beneficiary"来提供承诺，损害赔偿只在 hostage 用尽后作为补充。

*证明.* $W=V-I-q(K)\delta V-\tau q(K)\kappa\varphi\delta V-\int_0^{\hat\theta(K)}H\,dF$。固定 $K$，$W$ 严格递减于 $\varphi$。故在 $K=K^*$ 的等值线上，$W$ 在 $\varphi$ 最小处最大；$\varphi$ 最小等价于 $s b$ 最大，即 $s=1$（若 $\nu b\ge\lambda\delta V$ 则 $\varphi^*=0$）。$\square$

**驱动假设。** 只有 $\tau>0$。它的实质是：退款是把开发商自己的钱还给它，补偿是从纳税人那里拿钱给它；前者没有 deadweight loss。

**管理含义。** 这给了 C3 一个**解释**而不只是描述：排除 third-party beneficiary 不是（或不只是）capture，而是让 benefits 可以作为 hostage 的必要条件——归属居民的权利无法在县违约时被收回。所以 C3 的不对称性是 C1/C2 承诺技术的**副产品**。这是我在四篇文献和 repo 里都没见到的表述。

**最接近的已有定理。** Laffont & Tirole (1993) 中影子成本 $1+\lambda$ 使任何从预算流出的转移都劣于不经预算的工具；Dewatripont (1988, *RES*) 用与第三方的合同作为承诺工具——这里的"第三方"是社区，而承诺的方向相反（社区的权利被削弱以增强政府承诺）[H]。审稿人会说：命题 2 是"shadow cost of public funds + hostage"的直接组合。我同意。它的价值在预测而不在定理。

**可检验预测（用 repo 的 clause data）。** 在 freeze 交易中，(a) cash benefits 应流向政府而非社区组织；(b) 应有 refund/suspension 条款；(c) 应排除 third-party beneficiary；(d) 这三者应共同出现，而在没有 freeze 的 CBA（Chun 的 private CBA）中不应出现 (b)。红队 `04` §6.3 已经记录了 (a)(c) 在 approved 文件中的共现；(b) 目前只在 Frederick（rejected）看到 [V per `14` §1]。**这是命题 2 最大的弱点：唯一给 refund 定价的文件被否决了。**

### D.4 Proposition 3（Direction B：freeze 交出执行杠杆，两工具变成互补）

**额外假设 B.** benefits 分两部分：$b=b_0+b_1$，$b_0$ 在 $t=1$ 交付（前置现金），$b_1$ 在 $t=4$（投运后）交付（年付、jobs、持续 mitigation）。$D$ 在 $t=4$ 决定是否交付 $b_1$，交付当且仅当预期惩罚 $\ge b_1$。执行技术三种：
1. **Permit leverage**：$G$ 在 $t=2$–$3$ 扣发 approval / CO，对 $D$ 成本 $\ell V\gg b_1$，对 $G$ 成本 0——但**只在 $\varphi=0$ 时可用**。在 freeze 下，扣发 permit 是 de facto moratorium（9.4 定义，8.2 违约），触发 $K$ 的全部代价。
2. **$G$ 诉讼**：成本 $c_G$，政治意愿 $w\in[0,1]$（Jones p.14：NY 在诉讼威胁下豁免 Atlantic Yards $5.25M 罚金；Chun §2.2：cities "prioritize completing projects over ensuring community benefits"）。
3. **居民诉讼**：仅当 $e=1$（express third-party rights，Jones IV.C）；成本 $c_C$（Chun §4.2.1.1 访谈：$80k–$100k），可信当且仅当 $c_C\le b_1$。

记 $\pi(\varphi,e)$ 为 $b_1$ 被交付的概率：
$$\pi(0,e)=1\ \ \forall e;\qquad \pi(1,0)=w;\qquad \pi(1,1)=\max\{w,\,\mathbf 1[c_C\le b_1]\}.$$

**命题 3.** 在假设 B 下，(i) $\pi$ 在 $(\varphi,e)$ 上是**超模**的：$\pi(1,1)-\pi(1,0)\ge\pi(0,1)-\pi(0,0)=0$，且当 $w<1$、$c_C\le b_1$ 时严格；即在 freeze 下居民 enforcement rights 是必要的互补品，在非 freeze 下是多余的。(ii) 若 $w<1$ 且居民诉讼不可信（$c_C>b_1$），则在 freeze 下最优 benefits 结构**前置**：$b_1^*=0$，$b_0^*=b$。

*证明.* (i) 直接由 $\pi$ 的定义。(ii) 在 freeze 下、$e=0$ 或 $c_C>b_1$ 时，$D$ 在 $t=4$ 以概率 $1-w$ 不交付且无后果，所以 $D$ 在 $t=0$ 对承诺 $b_1$ 的真实预期成本是 $w b_1$，参与约束按 $w b_1$ 计价；社区得到的也是 $w b_1$。把同一笔承诺改成 $t=1$ 交付的 $b_0$：$D$ 的成本与社区的收益都变成 $b_1$ 本身。对任何固定的 $D$ 事前成本，前置交付给社区的期望收益严格更高（$1>w$），故最优解中 $b_1^*=0$。$\square$

**驱动假设。** 技术 1 的可用性依赖 $\varphi$——freeze 把县最便宜的执行工具变成了违约。这一点有文本依据（9.4/8.2）和经验反例（Calverton，Chun §1：镇政府扣发 CO 直到履约）。

**管理含义。** 命题 2 说 freeze 下应排除居民权利（hostage 需要可收回）；命题 3 说 freeze 下居民权利是执行 deferred benefits 的唯一可信技术。两者的调和是命题 3(ii)：freeze 交易把 benefits **前置为现金**，于是既不需要居民权利来执行（没有 deferred 部分），又能把现金作为 hostage。这解释了 Frederick 4.5 的结构（$5M within 60 days, $25M at school-plan approval, 全部付给县）[V `:553-600` per `14`]，也与 Chun 的 RE/HCA 子样本（直接现金补偿为主、monitoring 薄）和 Jones 的 NJ 样本（一次性付款进市政账户）一致 [H]。

**最接近的已有定理。** Babich & Tang (2012, *MSOM*)：deferred payment 作为 hostage 在交付后发现缺陷时仍能威慑——这里方向相反：杠杆在前，所以交付要在前。Henry, Loseto & Ottaviani (2022, *MS*)：事后撤回越难，事前审批越严——命题 3(ii) 是其"审批 vs 事后"分工的一个版本。repo 的 `lit/reports/13` 已把这条线梳理为"执行杠杆随阶段衰减"；命题 3 的增量只是：**杠杆衰减是 freeze 内生造成的**，不是外生的阶段属性。

### D.5 C5 的符号

把命题 2 与命题 3 放在一起：
- 在 **deterrence** 维度（$K$），$\varphi$ 与 $s$（$=1-e$ 的粗略对应）是替代品：$\partial\varphi^*/\partial e>0$。
- 在 **delivery** 维度（$\pi$），$\varphi$ 与 $e$ 是互补品：$\partial\pi/\partial e>0$ 仅当 $\varphi=1$。

因此"strengthening community enforcement alters the optimal degree of regulatory commitment"（C5）的符号取决于 $b_0/b_1$ 的构成与 $w$、$c_C$。当 benefits 以前置现金为主（Frederick），替代效应主导；当 benefits 以 deferred 实物/jobs 为主（Nashville、Hunter's Point，Jones III.G 与 Chun §1），互补效应主导。**这不是一个定理，是两个定理的交界，净符号要靠数据。**

### D.6 反例与我可能错的地方

1. **退款是否比损害赔偿更可信？** 命题 2 的 $\kappa<1$、$\nu$ 的区分假定退回已收现金比支付损害赔偿更难赖掉。若县已把钱花在学校上，退款同样要 appropriation（10.14），$\nu=\mu$，则 $s$ 的优势只剩 $\tau$ 项。若 $\tau$ 也小（地方政府转移支付的无谓损失有限），命题 2 的角点解消失，回到命题 1 的无差异。这是我最可能错的地方，而且 reserved-powers doctrine 下 freeze 本身能否被法院执行也 [U]（红队 `04` §2.1 已标记）。
2. **投资内生化。** 我固定了 $I$。若 $I$ 内生，BRS (1984) 的 moral hazard 出现：$K$ 越高 $D$ 越过度投资。这会给 $K^*<\lambda\delta V$，但不会打破 $K$ 作为充分统计量——除非 $\varphi$ 与 $s$ 对 $I$ 的边际影响不同（它们对 $D$ 的保险作用每美元相同，所以不会）。
3. **社区主动。** 若社区是玩家（可以诉讼、可以政治施压），命题 3 的 $w$ 内生于社区的 coalition 能力（Chun §4.2.2.2），而 coalition 能力又可能被 CBA 签署本身削弱（Jones p.14 "a signed agreement may demobilize the very community power"）。这是一个更有趣的动态，但已经离开"最小模型"。
4. **命题 1 对 $G$ 目标函数的依赖。** 我让 $G$ 在 $t=0$ 最大化纳税人福利 $W$。若 $G$ 在 $t=0$ 的目标与 $t=3$ 不同（选举周期，Chun §5.1.3），则 $K$ 的选择本身是 political agency 问题（Besley & Coate），塌缩仍成立但 $K^*$ 不再是 first-best。

---

## Part E. 对抗性结论

### 裁决：**CONDITIONAL GO**，条件很窄；对 assignment 原来的问题（"how should ... be jointly designed"）本身是 **NO-GO**。

**NO-GO 的部分。** 原问题是规范性的联合最优设计问题。Part D 命题 1 表明，在三方最小模型里它塌缩为一维 deterrence level 的选择，而这个一维问题就是 Horn & Tangerås (2021) 的 carve-out compensation 加一项。四个候选 claim 里 C1、C2 已确立，C3 作为事实已确立。红队 `04` 用五道 gate 杀掉 R2-1 的理由（stabilization-clause 分类、BRS/Kaplow、Calabresi–Melamed）在加上投资条约文献后更强了。

**CONDITIONAL GO 的部分。** 一个正面（positive）问题存活：*为什么 approved 的 freeze 交易把 benefits 做成前置现金、付给政府、可退还、并排除居民权利？* Part D 给出一个机制（命题 2 + 命题 3(ii)）：承诺技术需要 hostage，hostage 必须可收回，可收回要求受益人无权利；而 freeze 又交出了执行 deferred benefits 的 permit leverage，所以 deferred benefits 没有可信执行技术，只能前置。这个机制与 capture 解释（Jones）可区分。它满足 CLAUDE.md 的要求——每个部件对应一条可核对的条款（D.0 表）。

**成为 GO 需要的三件事。**
1. **理论**：在一个模型里同时推出命题 2（替代）与命题 3（互补）并给出切换条件，证明净符号确实随 $b_0/b_1$ 翻转，而不是两个结果的拼接；明确与 Spiller & Moszoro (2014) 的替代结果区分——他们的第三方是对手，我们的是受益人，方向理应相反。
2. **数据**：用 repo 的 24 份文档做一张 2×2：freeze（有/无）× {cash-to-government share, refund/suspension clause, third-party exclusion}。预测：三者在 freeze 列共现，在非 freeze 列不共现。红队已记录 approved 文件中 (a)(c) 共现，但 (b) 只在 rejected 的 Frederick 出现——**这是现在最大的证据缺口**。Chun 的 72 份没有 freeze 变量，不能替代。
3. **法律核查（一天）**：reserved-powers doctrine 下 freeze 本身能否被执行（红队 `04` §2.1 已列为 [U]）；退回已拨付现金是否比损害赔偿更可信（命题 2 的 $\kappa<1$、$\nu$ 假设）。若两者都是"否"，命题 2 塌回命题 1。

**最可能使贡献冗余的单篇论文。** **Horn & Tangerås (2021), "Economics of International Investment Agreements," *J. Int. Econ.* 131:103433.** 理由：它已经在一个 bargained agreement 里有不可逆投资、不确定外部性、保留管制权、阈值以下全额补偿、以及 domestic chill 的福利刻画；Part D 命题 1 是它的一维化。它唯一没有的是第三方受益人的执行权——这正是本报告认为贡献必须落脚的地方。次强：Spiller & Moszoro (2014)，若本研究的 C5 结果是替代而非互补，它会被视为已预见。

**我最可能错的地方。** (i) 命题 2 依赖"退款比赔偿更可信"，而 10.14 的 appropriation contingency 可能同样约束退款；(ii) Frederick 是唯一有退款条款的文件且被否决了，所以"freeze 选择前置可退还现金"目前只有一个数据点且是反例性的；(iii) Part C 的 16 篇我没有读全文，模型要素来自 agent 转述，Horn & Tangerås 的 P1 是否真的是"全额/零"二值而不是更一般的 schedule，需要本人核对后再写进论文。

**建议的下一步（一周内）。** 先做第 2 件（clause 数据的 2×2），因为它最便宜且决定是否值得做第 1 件；若 (b) 在任何 approved 文件中都不出现，CONDITIONAL GO 降为 NO-GO，结论是"freeze 交易用 specific performance 而不是退款做承诺"，那是另一个问题（property rule vs liability rule），红队已判为标准。
