# 导师文献（lit/lit-search/）逐篇笔记（2026-10-01）

由三个子代理按原文 PDF 整理，每篇包含：引用、问题、模型、主要结果（原文编号）、方法、结构与验证、与 v2 的对应、与导师笔记的出入。PDF 抽取时被打散的公式已按上下文重建并注明。Chen et al. 与 Li et al. 的入门讲解另见 `11_lecture_chen_li.md`。

- 第一部分：合同类（Yu & Kong、Li et al.、de Zegher et al.、Chen et al.、Tian et al.）
- 第二部分：规划类（Adams et al.、Guajardo et al.、Wang et al.、He et al.、Jenkins et al.）
- 第三部分：行为实验与综述（Kagan et al.、Zhang et al.、Ferris & Philpott、Parker et al.）

# 第一部分：合同类
# 文献笔记 batch 1（对照 CBA v2：`model/stylized_model_v2.tex`）

说明：所有内容以 PDF 文本（pymupdf `get_text("blocks")`）为准。公式在抽取时常被打散（上下标、分式丢失），下面的公式是按上下文重建的，凡重建不确定处已注明。v2 的编号：Lemma 1（$T^*=1$）、Prop 1（enforcement-adjusted Samuelson）、Prop 2（holding period / liquidity）、Prop 3（pooling）、Prop 4（deposit 与 verification 互补）、Prop 5（shared deposit 下 verification 跨标准替代）、Prop 6（information rent 必须被 collateralize）。

---

## 1. Yu & Kong (2020) — Robust Contract Designs: Linear Contracts and Moral Hazard

### 1. 引用
Yimin Yu, Xiangyin Kong (2020). Robust Contract Designs: Linear Contracts and Moral Hazard. *Operations Research* 68(5): 1457–1473. DOI: 10.1287/opre.2020.1994. Area of Review: Revenue Management and Market Analytics。Online 2020-08-28。（JSTOR 封面只写 "Robust Contract Designs"，正文标题含副标题。）

### 2. 研究问题
为什么实践中 linear（commission）合同如此普遍，而经典 agency theory 给出的最优合同往往是非线性的（quota-bonus）？作者把原因归于 principal 对 effort-contingent 产出分布参数的 ambiguity：在 worst-case criterion 和 robust IC 下，linear 合同是唯一最优的。

### 3. 模型
- 参与者：一个 firm（principal，风险中性）、一个 agent（风险中性、limited liability；4.3 节为分段线性凹效用，5.4 节为 mean-variance）。单期。
- 决策：firm 选择产出依存支付 $w(\cdot)$；agent 选择 effort $e\in\{e_l,e_h\}$，成本 $c(e)$。
- 时序：firm 提供合同 → agent 接受/拒绝 → 选 effort → 产出 $Y$ 实现，双方可观测，支付 $w(Y)$。
- 信息：effort 不可观测；产出分布 $\Pr(Y=y_i\mid e)=a_i e$（$i=1..n$），$\Pr(Y=y_0)=1-\sum a_i e$；firm 只知道 $a$ 位于 ellipsoid
  $\mathcal U=\{\bar a+(\delta_1u_1,\dots,\delta_nu_n):\|u\|\le1\}$。
- 问题 (3)–(5)：
  $\max_{w}\min_{a\in\mathcal U}\sum_i a_ie_h(y_i-w_i)+(y_0-w_0)(1-\sum_ia_ie_h)$
  s.t. robust IC：对所有 $a\in\mathcal U$，高 effort 期望效用减成本 ≥ 低 effort 的（式 (4)）；limited liability $w_i\ge c(e_h)$（式 (5)）。
  令 $x_i=w_i-w_0$（bonus），$\Delta c=(c(e_h)-c(e_l))/(e_h-e_l)$，robust IC 变为 $\sum_ia_ix_i\ge\Delta c\ \forall a\in\mathcal U$（式 (10)）。

### 4. 主要结果
- **Lemma 1**（无不确定性 benchmark）：诱导低 effort 用固定工资 $c(e_l)$；诱导高 effort 有无穷多最优合同（满足 $\sum\bar a_i(w_i-w_0)=\Delta c$ 的任意 $w$），linear 只是其一。——没有 ambiguity 时合同形式不确定。
- **Lemma 2**（Ben-Tal et al. 2009）：$\min_{a\in\mathcal U}\langle x,a\rangle=\sum\bar a_ix_i-\sqrt{\sum\delta_i^2x_i^2}$，在 $x$ 上凹。——worst-case 等价于"均值减范数惩罚"的 surrogate utility。
- **Lemma 3**：原问题等价于 $\max_{x\ge0}V(y,x)$ s.t. $U(x)\ge\Delta c$，其中 $V=\sum\bar a_i(y_i-y_0-x_i)-\sqrt{\sum\delta_i^2(y_i-y_0-x_i)^2}$；约束在最优处取等号。——无穷多 IC 约束化为一个凸约束。
- **Lemma 4**：social problem $\max_x V+U$ 的解恰为 $x=\alpha(y_1-y_0,\dots,y_n-y_0)$，$\alpha\in[0,1]$，无其他解。——两方都有同质的范数惩罚，最小化"两段距离之和"的点在连线上。
- **Proposition 1**：最优 robust 合同是 affine 的 $w^*(Y)=\alpha^*Y-\alpha^*y_0+c(e_h)$，
  $\alpha^*=\Delta c/\big[\sum\bar a_i(y_i-y_0)-\sqrt{\sum\delta_i^2(y_i-y_0)^2}\big]$；任何其他形式都不最优；$\alpha^*$ 随 $\delta_i$ 递增、随 $y_i$ 递减。——ambiguity 让 agent 获益（佣金率更高），只要 $\delta>0$ 就唯一线性。Remark 6 承认应称为 affine。
- **Proposition 2**：worst-case 利润 $=[\sum\bar a_i(y_i-y_0)-\sqrt{\sum\delta_i^2(y_i-y_0)^2}-\Delta c]e_h+y_0-c(e_h)$；当 $\delta_i\equiv\delta$ 时在 $\delta$ 上线性递减，斜率 $e_h\sqrt{\sum(y_i-y_0)^2}$。——robustness 的价格。
- **Proposition 3**：若置信水平价值为 $Kq(\delta)$，最优 $\delta^*$ 随 $e_h$、$y_i$ 递减。——产出越高越值得花钱获取更准确的信息。
- **Lemma 5–7, Proposition 4**（agent 效用分段线性凹 $u(x)=\min_s\{k_s+b_sx\}$）：最优合同单调，在 changeover 点处有平台（progressive fixed payments），平台之间线性且 commission rate 递增。——解释带 cap 和多个阈值的 CEO 薪酬。
- **Proposition 5**（一般分布 + MLRP，ambiguity 集为 $\bar p(e)+f(e)\delta\xi$）：最优为 generalized linear：$y_i\le y_k$ 时付 $c(e_h)$，以上为 $\alpha^*(y_i-y_0)+c_i$；唯一最优。——阈值来自 MLRP，线性来自 robustness。
- **Proposition 6**（$\ell_p$-norm 集，$p>1$）：仍唯一线性，$\alpha_p^*$ 用对偶范数 $q$ 表达。
- **Proposition 7**（三档 effort）：诱导中等 effort 也唯一线性，$\alpha_m^*<\alpha_h^*$。
- **Proposition 8**（mean-variance agent）：唯一线性，$\alpha^*_{MV}$ 随 $\delta,\gamma$ 递增。
- Online Appendix C（未在正文展开）：加 robust participation constraint 只改变 base payment，不改结构。

### 5. 方法
Robust optimization 的对偶（Lemma 2/Lemma 8）把 robust IC 化为一个凸约束；把 principal 问题转为 social optimization（两方 surrogate utility 之和），用几何（点到点距离）证明唯一最优在连线上；分段线性效用用次梯度 KKT。证明在 online appendix。

### 6. 论文结构与验证
1 Intro；2 Literature；3 Model；4 Analysis（4.1 benchmark，4.2 robust contract，4.3 risk-averse agent）；5 Robustness checks（一般分布、$\ell_p$、多档 effort、mean-variance）；6 Conclusion。无数据、无数值实验（只有示意图 Figure 1–3）。

### 7. 与 CBA v2 的对应
- 变量对应：Yu 的 limited liability $w\ge c(e_h)$ ↔ v2 中城市不能向 developer 索取超过 deposit 的罚金（$\bar e$）；Yu 的 ambiguity 半径 $\delta$ ↔ v2 中城市对 detection probability $p_i$ 或 mitigation cost $C_i$ 的不确定性（v2 目前假设 $p_i$ 完全已知）。Yu 的"花钱缩小 $\delta$"（Prop 3）↔ v2 的 verification $v_i$（花 $\kappa_i$ 买信息）。
- 可借用的结果类型：(i) "robust IC 化为单一凸约束"的技术：若在 v2 中让 $p_i\in[\underline p_i,\bar p_i]$，robust 版 compliance 约束 $e_iq_i(T)\ge\Delta_i\ \forall p_i$ 立即由 $\underline p_i$ 决定，Prop 1 变为 $C_i'(m_i)(1+r/\underline p_i)=A_i$；若 ambiguity 是在 $C_i$ 或在两个标准的联合分布上，shared deposit 的约束 $e\,q_S\ge\Delta_S$ 对所有参数成立才需要 Yu 式的对偶化。(ii) "price of robustness 线性于 $\delta$"（Prop 2）可作为 v2 中 verification 价值的另一种表达。(iii) "simplicity is exact optimality" 的论证方式可用来回答为什么真实 CBA 是简单条款（固定现金 + 单一 security）。
- 没有覆盖、我们可补：Yu 只有一个 agent、一个产出、principal 是利润最大化者；没有公共物品、居民分组、预算 $K$，也没有 deposit 的持有成本 $r$ 与 holding period $T$。v2 的产出是二元的（comply/not，A7′），因此 Yu 的"linear vs nonlinear"问题在 v2 中退化；只有当 v2 改成连续的 compliance 程度或分阶段返还（Section 6 alternative V2）时，Yu 的结论才直接适用。

### 8. 与导师笔记不一致之处
- 导师写"risk-averse in extensions"：分段线性风险厌恶 agent 在正文 4.3 节（主分析），只有 mean-variance 在 5.4 robustness check。属于细节。
- 导师写"worst-case profit falls linearly in the radius"：PDF 中仅在 $\delta_i\equiv\delta$ 时成立（Prop 2 后半句）；一般情形是减去 $\sqrt{\sum\delta_i^2(y_i-y_0)^2}$。
- 导师提到的 2026 OR technical note（Yang and Xin）报告本文有错误：PDF 本身无法核实，需另查。
- 其余（ellipsoid、唯一 affine、commission 随半径增、无验证、结构）与 PDF 一致。

---

## 2. Li, Ashlagi & Lo (2023) — Simple and Approximately Optimal Contracts for Payment for Ecosystem Services

### 1. 引用
Wanyi Dai Li, Itai Ashlagi, Irene Lo (2023). Simple and Approximately Optimal Contracts for Payment for Ecosystem Services. *Management Science* 69(12): 7821–7837. DOI: 10.1287/mnsc.2021.4273. Online 2022-02-10。Special Section of Management Science on Business and Climate Change（accepted by Beril Toktay）。Open access CC BY-NC 4.0。

### 2. 研究问题
PES 项目常用 conditional（全保护才付钱）合同，实证效果从零到 50% 不等。当土地所有者的 baseline conservation 是私人信息（additionality 问题）时，conditional 合同什么时候有效？是否有不需要知道类型分布的简单合同能保证接近最优？

### 3. 模型
- 参与者：principal（项目设计者）与一个 agent（林地所有者），单期；类型 i.i.d. 抽取。
- agent：可观测初始林地 $a_0$；私人类型 $\theta\sim F$（baseline 保护比例），支撑 $[\underline\theta,\bar\theta]\subseteq[0,1]$；选择保护量 $a\in[0,a_0]$，成本 $c(a-\theta a_0)$，$x\ge0$ 时 $c(x)=\frac h2x^2$，$x<0$ 时为 0。
- principal：每单位保护森林价值 $k$；提供支付规则 $P(a)\ge0$（limited liability，可取非减），目标 $\mathbb E_\theta[ka-P(a)]$。保护量 $a$ 可观测、可合同化（无监督问题）。
- 最优直接机制：$\max\mathbb E[ka(\theta)-P(\theta)]$ s.t. IR、IC；虚拟值形式（式 (1)）
  $J(\theta)=ka-c(a-\theta a_0)-\frac{1-F(\theta)}{f(\theta)}a_0c'(a-\theta a_0)$。

