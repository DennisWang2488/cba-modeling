# 清洁能源菜单：Screening 模型一页表述

日期：2026-09-15。条款依据：Lancaster CBA Draft §3.3、§7.1、§8.2.3。假设编号 A1–A6 见末尾。

---

## 1. 基本要素

- **类型**：代理人（租户+业主合并，A1）的采购溢价类型 $\theta\in[\underline\theta,\bar\theta]$，密度 $f$，分布 $F$，城市不可观测。
- **覆盖率定义** $d\in\mathcal D=\{\text{REC-anywhere},\ \text{regional PPA},\ \text{hourly match}\}$，城市选择。
- **覆盖率** $q\in[\underline q,1]$，草案 $\underline q=0.6$。可核验（合同证明 + §7.1 年报），A2。
- **合规成本** $c(q,\theta;d)$：$c_q>0,\ c_{qq}\ge0,\ c_\theta>0,\ c_{q\theta}>0$（单交叉）；$c(0,\theta;d)=0$。定义越严，$c$ 越高。
- **覆盖率效益** $B(q;d)$，$B_q\ge0$，$B_{qq}\le0$；REC-anywhere 下 $B_q\approx0$（A3）。
- **付款** $P\ge0$，进入城市清洁能源基金，每美元社会价值 $\lambda>0$；影子价格 $\beta\ge0$。二者为政策参数（A4）。
- **外部选项**：§3.3.6——全程 100% 合规，或不合规面对禁令，期望成本 $\rho$（A5）。
  $$\bar u(\theta)=\min\{c(1,\theta;d),\ \rho\}.$$
- **管理成本** $C_A(K,d)$：$K$ 档菜单与定义 $d$ 的核验成本，$K$ 越大、$d$ 越严越高。

## 2. 机制

由显示原理，城市公布直接机制 $\{q(\theta),P(\theta)\}_{\theta}$ 与定义 $d$。代理人效用
$$U(\theta)=-c(q(\theta),\theta;d)-P(\theta).$$

## 3. 城市问题

$$\max_{d\in\mathcal D}\ \max_{q(\cdot),P(\cdot)}\ \int_{\underline\theta}^{\bar\theta}\Big[\beta\,B(q(\theta);d)+\lambda\,P(\theta)\Big]f(\theta)\,d\theta-C_A(K,d)$$
s.t.
- (IC) $\ \theta\in\arg\max_{\hat\theta}\ -c(q(\hat\theta),\theta;d)-P(\hat\theta)\quad\forall\theta$
- (IR) $\ U(\theta)\ge-\bar u(\theta)\quad\forall\theta$
- (FL) $\ q(\theta)\in[\underline q,1]$；(NN) $\ P(\theta)\ge0$（城市不向业主付款，Been 的 exaction 边界，A6）

## 4. 化简

单交叉下，(IC) $\iff$ 包络条件 $U'(\theta)=-c_\theta(q(\theta),\theta;d)$ 且 $q(\cdot)$ 非增。故
$$U(\theta)=U(\bar\theta)+\int_\theta^{\bar\theta}c_\theta(q(s),s;d)\,ds,\qquad P(\theta)=-c(q(\theta),\theta;d)-U(\theta).$$
$U$ 递减，(IR) 在 $\bar\theta$ 处绑定：$U(\bar\theta)=-\bar u(\bar\theta)$。分部积分后
$$\mathbb E[P]=\bar u(\bar\theta)-\int\Big[c(q,\theta;d)+\tfrac{F(\theta)}{f(\theta)}c_\theta(q,\theta;d)\Big]f\,d\theta .$$
代入得**虚拟目标**（给定 $d$）：
$$\max_{q(\cdot)\ \text{非增}}\ \int\Big\{\beta B(q;d)-\lambda\Big[c(q,\theta;d)+\tfrac{F}{f}c_\theta(q,\theta;d)\Big]\Big\}f\,d\theta+\lambda\bar u(\bar\theta)-C_A .$$
逐点一阶条件（内点）：
$$\beta\,B_q(q^*(\theta);d)=\lambda\Big[c_q(q^*,\theta;d)+\tfrac{F(\theta)}{f(\theta)}c_{q\theta}(q^*,\theta;d)\Big].$$
非增性若不满足则用 ironing。(NN) 由 $P(\theta)\ge0$ 逐点检验；最低类型 $\underline\theta$ 的付款最小，若 $P(\underline\theta)<0$ 则以 $P(\underline\theta)=0$ 替代绑定并重解。

