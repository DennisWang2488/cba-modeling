# 阅读笔记：Chatelain & Van Vyve (2018), Modeling fair air traffic assignment in the vicinity of airports, *Transportation Research Part D* 65:213–228

日期：2026-10-21。PDF：`lit/chatelain2018.pdf`。DOI 10.1016/j.trd.2018.08.016。全文 16 页已读（含 Appendix A–I）。标注：[V] 原文核对；[A] 作者主张；[H] 我的推断。

## 1. 问题

机场周边的飞机噪声是负外部性；给定起降需求，把航班分配到若干预定义航线上，使居民总 annoyance 最小，同时满足一个由单参数控制的公平准则（§1, p.214）[A]。与传统声学方法不同，作者取 social-welfare 视角：把每条航线下的人口当作一个 player，用 SWF 聚合 disutility。

## 2. 贡献

1. **Minimization 版的 α-fairness SWF**（eq. 5, p.216）：
   $$W^{\min}_\alpha(u)=\sum_i \frac{u_i^{1+\alpha}}{1+\alpha},\qquad \alpha\ge 0,$$
   $u_i$ 为 player $i$ 的 disutility（annoyance）。作者声称它与 maximization 版 Atkinson/α-fairness（eq. 1）性质相同：对称、单调、独立于无关方、尺度独立、满足 Pigou–Dalton（$\alpha>0$ 时凸）；$\alpha=0$ 功利主义，$\alpha\to\infty$ minimax，$\alpha=1$ "proportional fairness (Nash 1950)"（p.216）[A]。
2. **Basic problem（航线不交叉）** 的解析结果（§3.2, eqs. 6–12, Props. 1–6）。
3. **Crossing routes 扩展**（§3.3, eqs. 13–15）：无解析结果，用 Julia-JuMP + Mosek 8.1 解凸规划。
4. **Brussels Airport 案例**（§4）：347 个 0.25 km² 区域、5 条起飞航线、6 种机型、日均 332 架次起飞；$\phi=1$；$\alpha\in\{0,0.2,\dots,7,\infty\}$。

## 3. 主体、决策、时序

单一 Central Decision Maker (CDM) 做静态分配；$n$ 条航线（或 $m$ 个区域）是被动的 players；没有策略互动、没有不确定性、没有合同。这是一个 normative resource-allocation 模型，不是博弈。

## 4. 数学（§3.2 原文转录）

Basic problem：$D$ 架航班分到 $n$ 条不交叉航线，航线 $i$ 权重 $w_i$（人口），annoyance $g_i(x_i)=x_i^\phi$，$\phi>0$：
$$\min\ \sum_i w_i\frac{(x_i^\phi)^{1+\alpha}}{1+\alpha}\quad\text{s.t.}\ \sum_i x_i=D,\ x\ge0.\tag{6–8}$$

- **Prop. 1**：$W^{\min}_\alpha$ 满足 Pigou–Dalton 当且仅当 $\alpha>\frac1\phi-1$，即 $\phi>\frac1{1+\alpha}$（App. B：二阶导 $(\phi+\phi\alpha-1)\phi w_i x_i^{\phi+\phi\alpha-2}>0$）[V]。含义：annoyance 凹（$\phi<1$）时必须取够大的 $\alpha$ 才 inequity-averse。
- **Prop. 2**：$\alpha=0,\phi=1$ 时所有航班压到权重最低的航线（若有并列，任意分配等价）[V]。
- **Prop. 3**（闭式解）：$\alpha\ge0$，$\phi>\frac1{1+\alpha}$ 时
  $$x_i=\frac{D}{\sum_{j\in N}(w_i/w_j)^{1/(\phi\alpha+\phi-1)}}\quad\forall i.\tag{9}$$
  $\alpha\to\infty$ 时 $x_i\to D/n$（均分）；$\phi$ 越大同样趋于均分（App. D，KKT）[V]。