### 4. 主要结果
- **Lemma 1**（MHR 下最优合同）：三段：$\theta\le\hat\theta_1$ 时 $a=\theta a_0$（不付钱）；中间 $a=\theta a_0+\frac kh-\frac{1-F}{f}a_0$；$\theta\ge\hat\theta_2$ 时全保护 $a_0$。阈值随 $k/(ha_0)$ 递减。——底部 pooling、中间 screening、顶部 pooling。
- **Lemma 2**：最优可用 affine 合同菜单 $\{p(\theta),T(\theta)\}$ 实现，$p(\theta)=k-ha_0\frac{1-F}{f}$（中段）。——但需要连续菜单和已知 $F$，实践不可行。
- **Lemma 3**：若 $k/(ha_0)\ge(1-\underline\theta)+1/f(\underline\theta)$，最佳 conditional 合同 = 最优合同（所有类型全保护）。——环境价值高时全有或全无就够了。
- **Lemma 4**：若 $k/(ha_0)\le\frac12(1-\underline\theta)$，最佳 conditional 合同就是 baseline（价格 0）。
- **Example 1–2**：单类型 $\theta=0$ 且 $k/(ha_0)\le1/2$ 时 conditional 回收 0% 最优收益；截断指数分布、中等 $k/(ha_0)=1/2$、$\lambda\to\infty$ 时比值趋于 0。——中间区域 take-up 太低。
- **Lemma 5**：若 $k/(ha_0)\le\mathbb E[\theta]$，最佳 linear 合同就是 baseline。
- **Example 3**：单类型 $\theta=0$ 时 linear 恰好得 1/2。
- **Theorem 1**：对任意 $k>0$ 和任意 $F$，价格 $p_L=k/2$ 的 linear 合同至少得到最优合同收益的一半。——distribution-free，并对 $h,a_0$ 的错设稳健；最坏情形是没有信息不对称的单类型（因凸成本 linear 不能达到 first best）。
- **Example 4 / Theorem 2**（conditional linear：$a\ge wa_0$ 时按 $p$ 付）：$w=\min\{k/(ha_0),1\}$、$p=\min\{k/2,ha_0/2\}$（按抽取文本重建）的合同总是优于 $p=k/2$ 的 linear 合同，并保证 ≥1/2。单类型例中最佳 conditional linear 达 100%。
- **Lemma 6–7, Theorem 3**（一般凸成本 $c''\in[l,u]$）：两类简单合同中较好者保证 ≥ $l/(2u)$ 的最优收益；阈值 $k^*=2u^2/(u+l)\cdot a_0$（抽取文本为 "$k^*\equiv 2u^2/(u+l a_0)$"，分式位置不确定）以下用 $p=k/2$ 的 linear，以上用价格 $\frac{ua_0}2(1-\underline\theta)^2$ 的 conditional。——一般成本下 linear 在 $k$ 大时失去保证。

### 5. 方法
标准 Mirrlees/Myerson screening（envelope、virtual value、MHR、ironing，Appendix A）；简单合同目标的 quasiconcavity/concavity（Appendix B）；近似比通过构造最优收益的上界（去掉 information rent 的 first-best 积分）逐点比较被积函数得到（Theorem 1 proof sketch，Appendix D 去掉 MHR）。

### 6. 论文结构与验证
1 Intro；2 Model（2.1 optimal contract）；3 Conditional contracts；4 Linear contracts；5 Numerical study（U.S. land use）；6 Extensions（conditional linear；general convex cost）；7 Conclusion；附录与 e-companion。
数值：使用 Mason & Plantinga (2013) 的 140 个美国地区（四类土地质量）baseline 分布与成本函数校准 $h$；$k\approx\$100$/单位面积（社会碳成本 $50/吨的两倍换算）。$k=100$ 时 130（conditional）/119（linear）个地区落在"无法改进 baseline"的区域；Montana 高质量土地 $k\in[45,350]$ 时 linear 优于 conditional（conditional 约 30%，linear >50%）。Brazil 只是 back-of-the-envelope 推算（$h$ 约为美国一半以下）。

### 7. 与 CBA v2 的对应
- 变量对应：Li 的 $\theta$（baseline 行为，私人信息）↔ v2 Prop 6 的成本类型 $\theta\in\{\theta_L,\theta_H\}$；但 Li 的私人信息是"本来就会做多少"（additionality），v2 是"做的成本"。对 CBA，"developer 本来就会用 closed-loop cooling"正是 Li 式的 baseline 私人信息，v2 尚未建模。Li 的 conditional（全或无）↔ v2 的 deposit 全额没收（A7′ 下 compliance 是二元的）；Li 的 linear（按单位付）↔ 按 $m_i$ 连续计价的方案。Li 的 $k$ ↔ v2 的 $A_i$（居民边际收益加总）；Li 的 $h$ ↔ $C_i''$。
- 重要的符号差别：Li 中 principal 付钱给 agent；CBA 中 developer 出钱（预算 $K$、项目价值 $V$），城市"付"的是批准/许可。v2 Prop 6 的 $T_k$ 是 developer 给居民的现金，等价于 Li 中的 $-P$。借用时需要把 limited liability（$P\ge0$）换成 developer 的 participation 和 $\bar e$。
- 可借用：(i) "distribution-free 简单合同 + 常数近似保证"的结果类型：v2 Prop 6 只有两类型、需要知道 $\nu$；可尝试证明"单一 package（不分菜单）+ deposit $=\theta_HC(m)/p$"至少得到最优菜单的某个比例，且比例与 $\nu$ 无关。(ii) 三区域结构（pool–screen–pool）可用于连续类型版本的 Prop 6。(iii) 用一个无量纲比值（$k/(ha_0)$）划分区域并配合真实数据定位案例，正好对应 v2 中 $r/p_i$ 的作用。
- 没有覆盖、我们可补：Li 假设保护量完全可观测，没有 detection、deposit、持有成本；v2 证明 information rent 需要被 collateralize（Prop 6），这在 Li 中不会出现。Li 无多标准、无居民分组与公平。

### 8. 与导师笔记不一致之处
- 导师列出的结果漏了 **Theorem 3**（一般凸成本下 $l/(2u)$ 保证，且 linear 在 $k$ 大时不再保证 1/2）。"linear 1/2 guarantee for any type distribution"仅在 quadratic cost 下成立。
- 导师写"a conditional-linear contract weakly improves on it"：PDF Theorem 2 说的是特定 distribution-free conditional linear 合同"always achieves higher payoff than"$p=k/2$ 的 linear 合同（措辞为 higher，未说 strictly），基本一致。
- 导师写"Brazil argued to sit in the regime where linear beats conditional"：PDF 中是在"假设 Brazil 的 baseline 分布类似美国高质量土地"前提下的粗算，作者自己说是 back-of-the-envelope。
- 引用：导师写 "Li, Ashlagi and Lo (2023, online 2022)… MS 69(12)"，与 PDF 一致（页码 7821–7837）。

---

## 3. de Zegher, Iancu & Lee (2019) — Designing Contracts and Sourcing Channels to Create Shared Value

### 1. 引用
Joann F. de Zegher, Dan A. Iancu, Hau L. Lee (2019). Designing Contracts and Sourcing Channels to Create Shared Value. *Manufacturing & Service Operations Management* 21(2): 271–289. DOI: 10.1287/msom.2017.0627. Online 2017-10-16。M&SOM Special Issue on Value Chain Innovations in Developing Economies。

### 2. 研究问题
供应商承担新技术（MIG 轮牧）的成本、收益却主要流向下游买方（topmaker 的 process yield）。买方需要改变 sourcing channel（commodity 混合 vs direct sourcing）、改变合同结构（linear vs bonus），还是两者都要，才能诱导采用并创造 "shared value"？

### 3. 模型
- 参与者：一个 buyer（topmaker，Stackelberg leader，全部议价权）与 $N$ 个 farmer；产量固定 $w_i$，$\sum w_i=1$，$w_1\le\dots\le w_N$。单期。
- farmer 决策：选合同 $\kappa_i\in\{ic,cc\}$（incentive vs commodity）与是否采用 $m_i\in\{0,1\}$。单位成本 $c_p(1)>c_p(0)$，$\Delta c_p=c_p(1)-c_p(0)$。
- yield：$Y_m\in(0,1)$ 随机，均值 $\mu_m$，$\Delta\mu=\mu_1-\mu_0>0$；buyer 以 $c_t$ 卖出。假设 $\Delta c_p<c_t\Delta\mu$（集中决策下采用有利，式 (1)）。
- 支付：$c_g\in\mathcal V$（非负、非减）。
  - Commodity channel：混合后只观测平均 yield，按期望 $\mathbb E[\bar Y]$ 付统一单价；buyer 利润 $\mathbb E[\bar Y]c_t-c_g(\mathbb E\bar Y)$，farmer $w_i[c_g(\mathbb E\bar Y)-c_p(m_i)]$。Benchmark commodity 合同（问题 (3)）：$c_g^{cc}(x)=\frac{c_p(0)}{\mu_0}x$（Lemma 1）。
  - Direct sourcing：观测个人 yield，按 $c_g(Y_{m_i})$ 付。问题 (10)：$\max\ \mu_1c_t-\mathbb E[c_g(Y_1)]$ s.t. (P1) $\mathbb E c_g(Y_1)-c_p(1)\ge\mathbb E c_g(Y_0)-c_p(0)$；(P2) $\mathbb E c_g(Y_0)-c_p(0)\ge0$（commodity 合同总是可选的外部选项）。
  - 合同族：two-piece linear $c_g(x)=\beta_1x+\beta_2(x-\theta)^+$。
- 信息：成本与 yield 分布为共同知识；采用决策没有直接写进合同（通过 (P1) 体现）。Commodity 下要求 pure-strategy NE 唯一。

### 4. 主要结果
- **Lemma 1**：benchmark commodity 合同为线性，nominal rate $c_p(0)/\mu_0$。
- **Theorem 1**（commodity channel 唯一均衡）：(i) 若 $w_1\ge(\Delta c_p/\Delta\mu)(\mu_0/c_p(0))$，只用 commodity 合同即全部采用；(ii) 若不满足但 $w_N\ge\Delta c_p/(c_t\Delta\mu)$，buyer 提供分段常数 incentive 合同，只有大农户（$S^{ic}$）采用，所有农户都选 incentive 合同（小户搭便车）；(iii) 若 $w_N<\Delta c_p/(c_t\Delta\mu)$，没有采用（"growing to meet minimum specs"）。——混合使个人贡献被稀释，碎片化供给下无法激励。
- **Definition 1–2**：cost elasticity of process yield $\varepsilon=\frac{c_p(0)}{\Delta c_p}\cdot\frac{\Delta\mu}{\mu_0}$（定义式在抽取中丢失，此式取自 5.1 节正文 "$\varepsilon=(c_p(0)/\Delta c_p)(\Delta\mu/\mu_0)$"）；$\varepsilon<1$ "expensive"，$\ge1$ "cheap"，$\ge1/w_1$ "very cheap"。
- **Theorem 2**（Assumption 1：$\mu_0\mathbb E(Y_1-\theta)^+\ge\mu_1\mathbb E(Y_0-\theta)^+$，即 harmonic mean residual life order）：给定 $\theta$，LP 解为 $\beta_2(\theta)=\frac{c_p(1)\mu_0-c_p(0)\mu_1}{\mu_0\mathbb E(Y_1-\theta)^+-\mu_1\mathbb E(Y_0-\theta)^+}$，$\beta_1(\theta)$ 类似；且 $\beta_2\ge(>)0\iff\varepsilon\le(<)1$。——技术贵时最优合同凸（要 bonus），便宜时凹或线性。
- **Theorem 3**：在 online appendix（正文仅提及：$\varepsilon>1$ 时高 yield 的单价低于 nominal commodity rate）。
- **Theorem 4**（Shared value contract）：$\varepsilon\ge1$ 时，direct sourcing + 原 nominal commodity rate 即可诱导采用；$\varepsilon>1$ 时严格创造 shared value。——只换渠道、不换合同。对应 New Zealand。
- **Corollary 1**：$\varepsilon<1$ 时 direct sourcing + nominal rate 不能诱导采用。
- **Theorem 5**（Optimal contract）：$\varepsilon<1$ 且 $Y_1\ge_{mrl}Y_0$ 时存在 $\xi>0$，任意 $\theta^*\in[\xi,\bar y_1)$ 配 Theorem 2 的 $\beta$ 都最优；buyer 拿走全部供应链利润，每单位利润增加 $c_t\Delta\mu-\Delta c_p$。——阈值退化（可用来降低方差和估计误差，Figures 4–5 的 Monte Carlo 建议 $\theta$ 取低）。
- **Theorem 6**（Shared value contract）：总存在一个 bonus 合同（$\theta>0,\beta_2>0$）创造 shared value；linear 合同（$\theta=0$）创造 shared value 当且仅当 $\frac{c_t\Delta\mu-\Delta c_p}{c_t\mu_0-c_p(0)}>\frac{\Delta\mu}{\mu_0}$（式 (12)，右边按抽取文本重建，可能不完整）。——线性价格溢价（认证常用）可能让买方亏损。

### 5. 方法
闭式均衡分析（commodity 下的同时博弈、唯一均衡）；direct sourcing 下对固定阈值求解 LP，再对阈值优化；stochastic orders（harmonic mean residual life、mean residual life）保证 bonus 结构可行与最优；Monte Carlo 研究方差与估计误差。

### 6. 论文结构与验证
1 Intro；2 Literature；3 Model（3.3 假设讨论）；4 Commodity-based sourcing；5 Direct sourcing（5.1 cheap，5.2 expensive）；6 A puzzle revisited（6.1 参数估计与假设检验，6.2 供应链收益）；7 Conclusion（7.1 Extensions：farmer 议价力 / Nash bargaining、status quo 已有部分采用、规模相关成本；7.2 future research）。
数据：Nature Conservancy / Patagonia Inc. / Ovis XXI 项目 2011–2014 农场 top-yield 数据，分层后由 142 户降为 63 户；$\Delta\hat\mu=5.21\%$，$\hat\mu_0=61.81\%$，成本上升 9%，判定 $\varepsilon<1$（expensive）；Figure 6(c) 验证 Assumption 1 与 mrl order；供应链利润估计提升 6.9%。作者明确说数据非随机实验、样本小、结果需谨慎。

