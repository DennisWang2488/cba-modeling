# Alpha extension：讨论记录（2026-10-21 至 10-23）

这份记录是 v0.1–v0.4 四轮之间的评估和决策，按时间顺序。每轮 GPT 的完整回复在 `gpt_replies/`，推导在 `research_notes/`，发出去的 prompt 在 `prompts/`。最后一节是待导师决定的问题。

## 0. 起点

10/15 开会后导师提到一个更新：把社区的 engagement / sentiment / trust 作为群体指标 α_j 加进决策过程。原始想法（见 `prompts/v01_prompt`）把 α 同时当作 trust、sentiment 和 welfare 的 proxy，并希望 α 在五个阶段（siting、engagement、drafting、construction、operation）每一步都更新。目标是得到"CBA 促进 welfare"的 managerial insight。

## 1. v0.1 评估（10/21）

GPT 做的第一件有用的事是把五个对象拆开：engagement e（决策）、物理信息 μ（belief）、trust α（关系状态）、support（反应）、welfare U（评价）。原 prompt 把它们混在一起，混着做难出 clean result。核心机制定为：α 是对自愿履约的信心，λ 是 fallback 有效的概率，q = α + (1−α)λ 进参与约束 x + qb ≥ H。

三个命题的分量：Prop 1（q 改变 upfront vs adaptive 组成）是线性 LP 的 corner；Prop 2（λ 先诱发 engagement 再替代）是 entry effect + intensive-margin substitution，机制不新；Prop 3（continuation 阈值 α_min）是代数。

当时我们提出的三个担忧：α 和"可购买的 reliability"没有区别（p = q 时）；Prop 1 完全依赖 c₁b 是沉没成本；文献定位缺 relational contracts（Baker–Gibbons–Murphy）。还指出 GPT 的所有最优合同都 bind 在 H，所以什么都没说明 welfare 提高了。

**当时的建议（后来收回）**：跳到 p ≠ q 做"选项 A"。

## 2. 导师意图的纠正

"fix a model" 不是固定某个 stylized model，而是：不要再盲目找机制，就一种或几种机制深入；不要很快否决一个简单结果，具体想为什么会这样、需要做什么。于是收回两处：把 Prop 1 判成 trivial，以及建议换方向。改用 (a)(b)(c) 规则处理每个负面结果：(a) 哪个对象在哪个假设类下失败；(b) 转成该类下的正命题；(c) 标准绕行及代价。

按这个规则重看 v0.1：Prop 1 的内容是 trust 以价格形式进合同、阈值 ρ = c₁/c₀ 是成本比；contingent cash 的边界不是脚注而是适用范围，而且它自己有正命题（面值 b = H/q 随 trust 下降膨胀，期望支付不变）。Prop 2 该挖的是切换点 λ* 的比较静态。Prop 3 和 Prop 1 的连接（continuation risk 折回成本比较）是动态模型的核心。

## 3. v0.2 评估（10/23）

v0.2 质量比 v0.1 高一档，而且拒绝了 prompt 里两个预设结论（β 承接 λ 的公共成本；低信任社区先 enforcement 再 engagement），拒绝得有道理。

站得住的：面值膨胀（Var(B) = H²(1−q)/q、期望短缺 H(1−q)）；Prop 3C"审查风险不改变进入门槛，只改变规模"（一阶节约压过二阶损失，b_R = (c₀q−c₁)/(πγΔ²)）；Prop 2B/2C 的 λ* 比较静态（∂λ*/∂a = −s/h < 0，两个 e 的导数方向不同是因为比较对象不同）。

判为 artifact 的：3F 的参与反转，完全由 Π[0,1] 截断造成。判为该继续挖的：3C 依赖补救成本零点无一阶项。

适用范围：81 点网格 60 点在 λ = 0 已采用 adaptive，Prop 2 的 entry effect 只在低 a、高 ρ、高 κ 的角落。

welfare 问题仍未动：所有最优合同 bind 在 x + qb = H，模型证的是"同样保障成本更低"，不是"社区更好"。

## 4. welfare 问题的诊断

不是效率问题，是分配问题：trust 降低成本，总剩余上升，但 v0.2 让开发商做最小成本优化，社区参与约束是约束不是目标，所以必然 bind，社区拿 reservation。谁的约束 bind，谁拿 reservation。