- **Prop. 4**：$w_i$ 上升 → $x_i$ 下降、其余 $x_j$ 上升（由 eq. 9 直接得）。
- **Prop. 5**：权重从高权航线 $b$ 转到低权航线 $a$，所有其他 $x_j$ 上升；反之下降（App. E，微分 E.1–E.3）[V]。
- **Price of Fairness**（eq. 10）：$PoF(\alpha)=\dfrac{\sum_i w_i(x^*_{i,\alpha})^\phi-\sum_i w_i(x^*_i)^\phi}{\sum_i w_i(x^*_i)^\phi}$。上界（eqs. 11–12）：$\phi>1$ 时 $PoF(\infty)=\dfrac{\sum_i w_i}{n^\phi\sum_i w_i/(\sum_j (w_i/w_j)^{1/(\phi-1)})^\phi}-1$；$\phi=1$ 时 $PoF(\infty)=\dfrac{\sum_i w_i}{n w_j}-1$（$w_j$ 最小权重）。
- **Prop. 6**：$PoF(\infty,\phi>1)\le PoF(\infty,\phi=1)$，等号当且仅当所有 $w_i$ 相等（App. F）[V]。数值例：$n=5$，$w_i=i$，$D=100$，$\phi=1.5$ 时最大 PoF 0.623，$\phi=1$ 时 2（Fig. 1）。

Crossing routes（eqs. 13–15）：$\min\sum_j w_j\dfrac{\big((\sum_i\sum_a d_{ija}x_{ia})^\phi\big)^{1+\alpha}}{1+\alpha}$ s.t. $\sum_i x_{ia}=D_a$。$\alpha=\infty$ 用 epigraph 形式（eqs. 16–19）。

## 5. 实证/数值

Table 1 (p.219)：$\alpha=0$ 全部 323 架次在 R1，PoF 0；$\alpha$ 增大后向 R2/R3/R4 转移；$\alpha=\infty$ 时 PoF 158.2%，最大区域 annoyance 从 30,362 降到 9,801。三类航线：dominating（R1）、dominated（R2、R4，随 $\alpha$ 单调上升）、intermediate（R3、R5，先升后降）[V]。$\alpha>7$ 数值不稳定。Fig. H.5：$\alpha$ 大时目标函数由机场附近少数几个区域主导。

## 6. 局限（作者自述 + 我的）

- 作者：$\alpha$ 的取值无法从模型内部确定，要 CDM 事后在 PoF–标准差 trade-off 上选（§5）；crossing routes 没有解析结果；没有容量、时段、成本约束。
- [H] **"$\alpha=1$ 对应 Nash/proportional fairness" 这一说法在 minimization 版下并不自明**：$W^{\min}_1=\sum u_i^2/2$ 不是 $\sum\log u_i$ 的任何单调变换。作者依赖 Appendix A 证明 $\min W^{\min}_\alpha$ 与 $\max W_\alpha$ 在 $\sum u_i\ge k$（simplex）约束下解相同，但那是对称线性约束下的特例，对一般可行集 $X$（例如 crossing routes）不成立。所以 "embeds three fairness schemes" 的说法对 $\alpha=1$ 要打折扣；$\alpha=0$ 与 $\alpha=\infty$ 两端没问题。
- [H] 权重 $w_i$ 只是人口数，没有收入或脆弱性维度，所以它衡量的是 horizontal equity across zones，不是 vertical equity across groups。

## 7. 与本项目的关系

- **与 CBA 合同模型的关系：弱。** 这是单一决策者的静态分配，不含承诺、执行或第三方权利，对 `14` 的 C1–C5 没有内容。
- **可能的用处（[H]，未验证）：** 作者自己在 §5 末尾说模型适用于"任何负外部性要在多个 player 之间分摊"的情形，举例风机选址。数据中心的类比：一个 campus 的固定负担（噪声、卡车路线、取水、输电走廊）如何在相邻社区之间分配。Frederick 草案把 benefit areas 分成 Adamstown / Ballenger / Horsehead Run / Mountville 四块（recital 13，`frederick_cba_fas.txt:105-110`），这是"多个承受区域"的一个现成实例，但协议本身没有在区域之间分配负担的条款——所以目前没有 clause 能动机化这个模型。按 CLAUDE.md 的标准，它不进 model/，只作为 `04_fairness` 线的方法参考。
- **与 FDFL 线的关系：** eq. 5 是 α-fairness 用于 disutility 的一个干净写法，Prop. 1 的 $\alpha>1/\phi-1$ 条件（凹 loss 下 inequity aversion 需要更大的 $\alpha$）是一个可直接引用的小结果；PoF 的闭式上界（Prop. 6）也可引用。