### 7. 与 CBA v2 的对应
- 变量对应：commodity 合同作为总是可选的外部选项 ↔ v2 中 developer 的 participation（v1/v2 用 $K$ 概括，Prop 6 用 $V$）；"commodity 混合使个人贡献不可归属" ↔ v2 shared deposit（只要任一违规就全额没收，信号不分标准）。"direct sourcing 观测个人 yield" ↔ v2 的 verification $v_i$（花钱让违规可归属/可检测）。$\varepsilon$ ↔ v2 中比较收益与成本的无量纲比，例如 $A_i/[C_i'(1+r/p_i)]$。
- 可借用：(i) "渠道与合同必须一起设计"的结论形式直接对应 v2 Prop 4（deposit 与 verification 互补）：没有 verification（渠道），deposit（合同）无效；反之亦然。可以仿照 Table 3 给出"何时只需 deposit、何时只需 verification、何时两者都要"的区域划分。(ii) 结论中的政策含义：政府/NGO 补贴到 $\varepsilon\ge1$ 以避免复杂合同 ↔ CBA 中州政府/公用事业补贴降低 $C_i$，使简单 security 就够。(iii) 用一个比值把真实案例（NZ vs Argentina）归入不同区域的写法，可用于把 DeForest、Lancaster 等案例按 $r/p_i$ 分区。
- 没有覆盖、我们可补：de Zegher 没有 deposit、没有持有成本、没有 detection 概率（direct sourcing 下 yield 完全可观测），没有第三方受益者（居民），也没有公平。其 $N$ 个 farmer 的"大户才值得激励"与 v2 的多标准 pooling（Prop 3）结构相似但对象不同：v2 中是一个 agent 的多个义务，de Zegher 中是多个 agent 的一个义务。v2 数据观察 1（security 从不 pooled）可借 de Zegher 的"归属性"论证：pooled 信号让 developer 无法证明是哪一项合规，可能是 separate 的理由之一。

### 8. 与导师笔记不一致之处
- 导师称 commodity channel 的摩擦为 "team moral hazard"：PDF 没有用这个词，PDF 的描述是 blending 后只观测平均 yield、按期望付价；属于导师的解读，可以保留但不宜作为原文表述引用。
- 导师写 "a single cost elasticity ratio determines whether a linear payment on realized yield suffices (elasticity at least 1)"：PDF 中 $\varepsilon\ge1$ 时充分的是"direct sourcing + nominal commodity rate"（Theorem 4），而 Theorem 2 显示 $\varepsilon>1$ 时最优合同其实是凹的（$\beta_2<0$），不是线性。
- 导师写 "Validation: 63 farms' yield data (2011–2014)"：一致，但 PDF 注明原为 142 户，分层后保留 63 户。
- 引用（M&SOM 21(2)，非 MS）与 PDF 一致。

---

## 4. Chen, Sun & Xiao (2020) — Optimal Monitoring Schedule in Dynamic Contracts

### 1. 引用
Mingliu Chen, Peng Sun, Yongbo Xiao (2020). Optimal Monitoring Schedule in Dynamic Contracts. *Operations Research* 68(5): 1285–1314. DOI: 10.1287/opre.2019.1968. Area of Review: Operations and Supply Chains（Contextual Areas）。

### 2. 研究问题
Agent 的努力可降低 adverse events（Poisson）的到达率；努力不可观测，除非 principal 付费监督（监督保证努力）。在 limited liability 下，principal 应如何随时间安排支付与监督，以最低的支付加监督成本持续诱导努力？

### 3. 模型
- 参与者：risk-neutral principal（折现率 $r$）与 agent（折现率 $\rho\ge r$）；连续时间、无限期；principal 有承诺能力。
- Adverse events：Poisson，努力时率 $\lambda=\bar\lambda-\Delta\lambda$，否则 $\bar\lambda$；每次损失 $K$。
- Agent 努力成本流 $b$（由 principal 补偿），limited liability（只能 principal 向 agent 付钱）：$dL_t=dI_t+\ell_tdt$，$dI_t,\ell_t\ge0$。
- 监督：$m_t\in\{m,0\}$ 的流成本，监督期间保证努力；可在到达时以概率 $y_t$ 随机开始监督。
- 状态变量：promised utility $W_t$；IR：$W_t\ge0$。
- Lemma 1 (PK)：$dW_t=(\rho W_t-b\mathbb 1\{\text{shirk}\}+\lambda_t(y_tH^s_t+(1-y_t)H^n_t))dt-H^s_tdN^s_t-H^n_tdN^n_t-dL_t$（按抽取重建）。
- 关键比值 $\beta=b/\Delta\lambda$：每次到达需要的最低效用惩罚。
- 条件 (3) $m\le K\Delta\lambda-b$：此时总诱导努力。
- Principal 目标：$U(\Gamma)=\mathbb E\int e^{-rt}(-K\,dN_t-m_tdt-dL_t)$（$R$ 归一化为 0，努力补偿 $b$ 在背景中）。

### 4. 主要结果
- **Lemma 2**：合同 IC 当且仅当不监督时每次到达的期望下跳 $\ge\beta$。
- **Corollary 1**：任何 IC 合同在 $W_t<\beta$ 时必须监督。——limited liability 下效用不足以承受惩罚时只能靠监督。
- **Lemma 3**：verification 引理（凹、上有界、$F'\ge-1$ 的 $F$ 若使某过程非正，则 $F(w)\ge U(\Gamma)$）。
- **Definition 1–2**：确定性合同 $\Gamma_d(w;s,\bar w)$：$W<s$ 时监督，$W$ 以 $\rho W$ 增长；$W\in[s,\bar w)$ 时不监督，每次到达下跳 $\beta$，否则以 $\rho W+\beta\lambda$ 增长（$\beta\lambda$ 为 information rent）；$W=\bar w$ 时付流 $\ell=\rho\bar w+\beta\lambda$。随机化合同 $\Gamma_r(w;\bar w)$：在 $[\beta,2\beta)$ 内到达后随机跳到 0 或 $\beta$。
- **Proposition 1**（$\rho=r$，外生上界 $\bar w$）：值函数在 $[0,\beta)$ 线性、$[0,\bar w]$ 严格凹、$F'(\bar w)=-1$；值函数随 $\bar w$ 增（infinite back-loading，因此需外生 $\bar w$）。
- **Proposition 2 / Theorem 1**（$\rho=r$）：$\Gamma_d(w^*;\beta,\bar w)$ 与 $\Gamma_r(w^*;\bar w)$ 同样最优；监督当且仅当 $W<\beta$。若 $m<r/J'(\bar w)$，$w^*=0$，总是监督。
- **Lemma 4, Proposition 3, Lemma 5**（$\rho>r$，高监督成本）：监督阈值 $\alpha$ 由 smooth pasting 决定，$\alpha_\theta\ge\beta$；存在内生上界 $\bar w^*$。
- **Proposition 4 / Theorem 2**（$\rho>r$, $m\ge\bar m$）：值函数严格凹；最优合同为 $\Gamma_d(w^*;\alpha_{\bar\theta},\bar w^*)$，阈值可严格高于 $\beta$，此时 IR 可能永不紧。——提高阈值缩短监督期，在监督昂贵时值得多给 agent 效用。
- **Proposition 5 / Theorem 3**（$\rho>r$, $m<\bar m$）：最优是总是监督，$F(0)=-m/r$；值函数按 $m<\underline m$、$[\underline m,\hat m)$、$[\hat m,\bar m)$ 有三种形式；随机化合同 $\Gamma_r$ 达到。
- 4.3 节（外生上界 $\bar w<\bar w^*$）：阈值 $\bar m(\bar w)\ge\bar m$，更倾向于总是监督。
- **Proposition 6**：$\bar m$ 的闭式，例如 $r\in(0,\rho-\lambda]$ 时 $\bar m=(\rho+\lambda)\beta$。
- **Proposition 7 + Algorithm 1**：shooting + 二分法求值函数。
- **Section 6**（简单 cyclic schedule：付流直到一次到达，然后监督固定时长 $T$）：等折现时最优 $\ell^*$、$T^*$ 有闭式；$m\le(\lambda+\rho)^2\beta/\lambda$ 时首次到达后永久监督。数值（Figure 6）：$m$ 高或两折现率接近时 cyclic 明显次优。
- **Section 7**：若条件 (3) 不成立，最优是不监督、允许偷懒，等价于用 $m=K\Delta\lambda-b$ 解同一问题。
- **Appendix E**（多为讨论/猜想）：E.1 启动监督的固定成本 → 预计 (s,S) 式双阈值（"we expect"）；E.2 一般到达成本；E.3 agent 更有耐心（未解决）；E.4 imperfect monitoring（仅讨论）；E.5 可替换 agent（一个数值例，Figure E.1）。

### 5. 方法
随机最优控制，状态为 promised utility；Martingale representation（Brémaud）推出 PK；HJB/delay differential equation（DDE）；smooth pasting；值函数凹性 + verification theorem（Lemma 3）；shooting method 与二分法。

### 6. 论文结构与验证
1 Intro（含文献）；2 Model（agent utility、IC、principal utility）；3 Equal discount rate；4 Different discount rates（高/低监督成本、外生上界）；5 Computation；6 Simple cyclic monitoring schedule；7 Concluding remarks；Appendices A–E。只有示意性数值（Figures 1–6，如 $\lambda=10,\beta=1,r=0.99,\rho=1.5$），无数据。应用例子为 Accenture 为泰国 Kbank 提供 IT 支持。

### 7. 与 CBA v2 的对应
- 变量对应：adverse event 到达 ↔ v2 中违规被检测到（per-year detection prob $p_i$）；$\beta=b/\Delta\lambda$ ↔ v2 中 $\Delta_i/q_i$ 或 $\Delta_i/p_i$（让违规不划算的最低罚金）；limited liability 与 $W\ge0$ ↔ v2 的 deposit 上限 $\bar e$；监督流成本 $m$ ↔ v2 的 $\kappa_i$；$\rho>r$（agent 更不耐心）↔ v2 的 holding cost $r$（developer 资金成本高于城市）。
- 关键差别（也是机会）：Chen 的努力是每时每刻的流决策，正是 v2 用 A7′（一次性投资）排除掉的情形（v2 说 operating limits 如每日用水需要多期模型，并在 "Open" 中列出）。Chen 给出了这个多期模型的现成技术：promised utility + Poisson + 阈值监督。在 CBA 中可把"剩余 deposit 余额"解释为 promised utility：违规被发现 → 扣减（下跳）；无违规 → 逐步返还（对应 Lancaster 的分步 step-down，数据观察 2）；余额低于 $\beta$ → 必须启动 verification（Corollary 1 的 CBA 版本："deposit 用完后只能靠检查"）。
- 可借用结果类型：(i) 监督由状态（过往表现）触发、而非按日历（与 v2 的固定 $T$、固定 $v_i$ 相对照）；(ii) cyclic（日历式）schedule 的次优性量化，对应现实 CBA 的年度报告条款（DV17）；(iii) "监督昂贵时宁可多给 agent 效用（阈值 > $\beta$）"可对应 v2 中"liquidity 紧时用更长 $T$"（Prop 2）的取舍。
- 没有覆盖、我们可补：Chen 中 agent 不能交 bond（只能 principal 付钱给 agent），CBA 中 developer 先交 deposit，现金流方向相反，需要重写 PK；Chen 的监督是完美的（保证努力），v2 的 verification 是提高检测概率（不完美），这正是 Chen E.4 留下的问题；Chen 单任务，v2 有两个标准及 pooling（Prop 3、Prop 5）；没有居民、预算 $K$、公平。

### 8. 与导师笔记不一致之处
- 导师写 "extensions in appendix (fixed monitoring start-up cost, imperfect monitoring, agent replacement)"：PDF Appendix E 的标题是 "Further Discussions"，E.1 与 E.4 只是定性讨论/猜想（"we expect"），没有定理；E.5 只有一个例子。不宜引用为已证明的扩展。
- 导师写 "with equal discount rates the optimal contract is a threshold policy"：需补充两点：等折现时必须引入外生上界 $\bar w$（否则 infinite back-loading），且确定性阈值合同与随机化合同同样最优（Prop 2/Theorem 1）。
- 导师写 "low monitoring cost leads to always-monitor"：一致（Theorem 3，$m<\bar m$）。
- 导师写结构 "intro, model, equal discount rates, different discount rates, computation, simple cyclic schedule, conclusion"：一致，但文献综述并入 Intro，没有独立 literature 节。

---

## 5. Tian, Astashkina & Duenyas (2025) — Dynamic Contract Design in the Presence of Double Moral Hazard

### 1. 引用
Feng Tian, Ekaterina Astashkina, Izak Duenyas (2025). Dynamic Contract Design in the Presence of Double Moral Hazard. *Management Science* 71(8): 6475–6494. DOI: 10.1287/mnsc.2022.01169. Online 2024-11-05。Accepted by Ilia Tsetlin, behavioral economics and decision analysis。

### 2. 研究问题
Principal 雇 agent 经营业务，顾客从可观测（online）与不可观测（offline）两个渠道到达；agent 既可偷懒（不努力提高到达率），也可截留现金（少报 offline 顾客）。在这一 double moral hazard 下，最优动态合同是什么？动态定价与（全/部分）监督这两种工具如何使用、孰优？

### 3. 模型
- 参与者：principal 与 agent，风险中性，共同折现率 $r$（EC.5.2 推广到不同折现率），连续时间无限期，principal 承诺。
- 到达：agent 付流成本 $c$ 努力时总到达率 $\mu$；以概率 $p$ 进入不可观测渠道（价格 $R_u$），$1-p$ 进入可观测渠道（价格 $R_o$）。$N^o$ 双方可观测，$N^u$ 仅 agent 观测，agent 报告 $\hat N^u$。
- 合同 $\gamma=(L,\tau)$：支付（瞬时 $I_t\ge0$ 与流 $\ell_t\ge0$）和终止时间；limited liability；agent 可退出（IR：$W_t\ge0$）；假设 $W_t\le\bar W<\infty$。
- 总价值 $V=\mu(pR_u+(1-p)R_o)-c$；adjusted effort cost $\beta=c/\mu$；假设 $pR_u+(1-p)R_o\ge\beta$（式 (4)）。
- Lemma 1 (PK)：$dW_t=rW_tdt-c(1-\mathbb 1[\nu_t=\mu])dt-dL_t+H^u_t(d\hat N^u_t-\nu_tp\,dt)+H^o_t(dN^o_t-\nu_t(1-p)dt)$（按抽取重建）。
- IC（Lemma EC.1）：truth-telling $H^u_t\ge R_u$；effort $pH^u_t+(1-p)H^o_t\ge\beta$。两约束不可分。

### 4. 主要结果
- **三种情形**（3.2 节）：(1) $c\le\mu pR_u$：只有 truth-telling 紧，$H^u=R_u$, $H^o=0$，tenure 阈值 $\bar w_1=\mu pR_u/r$；(2) $\mu pR_u<c<\mu R_u$：两者都紧，$H^u=R_u$, $H^o=\beta^o=(c-\mu pR_u)/(\mu(1-p))$；(3) $c\ge\mu R_u$：只有 effort 紧，$H^u=H^o=\beta$，tenure 阈值 $\bar w_2=c/r$。共同结构：probation（无到达时 $W$ 下降、到达时上跳）→ $W$ 到 0 终止，或到 tenure 阈值后不再终止并开始付钱。
- **Definition 1 / Theorem 1**：上述合同 $\gamma^*(w_0)$ 在全合同空间 $\Gamma$（允许偷懒或谎报）中最优。——revelation principle + 诱导全努力是 Pareto 改进。
- **Properties 1–4**（动态定价，两点价格集 $\{R_h,R_\ell\}$）：(1) jump 规则同上；(2) 只用 $R_u=R_o=R_h$ 或 $R_u=R_h,R_o=R_\ell$；(3) 存在 tenure 阈值 $\bar w_p$；(4) 存在切换点 $w_p$：$W\ge w_p$ 两渠道都高价，$W<w_p$ 降低可观测渠道价格，把顾客推向可观测渠道。
- **Definition 2 / Proposition 1**：动态定价合同 $\gamma_p$ 的值函数凹、可微，在 $\Gamma_p$ 中最优。——表现越差，价格越低。
- 4.4 节数值：480 组参数，26 组不雇佣，104 组只有动态定价下有正利润（且双方都更好），其余 350 组平均比值 1.08；连续价格集下性质保持（EC.3.5）。
- **Definition 3**（全监督）：只在 $W$ 到 0 时开始监督并永久持续（代替终止），条件 $m\le\mu[pR_u+(1-p)R_o]-c$（式 (16)）。
- **Definition 4 / Proposition 2**（只监督到达的部分监督，情形 1）：$W$ 低于阈值 $w^1_{ma}$ 时监督，此时两种到达都奖励 $\beta$，$W$ 下降更慢；可退出监督区或被终止。情形 2 类似；情形 3 部分监督无用，退回基准合同。EC.4.9：只监督努力的类似结构。
- **Proposition 3**：情形 1 中"监督到达"总优于"监督努力"；情形 3 相反；情形 2 都可能，给出"监督努力"更优的充分条件。——监督占主导的那个 moral hazard。
- **Proposition 4**：令 $m_c=m_e+m_a$，固定一个部分监督成本，存在阈值使另一部分监督优于全监督当且仅当其成本 ≥ 阈值（抽取文本残缺，具体不等号方向未能完整读出）。
- **Proposition 5**：存在 $m^*$，动态定价优于全监督当且仅当 $m\ge m^*$。数值（Figure 7）：$c$ 很小或很大、或 $p$ 大时动态定价更优。Figure 8：全监督总是伤害 agent；$p$ 高时动态定价对双方都有利。

### 5. 方法
连续时间随机最优控制（Poisson 跳过程），promised utility 为状态；Martingale representation 得 PK；HJB 方程；值函数凹性 + verification（online appendix EC.2–EC.4）；数值求解 HJB。

### 6. 论文结构与验证
1 Intro（动机例子：McDonald's、Dunkin'、Roto-Rooter、7-Eleven 诉讼；Pierce et al. 2015 的 7% 收入损失）；2 Literature；3 Baseline model；4 Dynamic pricing；5 Monitoring（全监督、部分监督、比较）；6 Baseline vs dynamic pricing（vs full monitoring）。正文没有独立的 conclusion 节。验证只有数值（480 组网格与 Figures 5–8），无数据。扩展在 online appendix：连续努力水平（EC.5.1）、不同折现率（EC.5.2，低效用区随机终止）、unobservable 渠道与 principal 无关的变体（EC.5.3）、平台情形（EC.7）。

### 7. 与 CBA v2 的对应
- 变量对应：Tian 的两类 moral hazard（偷懒 + 截留/谎报）↔ CBA 中 developer 既可能不做 mitigation（v2 的 $\Delta_i$），又可能在自我报告（DV17 reporting duty）中谎报；v2 目前把报告义务压缩进 $p_i$，没有单独的谎报约束。Tian 的全监督 vs 部分监督 ↔ v2 对两个标准分别购买 verification（$v_1,v_2$，成本可加，与 $m_c=m_e+m_a$ 的设定相同）。Tian 的终止 ↔ CBA 的 cure/penalty/termination 条款（DV20–DV22，v2 表中标为 "not yet"）。
- 可借用：(i) Proposition 3 的"监督占主导的那个约束" ↔ v2 Prop 5(a)（shared deposit 下只有 verify 紧约束对应的标准才有价值）；两者结论形式相同，可互相印证并在文献讨论中说明 v2 是静态、多标准、带 collateral 的版本。(ii) 动态定价把顾客推向可观测渠道 ↔ v2 Corollary（预算向现金倾斜，因为现金在签约时支付、无需执行）；两篇都在说"改变环境、让交易落在可观测的维度"可替代监督。Proposition 5 的"环境工具优于监督当且仅当监督成本 ≥ 阈值"是 v2 可以直接仿照的命题：比较"多用现金"与"买 verification"。(iii) "全监督只在表现最差时启动、代替终止" ↔ CBA 中 deposit 耗尽后才启动第三方审计的设计。
- 没有覆盖、我们可补：Tian 是利润最大化 principal 与单一 agent，没有公共物品、居民分组与公平；agent 不交 deposit；不考虑多义务的 pooling。v2 的 Prop 3、Prop 5 与 Prop 6（collateralized rent）在 Tian 中都没有对应。

### 8. 与导师笔记不一致之处
- 导师在 cross-cutting 第 3 条写 Tian 的 outside option 是 "quit option, extension"：PDF 中 agent 可退出（IR $W_t\ge0$）是 baseline 模型的一部分，不是扩展。
- 导师写 "480-case grid; average 8% principal gain from pricing"：平均比值 1.08 只针对 480 组中的 350 组（另有 26 组不雇佣、104 组只有定价下有正利润）。
- 导师写 "Structure: intro, literature, baseline model, dynamic pricing, monitoring, comparison"：一致，补充正文无 conclusion。
- 其余（三种情形、probation/tenure、两点价格、全监督替代终止、部分监督阈值、Prop 5 阈值）与 PDF 一致。

# 第二部分：规划类
# 文献笔记 batch 2（对照 CBA stylized model v2）

说明：所有内容依据 PDF 文本（pymupdf 抽取）。v2 指 `model/stylized_model_v2.tex`：Prop.(enforcement-adjusted Samuelson) $C_i'(m_i^*)(1+r/p_i)=A_i$；Lemma (T*=1)；Prop.(holding period)；Prop.(pooling)；Prop.(complements)；Prop.(subst)；Prop.(info rent collateralized)；Corollary（transfer split 仍中性）。"导师笔记"指 `lit/lit-search/lit-search-categorized.md`。

---

## Adams, Boutilier, Deo & Mintz (2026) — Planning a Community Approach to Diabetes Care in LMICs Using Optimization

**1. 引用（以 PDF 为准）**
Adams KB, Boutilier JJ, Deo S, Mintz Y (2026). Planning a Community Approach to Diabetes Care in Low- and Middle-Income Countries Using Optimization. *Operations Research*, Articles in Advance, pp. 1–29 (published online May 8, 2026). Area of Review: Societal Impact（PDF 首页栏目名为 "Contextual Areas"）. doi:10.1287/opre.2023.0248。

**2. 研究问题**
社区卫生工作者（CHW）容量有限时，如何在"筛查新患者"与"对已入组患者做管理访视"之间分配访视，以最大化社区层面的血糖控制；同时考虑患者基于动机状态（stigma、认知负担）自主决定入组/退出。

**3. 模型**
- 参与者：provider（leader，决定访视 $y_{i,t}\in\{0,1\}$）；患者 $i$（follower，决定入组 $z_{i,t}$），myopic utility maximizer。
- 状态动态：log FBG $b_{i,t+1}=b_{i,t}+p_i-\mu_i z_{i,t}-\alpha_i y_{i,t}z_{i,t}+\xi_{i,t}$；adverse factors $s_{i,t+1}=z_{i,t}(\gamma(s_{i,t}-s_{i,0})+s_{i,0})+\beta_i y_{i,t}z_{i,t}$；perceived importance $\theta_{i,t+1}=\rho(\theta_{i,t}-\theta_{i,0})+\theta_{i,0}-\lambda_i y_{i,t}z_{i,t}$。假设 $p_i<\mu_i+\alpha_i$。
- 患者效用 $U_i=U_{i,b}+U_{i,s}$，仅看下一期（myopic）；入组 $z_{i,t}=(z_{i,t-1}+y_{i,t}-z_{i,t-1}y_{i,t})\cdot\mathbb 1[B_{i,t}\ge 0]$（只有已入组或本期被筛查才可入组）。
- 信息：基线假设患者知道自身 $b,s,\theta$；provider 通过 MLE 估计参数；§6.6 做不完全信息实验。
- Provider 目标：$\max \sum_t P_\xi(b_t\le\delta)$（期望在控期数）；多患者时容量约束 $y_t^\top \mathbf 1\le C$，DP 方程 (14)，horizon $N=60$ 月。

**4. 主要结果（原文编号）**
- Prop. 1：入组决策为阈值形式，净收益闭式 $B_{i,t}=\mu_i-\theta_{i,t}(\gamma(s_{i,t}-s_{i,0})+s_{i,0})+(\alpha_i-\theta_{i,t}\beta_i)y_{i,t}$，且为确定量。直觉：入组的"固定效应"与"访视效应"可分，访视可能因增加 stigma 反而降低净收益。
- Prop. 2：MLE 参数估计问题可写为约束优化（原文写为 mixed integer linear program）。Prop. 3：$|K|,|T|\to\infty$ 时估计量一致。直觉：用 CHW 常规数据即可识别不可观测的动机参数。
- Lemma 1/2：$z_t$ 与终值 $V_N$ 关于 $z_{t-1}$ 非减。
- Thm. 1：$V_t$ 关于 $z_{t-1}$ 非减（入组状态永远不吃亏）。直觉：应优先"留住"患者，即使这意味着少访视。
- Thm. 2：最优访视的充要条件（访视当且仅当它促成入组或防止退出；若访视导致退出则绝不访视；其余情形无差异）。Cor. 1：给出"最少访视"的最优策略（仅当必要或严格提高效用时访视）。
- Def. 1/2 + Lemma 3：定义 patients of interest $I_t$；值函数在 $t<N$ 一般不满足 additive decomposability；最优访视只在 $I_t$ 内选。
- Prop. 4：Lagrangian 松弛的 weak duality、可分解、对乘子凸。Prop. 5：dual policy 为阈值 $\mathbb 1(V^{\lambda,1}-V^{\lambda,0}-\lambda_t\ge0)$。Prop. 6：状态依赖乘子时松弛缺口 $\le 2(N-t)$，与患者数无关。Cor. 2：$|P|\to\infty$ 时人均缺口 $\to0$（渐近最优）。
- Prop. 7：Whittle 型松弛 weak duality、可分解、indexability → 可按 index 排序；作者明确说 index 策略本身的渐近最优性无法直接得到。

**5. 方法**：有限期 DP + 单体结构性质（归纳法）+ weakly coupled MDP 的 Lagrangian / Whittle 松弛 + MLE（MILP）+ 近似 DP 启发式（"enrollment algorithm" EA，先过滤 $I_t$，再用六种 tie-break：asc/desc FBG、value-to-go、value-to-go/visits、Lagrangian rollout、Whittle）。

**6. 结构与验证**：Intro → Literature → Study context → Patient model（含估计）→ Provider problem（single / multi）→ Numerical experiments → Conclusion。数据：NanoHealth（Hyderabad）378 名患者纵向 FBG；另生成 3 个合成场景（expanded scenarios）；不完全信息实验（10/25/50 人）。结果：40% 容量时 EA descending FBG 比最佳 baseline（ascending FBG）PPC 高 9.4%；达到 45% PPC 需约 40% vs 60% 容量；摘要称 FBG 最多降 25%。§6.5 讨论：EA Lagrangian / ascending FBG 集中资源于边际收益最大者（效率），EA descending FBG 分布更均匀（"更 egalitarian"），是 fairness vs optimization 的权衡；§6.7 管理启示 1 明说 "competing objectives of equity and efficiency"。

**7. 与 CBA v2 的对应**
- 变量映射：provider ↔ city；患者的 participation 阈值 $B_{i,t}\ge0$ ↔ developer 的 IR/IC（v2 的 $e_iq_i(T)\ge\Delta_i$ 也是"阈值型 follower 反应"）；容量 $C$ ↔ 预算 $K$ 或流动性上限 $\bar e$；患者异质性 ↔ 居民距离组 $g$。
- 可借用：(a) "follower 用阈值规则响应 → leader 只在'能改变 follower 决策'的地方投入" 这一 Thm. 2 结构，与 v2 "deposit 恰好使 IC 绑定" 一致，可写成 v2 多期版本（无 A7′ 时的逐期合规）的结构定理；(b) Lagrangian 松弛把容量耦合的多体问题拆成单体问题 + 规模无关缺口界（Prop. 6/Cor. 2）——若 CBA 扩展到多个 standards/多个项目共享 $\bar e$，v2 Prop.(holding period) 中的乘子 $\mu$ 正是这个角色，可用同样的"可分解 + 对偶"表述；(c) 用 tie-break 规则展示效率–公平权衡的实验设计。
- 空白：该文的公平只是 ex post 观察，没有组间权重或公平约束；v2 的组 $g$ 同样不起作用。我们可以在城市目标中加入组权重 $\omega_g$ 或对 $a_{gi}$ 随距离变化的组做 max-min，使 Corollary（transfer neutrality）失效——这是该文没有的形式化公平结果。

**8. 与导师笔记不一致之处**
- 导师写"Equity: not modeled; appears only as an ex-post remark"——大体正确，但论文在 Intro 贡献 2 中声称其启发式"provide a trade-off between equity and efficiency"，§6.7 管理启示 1 也以 equity–efficiency 为首条；仍未形式化建模，建议在笔记中注明作者自称有该权衡。
- 导师写"gap bound independent of population size (asymptotically optimal)"：原文 Prop. 6 的 $2(N-t)$ 界针对的是**状态依赖乘子**的松弛；Whittle index 策略作者明说没有渐近最优保证。导师笔记未区分。
- 导师写"Hyderabad... 9.4% improvement over best baseline at 40% capacity"：正确（指 PPC，EA descending FBG vs ascending FBG）。
- 作者姓为 Adams（文件名作 Adam），无实质影响。

---

## Guajardo, Rashidinejad, Romero & Zaman (2026) — Managing Payment Flexibility in Rent-to-Own Contracts for Off-Grid Energy Products

**1. 引用**
Guajardo JA, Rashidinejad E, Romero G, Zaman H (2026). Managing Payment Flexibility in Rent-to-Own Contracts for Off-Grid Energy Products. *Manufacturing & Service Operations Management*, Articles in Advance, pp. 1–20 (published online June 16, 2026). doi:10.1287/msom.2024.0989。（PDF 中未见 "Operational innovation area" 字样；可能来自其他来源，未能核实。）

**2. 研究问题**
LMIC 中 RTO（rent-to-own）合同给予消费者支付灵活性；消费者为何"bundle"多期付款？还款频率和宽限期（grace period）这两个合同杠杆应如何设定以兼顾企业利润与消费者获得所有权（access）？

**3. 模型**
- 参与者：企业（合同设计者，给定消费者类型）；消费者（动态优化者，非策略性代理人）。
- 合同参数：每期分期额 $c$（标准化为 1）、所需期数 $I$、每期使用价值 $v>c$，无利息；lockout 技术作为执行机制（未付款即锁机）。
- 状态 $(a_t,o_t)$：预付期数、未付期数；有效预算 $B_t$ i.i.d. 几何分布 $P(B_t=i)=q(1-q)^i$，$q$ 称为 income uncertainty；不可储蓄（剩余预算当期消费）。
- 时序：预算实现 → 选择付款 $x_t\in\{0,\dots,\min(b_t,o_t)\}$ → 更新 $o_{t+1}=o_t-x_t$，$a_{t+1}=(a_t+x_t-1)^+$ → $o=0$ 即获得所有权（吸收态）。
- Bellman：$V(a,o,b)=\max_x\{v\mathbb 1\{a+x\ge1\}-x+\beta E_B V((a+x-1)^+,o-x,B)\}$，终值 $v/(1-\beta)$。
- 企业：利润 $E\sum_t\alpha^tX_t^*$，$\alpha\in[\beta,1]$；或最小化期望所有权时间 $E[\tau]$。§4.2 中企业选择回收期 $R\ge I$，目标 (12) 含回收价值 $\delta\in[0.3,0.7]$。

**4. 主要结果**
- Lemma 1：若 $\beta\le 1/(1+q)$，值函数关于库存位置 $y=a+x$ 单峰（否则可能双峰，所有权处有局部极大）。
- Thm. 1：order-up-to 策略 $x^*=\min(\bar a(a+o)-a,b)$，目标水平只依赖 $a+o$。直觉：预付相当于"可用性库存"；即使无交易成本，预算不确定也会导致 bundling。
- Thm. 2：完整刻画三种情形（order-up-to one / 中间水平 $k$ 与阈值 $i$ / order-up-to ownership）的充要条件；Property 1（noncrossing）、Property 2（越接近所有权越 bundle）。直觉：临近所有权时 bundle 可保证连续使用与所有权。
- Thm. 3（profit aligned with time to ownership）：在 Property 1、2 下，对任意两组 $(q,\beta,v)$，$E\Pi_1\ge E\Pi_2 \iff E\tau_1\le E\tau_2$。直觉：企业利润与社会使命（尽快拥有）无冲突。注意比较的是参数组合（市场条件/产品特征）。
- Prop. 1：$E[\tau^*]$ 的闭式（如 order-up-to one 时 $I/(1-q)$）；由此 $E\tau^*$ 在 $q$ 上整体递增但在 bundling 切换点有下降（非单调）。Lemma 2：$P(X_t^*=0)=q$，用 Guajardo (2019) 的漏付率 21%–48% 校准 $q$。
- Prop. 2：$q\to0$ 时 $E\tau_4<E\tau_2<E\tau_1$（月付最好）；$q\to1$ 时相反（周付最好）。
- Prop. 3：给出充分条件，使中等 $q$ 区间内 biweekly 优于 weekly 与 monthly（"installment effect" vs "uncertainty effect"）。
- §4.2（数值，非定理）：最优宽限期随 $q$ 增；统一宽限期 $\bar G$ 相对于按类型定制的 $G^*$ 平均利润损失至多 5%；$\bar G=I$ 或 $2I$ 显著提高所有权概率（如 $q=0.3$ 时 $\bar G=0$：40%，$0.5I$：90%，$I$：99%），平均利润缺口约 2%。

**5. 方法**：随机 DP + 库存理论（order-up-to、单峰性）+ 闭式期望首达时间；宽限期部分为大规模数值（每个 $q$ 1,575 个实例）。

**6. 结构与验证**：Intro → Literature → Model（setup、consumer problem、policy structure、full characterization、alignment）→ Managing flexibility（frequency、grace period）→ Extensions & robustness（5.1 储蓄、5.2 有限寿命、5.3 部分付款、5.4 内生还款期（附录中有解析充分条件）、5.5 随机使用价值）→ Conclusion。参数部分用 Guajardo (2019) 实证统计校准；无真实数据案例。

**7. 与 CBA v2 的对应**
- 变量映射：lockout ↔ v2 的 deposit forfeiture（都是让违约方当期/未来失去价值的执行手段）；还款频率 $F$ 与宽限期 $R-I$ ↔ v2 的持有期 $T$ 与 Section 6 的分阶段释放（DV16 payment trigger by phase、Lancaster 按楼栋 step-down）；收入不确定 $q$ ↔ developer 流动性 $\bar e$ 或检测概率 $p_i$。
- 可借用结果类型：(a) **alignment 定理**（Thm. 3）：可尝试证明城市福利目标与某个可观测指标（如合规概率、按期释放的保证金额）在 v2 参数变化下同向；(b) **"中等程度最优"** 型结论（Prop. 2–3）：v2 Prop.(holding period) 已显示 $T$ 的权衡，可类似给出 "中等 $T$ 或中等分段数" 优于两端的条件；(c) **统一条款损失小**（统一 $\bar G$ ≤5%）：对应 CBA 一份条款要服务多个居民组或多类 developer 的情形，可做 "统一 transfer 规则 vs 按组定制" 的数值比较。
- 空白：该文无信息不对称、无多群体公平；v2 的 Prop.(info rent collateralized) 与计划中的距离组公平都是该文没有的。

**8. 与导师笔记不一致之处**
- 导师写 "firm profit and consumer time-to-ownership are perfectly aligned"：原文成立条件为 Property 1、2 成立（且需 $\beta\le1/(1+q)$），且比较的是参数组合 $(q,\beta,v)$，不是企业的合同变量本身。建议补注。
- 导师写 "grace-period analysis numerical"：正确；但 §5.4 内生还款期在附录中有解析充分条件，导师未提。
- 导师写 "Published in M&SOM, Operational innovation area"：PDF 未显示该栏目名，未能核实。
- 其余（order-up-to、bundling、非单调、monthly/weekly/biweekly、统一宽限期）与原文一致。

---

## Wang, Fan, Liang, De Vries & Van Wassenhove (2019) — Augmenting Fixed Framework Agreements in Humanitarian Logistics with a Bonus Contract

**1. 引用**
Wang X, Fan Y, Liang L, De Vries H, Van Wassenhove LN (2019). Augmenting Fixed Framework Agreements in Humanitarian Logistics with a Bonus Contract. *Production and Operations Management* 28(8): 1921–1938. doi:10.1111/poms.13024。

**2. 研究问题**
中国地方政府与本地供应商签订的固定框架协议（FFA：质量、数量、价格、交付期均固定）不激励供应商更快交付。能否在不改动 FFA 的前提下，灾后追加一个按件 bonus，诱导供应商快速交付，并在"减少苦难"意义上 cost-effective？

**3. 模型**
- 参与者：地方政府（he，目标为减少苦难/效率）；一个供应商（she，利润最大化）。单期、一种物资、一个目的地、两种交付期（标准 $t$、快速 $t'<t$）。
- 绩效度量：deprivation level function $l(r,t)$（0–10 分）；effectiveness $K=l(\infty)x-\Gamma(Z,T)$；efficiency $E=K/\Omega$；增量成本效果比 $CE=(K_1-K_2)/(\Omega_1-\Omega_2)$。
- FFA：数量 $q$，单价 $w$，残值 $s$；需求 $x\sim F$。$K=(l(\infty)-l(t))(q-\int_0^qF)$，$\Omega=wq-s\int_0^qF$，供应商利润 $\Pi=(w-v-o)q$。
- Bonus：灾后政府对"快速交付且被消费"的每件付 $B$；供应商选快速交付比例 $h$，快速单位运输成本 $o'>o$。$\Pi'=(w-v-o'h-o(1-h))q+B(hq-\int_0^{hq}F)$；$CE'=(l(t)-l(t'))/B$。
- 时序：灾前 FFA → 灾害发生、政府形成需求信念 $F$ → 政府提出 $B$ → 供应商选 $h$ → 交付。信息：假设供应商与政府需求信念相同；作者承认 $o,o'$ 为供应商私有信息，但模型中视为已知（讨论中提到信息共享）。

**4. 主要结果**
- 供应商反应 (17)：$B<o'-o$ 时 $h^*q=0$；$o'-o\le B\le \hat B=(o'-o)/(1-F(q))$ 时 $h^*q=F^{-1}(1-(o'-o)/B)$（newsvendor 形式，随 $B$ 增）；$B>\hat B$ 时全部快速交付。
- 成本效果上界 (18) $B\le (l(t)-l(t'))/\tau$（$\tau$ 为支付意愿阈值）或 (19)（要求 $CE'\ge E$）；两者都**与 $h$ 无关**，因为成本增量与效果增量都对快速交付量线性。
- **Proposition 1**（cost-effectiveness 充分条件）：若 $B>o'-o$，则任何 $B\in[o'-o,\bar B]$ 相对无 bonus 的 FFA 都 cost-effective（$F$ 严格增时严格）。直觉：线性使"是否值得"与供应商反应量脱钩，政府无需精确预测 $h$。
- 最优 bonus：约束下最大化 effectiveness 时 $B^{opt}=\min\{\bar B,\hat B\}$ (20)；最大化 efficiency 时无闭式 (21)，附录 B 给条件，用 grid search。
- §4.7 公平：仅定性（parity / proportionality / priority）；提出可将 bonus 设为使"足以公平分配的数量"被快速交付（由 (17) 反算）。
- 这是全文唯一编号的命题。

**5. 方法**：闭式代数 + 一阶条件 + 一维 grid search；DLF 用问卷（NRS）+ OLS 曲线拟合估计。

**6. 结构与验证**：Intro → Literature → Performance measurement model（DLF）→ FFA and bonus contract（背景、FFA、bonus、是否增效、是否成本有效、最优 bonus、公平、讨论）→ Case study（Ya'an）→ Conclusions；附录 A（$h^*$）、B（最优 $B$）。案例：Ya'an 2013 地震后的真实 FFA（$q=8000$ 袋米，$w=25$，$t=3$ 天，$s=15$，$v=15$，$o=5$，$t'=1$，$o'=12$），97 份有效问卷估计 DLF $l(t)=e^{2.3039-2.2547/t}$；需求 $N(8000,500)$。结果：可行区间 $[7.00,17.57]$，$\hat B=14.00$，效率最优 $B=7.19$；从 7.00 到 7.19 即获得 90% 的潜在 effectiveness 增量；供应商利润也增加；五种需求分布下效率最优 bonus 均可行，需求预测越准，最优 bonus 与供应商利润越低。

**7. 与 CBA v2 的对应**
- 变量映射：地方政府 ↔ city；供应商 ↔ developer；FFA 固定条款 ↔ v2 的基准 $m_i$ 与 cash $t_g$；bonus $B$ ↔ 对超额减排或超标准 mitigation 的或有支付（v2 尚无"奖励"工具，只有 deposit 罚没）；$o'-o$ ↔ $\Delta_i$ 的边际；"mechanism to check delivery lead times and quantities" ↔ v2 的 $p_i$、verification $v_i$。
- 可借用：(a) "**cost-effectiveness 条件与 agent 响应无关**"这一结果类型——v2 中若 mitigation 成本与居民收益在某变量上都线性，可得到类似"任何 $m_i$ 在某区间内都优于纯现金"的稳健结论，补充 v2 Corollary（城市向现金倾斜）；(b) 把非货币福利（DLF）通过阈值 $\tau$ 换成货币上限——对应 CBA 中噪声/水的居民边际收益 $a_{gi}$ 可由调查估计；(c) bonus 是 deposit 的"胡萝卜"对偶：v2 的 deposit 有持有成本 $r$，而 bonus 在交付后支付、无持有成本但需城市出资，可在 v2 中比较 stick vs carrot。
- 空白：公平只定性；无私人信息模型；单一目的地（无空间组）。v2 加入距离组 $g$ 后，"谁先受益/谁受益多"可以形式化——正是该文 §4.7 和 §4.8 自认的未来方向（多目的地、非同质）。

**8. 与导师笔记不一致之处**
- 导师写 "the efficiency-maximizing bonus captures ~90% of the effectiveness gain"：原文准确说法为"从 7.00 提到 7.19（效率最优 bonus）即获得 90% 的潜在 effectiveness 增量"，与导师一致。
- 导师写 "bonus should be set post-disaster"：原文是**设计**为灾后提出（理由：灾害特征影响最优 bonus），不是证明出的结论；建议措辞改为"by design"。
- 导师未注明全文只有一个编号命题（Prop. 1），其余为推导式与数值；对"结构参考"判断有影响。
- 附录 A 原文把 $\Pi'$ 称为 "convex"，但给出的二阶导 $-q^2Bf(hq)<0$ 说明是 concave（原文笔误）。导师笔记未涉及，无冲突。

---

## He, Ke, Mao, Qi & Zhang — From Curtailed Renewable Energy to Green Hydrogen: Infrastructure Planning for Hydrogen Fuel-Cell Vehicles（简要）

**1. 引用**：He L, Ke N, Mao R, Qi W, Zhang H. From Curtailed Renewable Energy to Green Hydrogen: Infrastructure Planning for Hydrogen Fuel-Cell Vehicles. SSRN working paper, abstract 4733511（PDF 页眉为 "xxx"，无期刊、年份信息）。

**2. 研究问题**：社会规划者如何联合决定加氢站（HRS）选址与容量、氢厂、输电与电网升级，以最低成本达到 HFV 的 VMT 目标，并利用弃水电（四川）。

**3. 模型**：规划者决策 $x_i$（是否在区域 $i$ 建站）、$y_i$ 容量、氢厂 $z_m$、线路升级 $u_{mn}$、电力与氢气流；目标 (21)/(26) 为年化投资 + 运营成本最小。司机：route/mode choice 为下层 IP (RC-IP)；采纳为 satisficing（效用 $\sum_j a_{ij}\phi_{ij}\ge b_i$），在已知均值/协方差的 ambiguity set 下取**最坏情形采纳率**并以**等式**约束 (4)。VMT 目标约束 (13) 以 $\Gamma$ 表示。电网用 DC power flow。阐述为单期，案例用 4 季节多期版本（附录 B.2.2）。

**4. 主要结果**
- Lemma 1：最坏采纳率闭式 $q_i=\frac{(\mu_i^\top\phi_i-b_i)^2}{\phi_i^\top\Sigma_i\phi_i+(\mu_i^\top\phi_i-b_i)^2}$（若 $\mu_i^\top\phi_i\ge b_i$ 且 $x_i=1$，否则 0）。直觉：只有建站且平均效用超过 aspiration 才有采纳。
- Prop. 1：该等式约束可精确改写为两组 SOC 约束 + 线性化（区别于 He et al. 2017 只处理不等式松弛）。
- Lemma 2：路径长度互异时 RC-IP 的 LP 松弛紧（最小费用流），可用对偶最优条件 (24) 表征下层最优，再以 big-M 线性化 (25) → 整体为 MISOCP。
- 案例发现：低 VMT 目标时站点靠近弃水源、成都被排除；高目标时成都成为中心；推广 HFV 能降低弃水，但效果取决于目标与电网升级成本、购电价；氢可运输使 HRS 与氢厂分离，相对 EV 有成本/弃电优势（EV 在高运输成本或高 HRS 成本、高目标时占优）；无电网升级/进口时 HFV 可达 16% VMT，EV 仅 6%。

**5. 方法**：bilevel → 单层 MISOCP（DRO 矩信息 + LP 对偶 + big-M），Gurobi 求解。

**6. 结构与验证**：Intro → Literature → Network design model（adoption & demand、production/transport & grid、integrated model）→ Case study（四川 21 市、500 kV 网 54 节点 67 线；$\Gamma$ 10%–90%，每例 49–258 秒）→ Conclusion；附录。

**7. 与 CBA v2 的对应**：弱。可借用的仅是把私人方的参与决策写为 "satisficing + 矩模糊集下的最坏情形概率"，并精确转成 SOC——可用于 v2 中 developer 是否接受 CBA（目前以预算 $K$ 概括 IR）的鲁棒版本，或居民组接受度的最坏情形。无结构性定理，不是论文结构模板。公平未建模。

**8. 与导师笔记不一致之处**：基本一致。小处：(i) 规划目标是 **VMT 目标**（HFV 行驶里程占比），导师写"target adoption level"，略不精确；(ii) 求解时间原文为 49–258 秒，导师"under five minutes"成立；(iii) 期刊信息 PDF 中缺失，导师已注明。

---

## Jenkins, Mahdavi Pajouh, Kirshen & Eftekhar (2024) — Which Is More Rewarding in Managing Sea-Level Rise and Hurricane Storm Surge Flooding: Mitigation or Response?（简要）

**1. 引用**：Jenkins DJ, Mahdavi Pajouh F, Kirshen PH, Eftekhar M (2024). Which Is More Rewarding in Managing Sea-Level Rise and Hurricane Storm Surge Flooding: Mitigation or Response? *Production and Operations Management* 33(1): 364–382. doi:10.1177/10591478231224945。

**2. 研究问题**：沿海城市在多期内如何通过抬高地块（堤坝）投资降低 SLR 与风暴潮洪水的期望总成本，相对"do nothing"能节省多少。

**3. 模型**：flood risk mitigation (FRM) 问题，多阶段随机规划带 recourse；单一决策者（城市）；决策为每期每个网格高度 $x_{it}$，只依赖上一期海平面状态；海平面状态 $(s,\hat s)$（气候 + 风暴潮）按已知转移概率演化；洪水沿网格网络的水力路径传播（二元变量 $y,\hat y$）；每期预算 $b_t$ 不可结转；折现率 $\lambda$；目标为投资 + 期望淹没/洪损成本最小（完整模型在电子附录 EC.1–EC.23）。

**4. 主要结果**
- Thm. 1：FRM 决策版本 NP-complete（由 Knapsack 归约）。
- 案例（非定理）：相对 DNS 成本最多降 92.2%、平均 63.2%（模拟法）；高 SLR 情景下平均节省可再高约 15%；部分网格无论预算多少都不值得保护（建议 retreat、修改建筑规范）；关键敏感参数为堤坝建造成本、最低建造高度、折现率；较低折现率使投资提前；第一期较多投入可降低后续资金需求与总成本。

**5. 方法**：MIP（Gurobi 9.5.2），两种可行求解：按单条模拟路径求解后按概率加权（simulation-based，超过 10 万次求解，1% gap 或 1 小时）与四个代表情景（scenario-based，5 期 = 50 年）。

**6. 结构与验证**：Intro → Literature → Model, complexity, solution → Case study（Boston 公开数据；模拟法；情景法；50 个随机网络）→ Discussion and Conclusion。

**7. 与 CBA v2 的对应**：弱。单一公共决策者、无对手方、无合同。可能借用：网格级损失与"不值得保护"的结论类型 ↔ CBA 中某些距离组的 mitigation 收益 $a_{gi}$ 太低时应以现金 $t_g$ 补偿而非 mitigation（与 v2 Corollary 的现金倾斜呼应）；多期预算不可结转 ↔ v2 若引入分期支付。作者在结论中把边缘化社区的非货币影响列为未来方向，公平未建模。

**8. 与导师笔记不一致之处**
- 导师写 "discount rate is the most sensitive parameter"：原文列出三个关键参数（建造成本、最低建造高度、折现率），未说折现率"最"敏感。
- 导师写 "optimal mitigation cuts total cost up to 92%"：原文为 92.2%，平均 63.2%，一致。
- 导师写 "solved per sample path and per scenario"：一致；补充每次求解以 1% gap 或 1 小时终止，原文称所得为"optimal"实为近似最优。
- 其余一致。

# 第三部分：行为实验与综述
# Batch 3 文献笔记（Kagan; Zhang; Ferris–Philpott; Parker–Tan–Kazan）

说明：文本用 pymupdf `get_text("blocks")` 抽取。页码：Kagan、Zhang 为 JSTOR 版（PDF 第 1 页是 JSTOR 封面），同时给期刊页码；Ferris PDF 页 + 213 = 期刊页；Parker PDF 页 + 2737 = 期刊页。只记录 PDF 中实际出现的内容。

---

## Kagan, Leider & Lovejoy (2020) — Equity Contracts and Incentive Design in Start-Up Teams

### 引用（以 PDF 为准）
Kagan, E., S. Leider, W. S. Lovejoy. 2020. Equity Contracts and Incentive Design in Start-Up Teams. *Management Science* 66(10): 4879–4898. https://doi.org/10.1287/mnsc.2019.3439. （Articles in Advance 2019-11-27；版权行写 © 2019 INFORMS；Accepted by Serguei Netessine.）
注：PDF 页眉作者顺序为 "Kagan, Lovejoy, and Leider"，但题名页作者顺序是 Kagan, Leider, Lovejoy，引用以题名页为准。

### 研究问题
股权分配合同的形式（equal vs. contribution-contingent）与签约时点（up-front vs. delayed）如何影响创始人努力和企业价值？观察到的合同绩效差异是激励强度（incentive）造成的，还是类型自选择（selection/sorting）造成的？

### 理论模型（§3）
- 参与者：两名对称合伙人 i∈{1,2}；无委托人，团队内部谈判合同。
- 两阶段 s∈{1,2}：每阶段有努力禀赋 E，分配 e_is∈[0,E] 给企业，其余给确定回报的 outside option（私人收益 (E−e_is)·K）。
- 贡献 c_is = m_is·e_is，m_is 为 i.i.d. 三点随机变量（0.5/1/2，概率 .25/.5/.25）。努力私有，贡献公开（对伙伴努力的 noisy signal）。
- 价值：V1 = c_i1 + c_j1，V2 = c_i2 + c_j2，最终 V = V1×V2（乘法：前期质量放大后期回报）。
- 收益：π_i = σ_i^X·V + K(2E − e_i1 − e_i2)。
- 四种合同（由自由形式 pilot 自下而上得到再固化为菜单，§3.2）：EQUAL（σ=0.5）；THRESH VESTING（某阶段 c_is < c_THRESH 且伙伴 ≥ 阈值则罚 p，两阶段则 2p，份额转给伙伴）；DIFF VESTING（落后伙伴 ≥ c_DIFF 时罚 p）；PROPORTION（σ_i = (c_i1+c_i2)/(Σ 所有贡献)）。
- 参数（§3.3）：E=10，K=5，c_THRESH=c_DIFF=5，p=10 个百分点；参数经 50 人 pilot 校准。
- 均衡（§3.4）：在所选参数下，每种合同第 1 阶段唯一最优反应都是全力投入；均衡路径上两阶段都全力投入，合同间差异只出现在第 2 阶段的 off-equilibrium 路径上（细节在 online appendix）。

### 实验设计（§4.1, Table 1）
- 被试：354 名某中西部大型公立大学本科/研究生；共 36 场、2,462 个观测；z-Tree（pilot 用纸笔）。平均 50 分钟、$14（含 $5 出场费）。
- 每场 8 轮，随机重配对；谈判只能 propose/accept/reject 合同，不能聊天；前两轮 4 分钟、之后 2 分钟；达不成协议则禀赋全归私人账户。
- 处理组：PILOT（自由设计合同，50 人）；IMPOSED PROPORTION（24）；IMPOSED EQUAL（26）；UPFRONT（第1阶段前从四种中选，54）；OPTOUT（同 UPFRONT 但可在每轮开始退出，60；第1、3、4、7轮为 opt-out 轮，其余轮不兑现退出决定，被试事先不知道）；DELAYED（第1阶段后、第2阶段前谈判，56）；CLAIM（贡献不可观察，只见 V1，每阶段后再谈判"申报贡献"，88）。
- 测量：effort（占总禀赋 %）、合同提议/选择、价值；实验后测风险偏好（Holt–Laury 2002）、social value orientation（Murphy et al. 2011，dictator games）、betrayal aversion（Bohnet–Zeckhauser 2004，修改版 trust games）、创业经历、quiz 用时。类型通过层次聚类（Gower 距离，输入=合同偏好+各合同下平均努力）得到。

### 主要发现
1. UPFRONT 下 EQUAL 努力远低于所有 NONEQUAL；PROPORTION 比 EQUAL 第1（2）阶段高 28（37）个百分点（Table 2）；VESTING 比 PROPORTION 低至多 9.6 个百分点；两种 VESTING 无显著差异。
2. IMPOSED 下 PROPORTION–EQUAL 差距仅约 8（第1阶段，p=0.067）和 10（第2阶段，p=0.027）个百分点；Figure 2 描述的总差距从 43 降到 9 个百分点 → 超过 70% 的差距来自激励强度以外的因素（选择/分类）。
3. 第2阶段努力对伙伴第1阶段贡献敏感（每点 +0.64 pp），对自己随机乘数 m_i1 不敏感——与标准理论不符，体现互惠。
4. 三种行为类型（§5.1, Table 3）：low（最偏好 EQUAL，努力最低，betrayal aversion 最高，opt-out 35% 的轮次）；conditional（偏好 VESTING，努力随合同从 53%（EQUAL）到 82%（PROPORTION）变化，唯一会按合同和伙伴信号调整的类型）；high（强烈偏好 PROPORTION，几乎不选 EQUAL，近满努力）。风险偏好和 SVO 在类型间无差异；betrayal aversion 差异 p=0.053。
5. OPTOUT（§5，不是 §6）：合同效应几乎完全复现；opt-out 次数与 EQUAL 提议正相关（ρ=0.195），与努力负相关（ρ=−0.415）→ EQUAL 偏好是"自我保护"而非搭便车动机。
6. DELAYED（§6.1）：总体努力/价值与 UPFRONT 相近（67% vs 70%；278 vs 273 分），但 EQUAL–NONEQUAL 差距缩小约 60%（回归中 60%–70%），NONEQUAL 之间差距基本消失；第1阶段努力成为信号，提议 EQUAL 者第1阶段贡献越高越容易被接受（每点 odds +11%）。
7. CLAIM（§6.2）：EQUAL 努力比 UPFRONT 高 20 pp，NONEQUAL 下降 5–10 pp，合同间差距缩小约 70%，总体努力降 6 pp。
8. 结论（§7）：选 EQUAL 的团队只产生约一半价值；"personality type is the primitive, and contract form is the consequence"。

### 结构
1 Introduction；2 Literature（2.1 团队激励设计；2.2 分配偏好与规范；2.3 异质性与自选择）；3 Stylized Model（3.1 Setup；3.2 Contracts；3.3 Parameters；3.4 Equilibrium）；4 Contract Performance（4.1 Setup；4.2 UPFRONT/IMPOSED 结果；4.3 Discussion）；5 Individual Heterogeneity（5.1 类型；5.2 个人特征与偏好，含 OPTOUT；5.3 Discussion）；6 Alternative Contracting Regimes（6.1 DELAYED；6.2 CLAIM；6.3 Discussion）；7 Concluding Remarks。

### 对 CBA 的意义
- 实验设计可直接借用：(a) 先做自由形式 pilot 让被试（居民/官员）自己写 CBA 条款，再提炼成 3–4 个条款原型菜单（如：一次性现金 t_g、按绩效/核查的履约保证金、分期返还、混合）；(b) "endogenous choice vs. imposed" 配对处理组，把条款选择的 selection 效应和激励效应分开——对应我们模型中"同一预算下 mitigation 与 cash 的选择"；(c) OPTOUT 设计可映射为"居民拒绝/反对项目"的外部选项；(d) DELAYED 对应"建成后再谈判/分阶段签约"；CLAIM 对应 verification 缺失（违约难以观测），与模型 v2 中 detection probability p_i、verification v_i 自然对应。
- 测量：betrayal aversion 是条款偏好的关键解释变量——对开发商不履约的担忧可能驱动居民偏好签约即付的现金（v2 中现金"需不需要执行"的不对称正好是这一点）。建议同时测 Holt–Laury 风险、SVO、betrayal aversion。
- 注意：Kagan 是对称同伴团队、无委托人；我们的 city–developer 是委托–代理结构，只借实验范式，不借模型。

### 与导师笔记不一致之处
- 导师写结构为 "intro, literature, stylized model, contract performance, behavioral types, alternative regimes, conclusion"——基本正确，但 OPTOUT 处理组在 §5（行为类型/偏好）中报告，不属于 §6 alternative regimes（§6 只有 DELAYED 与 CLAIM）。
- 导师写 "delayed contracting cuts the gap by ~60%"：正文给 "approximately 60%"（图）和 "about 60%–70%"（回归），一致。"non-contractible contributions compress it by ~70% but lower pooled effort"：一致（pooled 降 6 pp）。
- 导师写 "low contributors ... show high betrayal aversion"：方向正确，但该差异显著性仅 p=0.053（论文明确注明），宜表述为边际显著。
- 导师写 "Equilibrium predicts full effort in stage 1 under every contract"：正确，且应补充均衡下两阶段都是全力投入，差异只在 off-equilibrium。
- 年份：PDF 为 2020 年 66(10)，与导师更正一致；版权行 © 2019 可能是之前写 2019 的来源。

---

## Zhang, Donohue & Cui (2016) — Contract Preferences and Performance for the Loss-Averse Supplier: Buyback vs. Revenue Sharing

### 引用（以 PDF 为准）
Zhang, Y., K. Donohue, T. H. Cui. 2016. Contract Preferences and Performance for the Loss-Averse Supplier: Buyback vs. Revenue Sharing. *Management Science* 62(6): 1734–1754. http://dx.doi.org/10.1287/mnsc.2015.2182.

### 研究问题
在理论上等价（channel-coordinating，利润分配相同）的 buyback（BB）与 revenue-sharing（RS）之间，人类供应商是否无差异？若存在偏好，是否由 loss aversion 驱动并依赖于环境参数（newsvendor critical ratio Cr）？当供应商自己设参数时，两种合同的实际期望利润是否不同？

### 理论模型（§3, §4.1, §5.1）
- 参与者：供应商（设计合同，研究对象）；零售商为自动化的期望利润最大化者，保留利润 M>0；单期、需求 D 随机（IGFR 分布）。
- 决策：BB 下选 (w_b, b)；RS 下选 (w_r, r)；零售商选订货量 q。
- 关键式：Problem (BB) max (w_b−c)q − b(q−S(q)) s.t. 零售商 IR π_R ≥ M 与 IC（一阶条件）；(RS) 类似。Prop. 1：w_b = c+λ(p−c), b=λp；w_r=(1−λ)c, r=λp，λ = 1−M/π_c，两者等价。
- 框架差异：BB = 先确定收益、后不确定损失；RS = 先确定损失（w_r<c）、后不确定收益。
- Loss aversion：损失系数 γ>1（相对现有财富的减少即为损失）。U_BB = (w_b−c)q − γ b(q−S(q))（式 3）；ΔU_s = −λp(γ−1)[F⁻¹(Cr)Cr − S(F⁻¹(Cr))]（式 5）。
- Prop. 2：存在阈值 Cr⁰（只依赖需求分布，不依赖 γ），Cr<Cr⁰ 偏好 BB，Cr>Cr⁰ 偏好 RS。U[0,9] 时 Cr⁰=0.65。
- Prop. 3：BB 下 w_b*、b* 关于 γ 非增；γ≥2 时 b*=0（退化为批发价合同）。Prop. 4：RS 下 w_r* 关于 γ 非减（上界 c），r* 非增；γ≥γ0 时 w_r=c。Lemma 1：γ0<2。Prop. 5：γ>max(γ0,γ1) 时 RS 利润高于 BB（实验参数下阈值区间 1.29–1.92）。

### 实验设计
- Study 1（§4.2，偏好）：明尼苏达大学 Carlson 被试池共 193 人（正文只报告 1a 的 89 人，1b 在附录 C）；2（呈现顺序）×4（Cr=0.15/0.35/0.75/0.95）被试间设计；"芝士蛋糕供应商"情境，先体验 option 1 五期再体验 option 2 五期（同一组需求流），然后选择偏好合同并按所选合同再付一期报酬。任务二：13 道自适应问题测 loss aversion（简化自 Abdellaoui et al. 2008），按中位数 1.64 分高/低组。
- 稳健性（§4.4）：独立的 166 名本科生 vignette 问卷，只给合同描述，不体验现金流。
- Study 2（§5.2，设参数）：96 人，实验 2a（只选 w，系统给最优 b 或 r）与 2b（两个参数都选）；每个实验 2（Cr=0.35/0.75）×2（BB/RS）被试间；20 轮（前 5 轮热身），D~U[0,100]，p=$20；屏幕决策支持工具显示零售商订货量。
- 测量：偏好比例 P_BB；合同参数；loss aversion γ_i；期望利润（随机效应 / FGLS 回归，Wald 检验）。

### 主要发现
1. Study 1 汇总：高 Cr（0.95/0.75）下偏好 BB 的比例显著低于 50%（支持 H1A）；低 Cr 下不显著高于 50%（**H1B 不被支持**）。高 loss-aversion 组偏好清晰且随 Cr 变化（Cr=0.15 时显著偏好 BB），低组近似随机。
2. Vignette：方向相同但显著性较弱。
3. Study 2：人类供应商在 BB 下设定更低的 w 和 b，在 RS 下设定更高的 w 与更低的 r（完全支持 H2）；w_b 随 γ 下降、w_r 随 γ 上升（H3a、H4a）；2b 中 b 和 r 都随 γ 下降（H3b、H4b）；同时设两个参数时 loss aversion 对 w 的影响变小。
4. 利润：Cr=0.75 时 RS 优于 BB，且优势随 γ 增大；Cr=0.35 时无显著差异（2a 边际显著，2b 不显著）→ 对 H5 仅部分支持。结论：高 Cr 环境 RS 对供应商更有利，低 Cr 环境两者表现相当。
5. 作者明确：主要贡献不是识别 loss aversion，而是展示环境参数（Cr）如何在此心理因素下决定合同偏好与表现（§6）。

### 结构
1 Introduction；2 Literature Review；3 Model Setup and Preliminaries；4 Study 1（4.1 Theory；4.2 Design；4.3 Results；4.4 Robustness Test）；5 Study 2（5.1 Theory and Hypothesis；5.2 Design；5.3 Results）；6 Discussion and Conclusion；附录 A（证明）、B（loss aversion 测量）、C（实验 1b）。

### 对 CBA 的意义
- 核心可借用思想：期望值等价的合同，在损益的"顺序与确定性"上不同，对损失厌恶者不等价。CBA 中对应：(a) 开发商签约即付现金 + 事后可能没收保证金（"先确定收益/损失，后不确定"）vs. 按运营绩效分期支付的收益分享；(b) 对居民而言，"签约即得现金"是确定收益，"缓解措施 + 履约保证金"是不确定收益。v2 中保证金没收是开发商的不确定损失，正是 Zhang 的 BB 框架结构。
- 实验范式可借：先在参数上使两种 CBA 形式期望等价，再让被试（居民/官员）在两者间选择；用一个环境参数（类似 Cr，如检测概率 p_i 或违约成本 Δ_i）做被试间处理，预测偏好的转折点；同时单独测 loss aversion，按中位数分组；再加 vignette 问卷作稳健性检验。
- Study 2 的"给决策支持工具显示对方最优反应"的做法，可用于让官员被试设定保证金/核查水平，而开发商由程序按最优反应行动（与 v2 中开发商的 IC 约束对应）。

### 与导师笔记不一致之处
- 导师写 "loss aversion lowers both buyback parameters and raises the revenue-sharing wholesale price"：遗漏了 RS 的 revenue share r 也随 loss aversion **下降**（Prop. 4，H4b 得到支持）。
- 导师写 "for sufficiently loss-averse suppliers revenue sharing yields strictly higher expected profit"：这是理论结论（Prop. 5）；实验只给出**部分支持**（只在 Cr=0.75 显著；Cr=0.35 时无显著差异），导师笔记未区分理论与实证。
- 导师未提 Study 1 的 H1B（低 Cr 偏好 BB）在汇总样本中**未被支持**，仅在高 loss-aversion 子组、Cr=0.15 显著。
- 导师写 "n≈193 with replication"：正确（1a=89，1b 见附录）；但 vignette 有另外 166 人，导师未写数量。
- 导师对 CBA 映射评价"weak to moderate"——我同意，但认为 v2 引入保证金（不确定损失）后映射比导师所说更直接（见上）。

---

## Ferris & Philpott (2025) — Optimizing Green Energy Systems

### 引用
Ferris, M. C., A. B. Philpott. 2025. Optimizing Green Energy Systems. *INFORMS Journal on Optimization* 7(3): 214–239. https://doi.org/10.1287/ijoo.2024.0051（Articles in Advance 2025-04-17）。

### 覆盖范围与结构
一篇"目录式"综述：用优化与均衡模型帮助加速能源转型，按物理尺度（S/M/L）、时间尺度（小时→10–20 年）、偏好维度（social/political/behavioral）三维定位各模型（§1 Figure 1 与汇总表）。
- §1 Introduction；§2 Examples：2.1 Household Electricity Planning；2.2 Aggregators and Microgrids；2.3 Distribution Network Architecture；2.4 Load Forecasting；2.5 Electricity System Operations（经济调度模型）；2.6 Emissions Trading；2.7 Storage, Peaking, Load Shedding；2.8 Transmission；2.9 Energy/Resource Trade-Offs；2.10 Engineering and Operational Models；§3 Risk：3.1 Short-Term Risk Instruments（CFD、Arrow–Debreu）；3.2 Long-Term Risk（risked equilibrium）；3.3 Resilient System Design；3.4 Capacity Markets；§4 Conclusions；附录 A 优化模型、B 互补/双层/MPEC（含 principal–agent）、C 机器学习、D 预测。

### 与我们相关的段落
- **§1（p.216, PDF p.3）**：能源转型由"competing commercial agents, responding to incentives and regulations set by governments"驱动，"In its simplest form, this setup is known by economists as a principal-agent problem (Grossman and Hart 1983) in which a leader takes some action and a number of followers respond"。同页明确："Whereas we discuss models of behavior related to (mathematical) game theory, this paper does not address social/political factors or their evolution." 并承认这些互动 "can affect the efficiency of designed systems (Cramton 2017) and how local or national behavior influences outcomes"。
- **§2.2（p.218）**：aggregator 可处理 "construction delays (a solar farm takes anywhere from 6 to 12 months to build), local and municipal permitting and approval processes, and ongoing maintenance and operation concerns (Burger et al. 2017)"；prosumer–aggregator 屋顶租用是 two-part pricing 合同（固定月租或折扣电价），需规定长期需求增长如何处理（p.219）。
- **§2.6（p.222）**：排放交易中 "Lack of effective verification of permits can cause 'carbon leakage'"；以及世界其他地区补贴贫穷国家固定成本的例子；引用 Lindberg et al. (2021)（数据中心地理负载转移的论文）但只用于"如何衡量产品或服务中的碳强度"，正文未出现 "data center" 字样。
- **§2.8（p.224）**：输电设计"to achieve desirable social outcomes"，列举 Pozo et al. (2012) 与 Wogrin et al. (2021) 为 principal-agent 设定。
- **§2.9（p.224）**：土地有限，太阳能农场、水坝等与农业等用途竞争；建议用均衡/价格机制配置稀缺资源（与社区无关，纯资源配置）。
- **§2.10（p.225）**：EV 充电站选址/定容/定价的双层模型（Anjos et al. 2020, 2024），作者称可推广到其他转型基础设施。这是全文唯一的设施"选址"模型。
- **§3.4（pp.230–232）**：美国 "large interconnection queues (Rand 2024)"（Johnston et al. 2023；Anderson 2024 建模）；容量市场对承诺容量提前付费；**p.232（PDF p.19）**："Large-scale expensive new generation capacity expansion requires electricity demand to pay for it. One source of this is private, behind-the-meter, specialized applications such as data centers or large industrial concerns. One might expect to see generation capacity expansion occur behind the meter backed by such demand (Wierman et al. 2014)." —— 全文唯一一次在正文中出现 data centers。同节末："generational shifts in voter preferences might lead to more direct government intervention"。
- **附录 B（p.235, 式 B.4）**：principal–agent 作为双层规划："max V_P(w,a) s.t. V_A(w,a) ≥ v_0, a ∈ argmax V_A(w,z)"，明确称 V_A ≥ v_0 为 participation constraint，可在条件下转为 MPEC。这与 v2 中城市（principal）在开发商 IR/IC 下设计标准与保证金的结构直接对应，可作为方法论引用。

### 可用于引言"空白陈述"的句子或事实
- "this paper does not address social/political factors or their evolution"（§1, p.216）——一篇 2025 年 OR 综述明确把社会/政治因素排除在外。
- 数据中心只作为"behind-the-meter"的需求来源被一句话提及（§3.4, p.232），没有关于数据中心选址、对地方社区的影响或与地方政府签约的任何模型。
- 地方/市政许可只被当作 aggregator 可"处理"的事务（§2.2, p.218），未被建模。
- 唯一的 principal–agent 形式化是附录 B 的通用模板（p.235），在能源转型语境中用于输电（§2.8），未用于地方政府–开发商。
- 可写：近期综述（Ferris and Philpott 2025）将能源转型的激励问题视为 principal–agent / 双层问题，但明确不处理社会与政治因素，且仅将数据中心视为大型新增需求来源。

### 与导师笔记不一致之处
- 导师写数据中心出现在 "2.4, 3.4"：**§2.4（Load Forecasting）中没有数据中心**；正文唯一出现在 §3.4（p.232）。Lindberg et al. (2021) 这篇数据中心论文在 §2.6 被引用，但语境是碳强度测量。
- 导师写 "aggregators 'handle construction delays and local and municipal permitting' (2.2)"：正确。
- 导师写 "interconnection queues (3.4)"：正确，且是 "As an aside" 一句话。
- 导师写 "No formal model of a party reneging on a commitment; social/political factors explicitly out of scope; nothing on host communities or benefit-sharing"：与 PDF 一致（"community" 只出现在 community microgrid（§2.4 的 Wen et al. 2019）与"stochastic programming community"）。
- 导师写 "principal–agent models" 在 transmission (2.8)：正确；附录 B 的 participation constraint 也正确。导师引用年份 2025、刊名正确；卷期页（7(3):214–239）导师未写。

---

## Parker, Tan & Kazan (2019) — Electric Power Industry: Operational and Public Policy Challenges and Opportunities

### 引用
Parker, G. G., B. Tan, O. Kazan. 2019. Electric Power Industry: Operational and Public Policy Challenges and Opportunities. *Production and Operations Management* 28(11): 2738–2777.（Received Feb 2018; Accepted June 2019 by Nitin Joglekar；Wiley 开放获取版。）

### 覆盖范围与结构
- 方法（§2, p.2739–2740）：系统审阅 1998–2018 年 14 本 OR/MS 期刊（OR, MS, POM, M&SOM, JOM, EJOR, MOR, C&OR, Annals of OR, NRL, Decision Sciences, DSS, OR Letters, IEEE TEM），用关键词检索，并补充部分能源专刊的重要文献；结论称综述 "over 500 articles"，并提出 "more than fifty open questions"。
- §3.1 Definitions and Background；3.2 Electricity Markets（容量市场、missing money、需求响应、interruptible service contracts、电价设计、net metering）；3.3 Renewable Integration（间歇性、风/光电场选址、输电约束、支持政策）；3.4 Risk Management；3.5 Climate Policy；3.6 Electricity Storage；3.7 Hydropower Operations；3.8 Electrification of Transportation；3.9 Natural Gas（3.9.1 Distribution, 3.9.2 Storage）；§4 Conclusion。每节一张"研究主题 + 文献 + open questions"表（Table 2–10），Table 11 为总体 open questions（p.2763）。

### 与我们相关的段落
- **§3.2（p.2744）**：需求响应与 interruptible service contracts 的设计与估值（Baldick et al. 2006; Oren 2001 等）；脚注 4 定义 firm vs. interruptible service——可类比数据中心作为大负荷的可中断供电条款。
- **§3.3（p.2746–2748）**：风电场选址（Elberg and Hagspiel 2015 空间相关性；Cranmer et al. 2018 将环境目标纳入海上风电选址）；"Wind and solar farms are typically built in remote locations far away from population centers"，需新建输电；Hu et al. (2015)：全国统一补贴低效，应按地区差异化——对"地方差异化激励"有参考价值。
- **§3.6（p.2755）**：Kim and Powell (2011) "renewable energy commitments in forward markets that have associated penalties if the contracts are breached"，储能作为对提前承诺的保险——唯一与"违约罚金"相关的段落。
- **§3.7 / Table 8（约 p.2757）**：水电涉及多重功能与 "numerous stakeholders"；open question："Given the environmental consequences of building new dams, how should policy makers reconcile the needs of various stakeholders in designing hydropower incentives and regulations?" Table 11 复述为 "How should policy makers reconcile the needs of the diverse hydropower stakeholder body?"
- **§3.8（p.2758–2759）**：Cohen et al. (2015)：制造商定价与产能、政策制定者设定消费者补贴的 leader–follower 型模型，忽视需求不确定会显著偏离目标；开放问题："Should governments subsidize consumers ... or the private sector to encourage investment in recharging infrastructure?"
- **§3.9.1（约 p.2761）**：燃气发电商常签 interruptible 管道服务，firm 合同更贵且未被批发市场激励。
- **Table 11（p.2763）**：总体 open questions，含 "What are some key possible unintended consequences of policy changes?" 与 "What is the interplay between technology change and policy?"
- **§4（p.2763–2764）**：作者呼吁 OR/MS 学者 "bridging these focal areas"、识别 "mutually interacting and dual-causality dynamics between operations and public policy"。

### 明确陈述：数据中心 / 社区反对 / 利益协议是否出现
- **数据中心：未出现**（"data cent" 全文 0 次；"large load"/"large customer" 0 次；"industrial" 仅 1 次，指储能文献中"industrial complexes"直接面对需求的发电机）。
- **社区反对：未出现**（"opposition"、"NIMBY"、"social acceptance"、"public opposition" 均 0 次；"opposite" 1 次与此无关；"community" 只指 OR/MS 学术共同体或"isolated communities"的微电网设计）。
- **社区利益协议 / benefit sharing：未出现**（"benefit agreement"、"community benefit" 0 次）。"local government"、"municipal" 0 次。最接近的是水电 stakeholder 协调问题和参考文献中的 Fischlein et al. (2010) "Policy stakeholders and deployment of wind power in the sub-national context"（仅在参考文献/表中）。

### 可用于引言"空白陈述"的句子或事实
- 对 1998–2018 年 14 本 OR/MS 期刊 500+ 篇论文的系统综述中，没有一篇被归类为研究数据中心/大负荷接入或东道社区（host community）问题；该综述提出的 50 多个 open questions 中也没有（全文检索确认）。
- 唯一涉及多方利益协调的 open question 局限于水电（Table 8；Table 11, p.2763）。
- 唯一涉及违约罚金的模型是 Kim and Powell (2011) 中发电商对市场的远期承诺（§3.6, p.2755），而非对地方政府/社区的承诺。
- 作者自己呼吁研究"operations 与 public policy 的双向因果"（§4, p.2763–2764），可直接引用作为动机。
- 建议写法："A comprehensive review of more than 500 OR/MS papers on the electric power industry (Parker et al. 2019) identifies over fifty open questions, none of which concerns large-load customers such as data centers or the communities that host energy infrastructure."

### 与导师笔记不一致之处
- 导师写 "~500 OR/MS papers (1998–2018)"：PDF 为 "over 500 articles"，期刊 14 本（OR/MS 为主，也纳入部分能源专刊文献），一致。
- 导师写 "forward commitments with breach penalties (Kim and Powell 2011, in 3.6)"：正确（在 §3.3 也被引用，但"breach penalties"的表述在 §3.6）。
- 导师写 "policy-maker-as-leader subsidy models (Cohen et al. 2015, in 3.8)"：内容正确，但 PDF 未用 "leader" 或 "Stackelberg" 描述 Cohen et al.（只说制造商定价/产能、政策制定者设补贴）；"leader–follower" 是导师的概括。
- 导师写 "open question on reconciling stakeholders in hydropower incentives (3.7)"：正确，且同一问题也列入 Table 11（总体 open questions）。
- 导师写 "No mention of data centers, large-load customers, community opposition, or benefit agreements"：全文检索证实正确。
- 导师写 Use 中 "host-community siting conflict ... absent ... as of 2018"：与检索一致；但注意综述涵盖到 2018 年、2019 年发表，表述为 "1998–2018 literature" 更准确。