四个选项：(1) 县选目标 T ≥ H，开发商 IR bind，S* = M/c(q) − H；(2) 用风险而不是期望评价社区福利；(3) Nash bargaining 分配；(4) p ≠ q 的负面结果。确认基础模型里县本来就是 principal，选项 1 是把 alpha extension 接回原结构。决定 1 + 2 一起做，3、4 作为对照。

## 5. v0.3 评估（10/23）

模型闭合。主 claim 可以成立：县作为 principal 时，trust 的成本节约全部转化为社区保护，条件是 R 已知、县对社区有正权重、项目获批。比预期稳的点：县对开发商剩余有正权重 ν 也不破坏传递，只要 w − νc > 0。

三个最有价值的结果：A.6 两组分配（线性目标把剩余全给 w_j/C_j 最高的组，∂S_ℓ*/∂q_ℓ = 0：低信任组改善 trust 省下的预算流向高信任组）；B.2 instrument 区分（县只定总量则组成不变；能定 x、b 则底线 verified、增量 adaptive）；D 的组成切换（沉没分支内 b* = M/c₁ 与 q 无关，说服的损害只通过跨 ρ 的组成切换发生；x + λb ≥ H 是实际下界）。

我们 prompt 里的两个错误：A.7 网格 M 全 ≥ 1 所以展示不了可行性变化；E.1"当且仅当零缺口有一阶成本"不对，固定费零点不连续，正确判据是最低平均补救成本 inf K(d)/d。

A.6 的前提是可分成本；原 v0.1 技术是共同 b，非对称时未算。列为下一步。

## 6. v0.4 评估（10/23）

shared-b 算清了，比我们的粗算细。我们猜的"反转"（∂S_ℓ/∂q_ℓ > 0、∂S_k/∂q_ℓ = 0）只在两组底线都松弛时成立（情形 A）；低信任组底线仍绑定时 separable 结论在 shared 技术下继续成立（情形 B）；工具切换处总加权福利上升但某组 surplus 可以跳降（情形 C，q₁ 从 .499 到 .501，S₁ 从 1.25 降到 1.17）。正确表述：决定因素是该组底线是否仍绑定，不是技术本身。

其他收紧：面值膨胀要条件于目标固定（T 内生后沉没下面值不变、contingent 下面值下降）；风险厌恶救不了 3C（ε 调整在每个状态都降成本）；凸成本把进入和完全采用拆开但进入门槛仍是 ρ；no-commitment 时序边界（现在的结果是条件设计前沿，不是顺序均衡）；p = q 下群体异质 q_j 必须读成组特定交付概率。

可验证性：没有项目对应的群体信任面板。现有文件能验证的只有条款组成、面值、保障结构（P1、P2 的条件形式）；P3、P4 需要新数据。Frederick 的 $110M 只能做特定假设下的可行性算术，不是信任估计。

24 条命题去重：6 main、13 supporting、4 boundary、1 artifact。

## 7. 现在的判断

主线六条：trust 是 adaptive 的价格（P01）；面值膨胀，固定目标下（P02）；谁的约束 bind 决定节约归属（P15）；两组分配由技术和底线绑定决定（P18）；底线 verified、增量 adaptive（P20）；说服损害是组成切换，x + λb ≥ H 守底线（P22）。开发商侧机制（Prop 2、Prop 3）放附录。

还没写完整 paper tex，因为两件事卡着。

## 8. 待导师决定

1. **Claim**：是"CBA 设计如何影响分配"还是"CBA 优于无 CBA"。后者需要 no-CBA counterfactual；最简单的反事实（项目在普通监管下获批、社区承受 H）让 CBA 增量 = S* + H，几乎 trivial。我们倾向前者。
2. **技术**：主文用共享 b + 定向 x（v0.1 原设定，更贴近基础设施缓解）还是可分（更贴近定向基金）。v0.4 建议主文保留共享、可分作对照，按条款识别而不是给整个 CBA 贴标签。
3. 连带问题：R 已知是否可以作为完全信息基准接受；no-commitment 要不要在这篇里处理。

## 9. 下一步

1. 导师定了 1、2 之后写 5 页 memo（六条 main 各一段 + 假设表 + 两个待定问题并排），再合 paper tex。
2. 实证路线如果要走：先建"项目 × 条款 × 文件版本"数据集，和 `dataset/` 的条款编码对接，验证 P1、P2 的条件形式。
3. 文献定位：正面处理 relational contracts（Baker–Gibbons–Murphy 1994/2002；Poppo & Zenger 2002），说明 data-center CBA 多群体 + 监管 discretion 的差异。
