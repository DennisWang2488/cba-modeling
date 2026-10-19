# 阶段 0.1 文献核对：第 1 名（财政依赖使执行失去可信性）是否已被做过（2026-10-15）

读的是 `lit/xu2021.pdf`（Xu, Zhao & Petruzzi，MSOM Articles in Advance 版，2020-06-19 上线，即后来的 23(1):170–190）和 `lit/hlo_final.pdf`（Henry, Loseto & Ottaviani，**2021-06-23 工作论文版**，不是 MS 2022 刊出版；刊出版的模型若有改动，这里看不到）。两篇都读了全文正文；附录未读。

## 结论

**放弃标准没有触发。** 两篇论文都没有让可执行性依赖于监管者从企业得到的收入，也没有付款时点的比较结论。定向检索也没有找到 OR/OM 中"委托人收持续付款 → 事后惩罚不可信"的模型。但检索只用了网页搜索，没有用 Google Scholar 正向引用和 INFORMS 全文库，所以"没找到"的强度有限。

**风险的位置变了。** 主要风险不再是"已经被做过"，而是两条：

1. 审稿人会说"这只是把 Xu et al. 的外生 s 内生化"，是一个自然延伸。Xu et al. 自己在引言里把执行难的一部分原因归于 FDA 对"病人可及性"的顾虑（p.3、p.5 引 GAO 2009），也就是监管者自己的事后成本，但随后把它压进外生参数 s（p.6："We assume that s is exogenously given"；p.19–20 结论再次说明）。[推断] 这既是我们的切入口，也是审稿人"显然的延伸"批评的来源。
2. 关系型合同的框架（Taylor & Plambeck 2007 MS）可以把我们的机制改写成"委托人自身的 IC 约束"。全文没读，需要核对。

## Xu, Zhao & Petruzzi (2021)

[文件]
- 可执行性 s 是外生参数：撤市过程的时长 τ(s) ~ Exp(s)，s 由药品特性和病人、医生的抵制决定（p.6）。
- 监管者**没有事后选择**：错过截止期限后，撤市程序自动启动（p.5 Figure 1 的事件顺序），不存在"监管者事后决定要不要制裁"。
- 用户费 F 是**一次性前置付款**，"has no impact on the manufacturer's choice of λ"（p.7）。监管者目标是 U(d)+F（问题 (1)，p.9），所以监管者确实看重收费，但收费与执行无关。
- 主要结论：用随截止期限变化的用户费菜单做甄别；合规概率随 s 和成功概率 α 上升；s 低时核实努力更有价值（Prop. 1–6）。

[推断] 与我们的关系：
- 用户费的时点，正好落在我们说的"一次性前置，不产生依赖"那一档。现实中 PDUFA 用户费按年续收，FDA 依赖它的问题在政策文献里有讨论（NEJM 2018 的 PDUFA 回顾）；Xu et al. 把这一渠道建模在外。
- 两个模型的方向相反：Xu et al. 中付款流向监管者、但与制裁无关；我们的机制要的是"付款流向公共一方，并且制裁会切断付款"。

## Henry, Loseto & Ottaviani (2021 WP / 2022 MS)

[文件]
- 规划者在 t=0 **承诺**责任率 L、批准标准 S、撤回标准 z（§3.2 "commit at date 0"，§3.3 "commitment to withdraw"，§3.4 同）。没有有限承诺。
- 企业的流收益 v_f 是外生的，不随监管工具变化（§3.1，p.15）。规划者不从企业收任何付款。
- 规制俘获在结论里被列为未来研究方向（p.30）。
- 主要结论：规制应当宽松；正外部性大时应取消责任（为 preemption doctrine 提供依据）。

[推断] 与第 1 名没有重叠；它是第 2 名（事前审批 vs 事后撤回）的背景文献。

## 定向检索（OR/OM 优先）

没有找到直接对应的 OR/OM 论文。最近的邻居如下，按威胁程度排序：

1. **Silaghi & Sarkar (2021, EJOR 290(3):1174–1191)**。PPP 特许合同，有监控、有终止补偿；"常规付款与终止补偿在激励上互为替代"（据 13 号报告转述，只看过摘要）。**这是最需要读全文的一篇**：如果它的政府终止决策是事后选择，并且终止会让政府失去某项收入，就和我们很近。不过 PPP 中付款方向通常是政府 → 企业，与我们相反（推断）。
2. **Taylor & Plambeck (2007, MS 53(10):1577–1593)** 及 Plambeck & Taylor (2006, MS)。关系型合同靠持续关系的价值来自我执行。[推断] 审稿人可能说我们的可信性约束 $w\tilde h \ge \theta(P+T)$ 就是委托人的 IC 约束。区别在于：关系型合同里惩罚是回到静态纳什，本身可信；我们这里是一次性的强制裁会切断一条外生的财政流，而这条流的大小由同一份合同决定。这个区别要在全文核对后写清楚。
3. **Babich & Tang (2012, MSOM)**，已从 `lit/babich2012.pdf` 摘要确认：延期付款是买方扣住付给供应商的钱，可以完全威慑掺假。方向与我们相反，计划里的定位成立。
4. 经济学（只作标注为 econ 的参照）：Dewatripont & Maskin (1995) soft budget constraint；银行监管的 regulatory forbearance（例如 ECB WP 1196，2010，监管者因声誉或传染顾虑不关闭银行）；中国地方财政压力削弱环境执法的实证文献。这些说明"收入依赖 → 执法放松"的直觉在经济学里是已知的。**所以新意不能放在直觉上，只能放在付款时点的设计结论上**（与 Babich & Tang 方向相反的排序；税收减免提高可信性）。

## 需要用户做的事

- 下载 Silaghi & Sarkar (2021, EJOR) 和 Taylor & Plambeck (2007, MS) 全文，放进 `lit/`。
- 如果方便，在 Google Scholar 查 Xu et al. (2021) 的正向引用，看有没有论文把 enforceability 内生化。网页搜索做不到这一步。

## 检索记录

网页搜索的关键词：regulator revenue dependence / enforcement credibility；limited commitment + local tax revenue + compliance；buyer dependence + termination threat；PPP + payment timing + limited commitment；relational contracts + Taylor Plambeck；enforceability endogenous + accelerated approval。都没有返回 OR/OM 期刊中的直接对应。