## 5. 立即可读出的性质

1. **向下扭曲**：除 $\underline\theta$ 外，$q^*(\theta)<$ 完全信息解；高成本类型覆盖率更低、付款更高。这是草案菜单方向的理论对应。
2. **$\beta=0$ 的退化**（REC-anywhere 且城市不赋政策价值）：虚拟目标只剩 $-\lambda[\cdot]$，最优 $q^*\equiv\underline q$，菜单退化为单一收费 $P=\bar u(\bar\theta)-c(\underline q,\cdot)$ 的信息租提取。**含义**：在该定义下"清洁能源承诺"在模型里是收入工具。
3. **外部选项内生**：$\bar u(\bar\theta)=\min\{c(1,\bar\theta;d),\rho\}$。定义 $d$ 变严会同时抬高 $c$（降低所有类型的付款能力）和抬高 $\bar u$（提高可提取总额），方向相反；禁令风险 $\rho$ 封顶。这是 $d$ 与 $P$ 必须联合设计的形式表达。
4. **定义的选择**：$d^*=\arg\max_d\{V^*(d)-C_A(K,d)\}$，其中 $V^*(d)$ 为第 4 节的值。REC-anywhere 有最低 $c$ 与 $C_A$ 但 $B_q\approx0$；regional PPA 反之。

## 6. 草案菜单的评价

草案 = $K=3$ 阶梯：$(q,P)\in\{(1,0),(0.8,D_1),(0.6,D_2)\}$，加外部选项 §3.3.6。类型按无差异点分段：
$$\theta_1:\ c(1,\theta_1)=c(0.8,\theta_1)+D_1,\qquad \theta_2:\ c(0.8,\theta_2)+D_1=c(0.6,\theta_2)+D_2,\qquad \theta_3:\ c(0.6,\theta_3)+D_2=\bar u(\theta_3).$$
$V_{\text{draft}}$ 直接按分段积分。要回答的三个量：
$$\Delta_1=V^*-V_{\text{draft}},\qquad \Delta_2=V^*-V^*_{K=3},\qquad \Delta_3=V^*_{K=3}-V_{\text{draft}}.$$
$\Delta_2$ 是"三档粗菜单的代价"；$\Delta_3$ 是"草案价格定错了多少"。两个园区若类型分布不同（$F_{LPE}\ne F_{LPW}$），比较统一菜单与分园区菜单，对应草案按园区差异定价。

## 7. 假设

- **A1** 租户与业主合并为一个代理人；租约分摊不影响总成本。
- **A2** 覆盖率可无成本核验；证明合同存在等同于交付（忽略 §3.3.2 的 10 年 vs 20 年缺口）。
- **A3** $B(q;d)$ 为模型输入；本项目不估算区域电网边际排放。
- **A4** $\beta,\lambda$ 为政策参数，以其为轴报告结果。
- **A5** 禁令的期望成本 $\rho$ 为参数；项目层面参与约束已在 CBA 整体满足。
- **A6** 城市不能净付款给业主（$P\ge0$）；$\underline q$ 为法定或政治底线。

## 8. 扩展（不进基准）

(i) 两期：10 年合同后第二期无义务，代理人预期续约谈判；(ii) 交付道德风险：年报 % 可与合同偏离，加入 §7.1 核验概率；(iii) 基金用途内生：$\lambda$ 取决于 §8.2.3 委员会中业主投票权；(iv) 分园区类型分布与 LC 递减规则（§3.3.5）。
