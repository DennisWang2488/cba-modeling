# 分阶段执行力文献检索：PPP、基于绩效的合同、审批关口与事后执行（2026-10-15）

**检索问题。** OR/OM 文献是否已经建模过这样一种合同：公共委托人的执行工具随项目阶段变化，在审批、施工许可、竣工/投运验收等关口之前（或关口当时）杠杆强且便宜（不批、扣发入住证、事前缴纳保证金），设施投运之后杠杆弱且昂贵（通知、补救期、诉讼、无法追回）；同时绩效（噪声、用水）只有在投运后才能观测？要回答的设计问题是：前置要求、检查、保证金/人质、投运后纠正规则在各阶段之间如何分配。

**方法与可信度说明。** 先用 Crossref API 按期刊 ISSN（MS、OR、MSOM、POMS、EJOR、TR-B、NRL、IISE、TS）做关键词检索，再用 OpenAlex / Semantic Scholar 取摘要，同时用网页搜索补充。下文所有引用的期刊、年份、卷期页码和 DOI 都经 Crossref 记录核对过。**出版社全文大多被拦截（INFORMS、ScienceDirect、SSRN、HAL 都返回 403 或机器人验证页面）**，所以除特别注明外，下面的内容**只基于摘要**。Chen, Sun & Xiao (2020) 和 Tian et al. 的描述来自仓库已有笔记（`lit/lit-search/lit-search-categorized.md`），本次没有重读。标注为"推断"的内容是我的判断，不是论文原话。

---

## 1. 结论

就我检索到的范围，**OR/OM 文献中没有一篇论文把"执行杠杆随阶段衰减"和"绩效只在投运后可观测"放进同一个合同设计问题里，并据此在多个阶段之间分配前置要求、保证金、检查和事后纠正规则。** 最接近的一篇是 Xu, Zhao & Petruzzi (2021, *MSOM*)：FDA 先放行（关口），投运后的义务（完成上市后研究）执行力很弱，论文用一个参数"enforceability of sanction"（撤市有多难）刻画这一点，监管者用截止期限加一张用户费菜单来诱导合规。但它只有一个关口和一个事后义务，执行力是外生参数，而不是随阶段变化的工具集合，也没有保证金或施工阶段。第二接近的是 Henry, Loseto & Ottaviani (2022, *MS*，属经济学/法经济学风格)：两阶段（事前审批、事后撤回），比较审批、撤回与责任三种制度；但其中没有付款或保证金合同，也没有开发商的努力道德风险。第三条线是供应链质量文献（Babich & Tang 2012；Rui & Lai 2015；Nikoofal & Gümüş 2018；Baiman, Fischer & Rajan 2000；Balachandran & Radhakrishnan 2005）：它们比较"在源头检查/延期付款（人质）"与"在终端或交付后追责"，在结构上与我们的问题同构。但委托人是私人买方，事后杠杆（扣款、退货、保修罚金）一般不会因为"已经投运"而失效。**审稿人会认为以下结果是标准结果：** 有限责任下事前保证金或延期付款可以替代检查（Babich & Tang 2012；Rui & Lai 2015）；内部失败与外部失败哪一种可签约，决定能否达到一阶最优（Baiman et al. 2000）；事后执行越弱，事前审批越应该严格或越应该要求前置保证（Henry et al. 2022 的直觉）。

---

## 2. 最相关的文献（按与我们问题的接近程度排序）

| # | 文献（已核实） | 类型 | 建模内容：阶段、工具、信息时序 | 接近程度 | 阅读范围 |
|---|---|---|---|---|---|
| 1 | Xu, L., Zhao, H., Petruzzi, N.C. (2021). Inducing Compliance with Postmarket Studies for Drugs Under FDA's Accelerated Approval Pathway. *MSOM* 23(1):170–190. doi:10.1287/msom.2019.0822 | OR/OM | Stackelberg 博弈：监管者先放行药品，再设上市后研究的截止期限；厂商有私人成本，努力不可观测。工具是"截止期限 + 依期限而定的用户费菜单"（甄别机制）。**"enforceability of sanction"（撤回未经证实药品的难度）是关键参数**，执行力越强、成功概率越高，机制越能诱导合规。 | **高**：唯一一篇明确把"放行之后执行力弱"建模为参数、并据此设计事前工具的 OR/OM 论文。不足：只有一个关口；执行力外生；没有施工阶段，也没有保证金或人质；用户费何时支付我无法从摘要确认。 | 摘要（UNL 仓储有 PDF，抓取被拦截） |
| 2 | Henry, E., Loseto, M., Ottaviani, M. (2022). Regulation with Experimentation: Ex Ante Approval, Ex Post Withdrawal, and Liability. *MS* 68(7):5330–5347. doi:10.1287/mnsc.2021.4164 | 发表在 MS（business strategy 部门），方法是法经济学 | 两阶段信息扩散：引入前做有成本的实验，然后决定采用或放弃；采用后继续学习，坏消息累积到一定程度时撤回。比较责任、撤回、审批三种制度。结论包括审批应宽松、对正外部性大的活动应排除责任追究等。 | **高（概念上）**：几乎就是"关口审批 vs 事后撤回 vs 事后责任"的分工问题。不足：没有付款或保证金合同，没有开发商的隐藏努力；推断：撤回被当作可行的事后工具，而 CBA 情形下投运后基本没有对应的"撤回"。 | 摘要（CEPR DP13224 和 HAL 有 PDF，均被拦截） |
| 3 | Babich, V., Tang, C.S. (2012). Managing Opportunistic Supplier Product Adulteration: Deferred Payments, Inspection, and Combined Mechanisms. *MSOM* 14(2):301–314. doi:10.1287/msom.1110.0366 | OR/OM | 延期付款（人质）可以完全威慑掺假，检查做不到；两者组合没有额外价值。缺陷在交付之后才被发现。 | **中高**：结构与"事前保证金 vs 投运后检查"相同。不足：私人买方；延期付款期间杠杆不衰减。**仓库已有**（08 §5）。 | 仓库笔记 |
| 4 | Rui, H., Lai, G. (2015). Sourcing with Deferred Payment and Inspection under Supplier Product Adulteration Risk. *POMS* 24(6):934–946. doi:10.1111/poms.12313 | OR/OM | 加入内生采购量和**一般的缺陷发现过程**（"information accumulation rate"）。最优延期付款可以全部延期，也可以部分延期，取决于道德风险强度和信息积累速度；延期付款与检查可能互补。 | **中高**：缺陷的"揭示速度"对应我们"投运后才可观测"；可以直接借用"信息到达速度决定扣留多少、扣留多久"。不足：没有阶段性执行力衰减；委托人是私人主体。 | 摘要 |
| 5 | Nikoofal, M.E., Gümüş, M. (2018). Quality at the Source or at the End? Managing Supplier Quality Under Information Asymmetry. *MSOM* 20(3):498–516. doi:10.1287/msom.2017.0652 | OR/OM | 比较基于产出的激励（交付后，对应延期付款）与基于行动的激励加源头检查；供应商有私人风险类型。检查成本高或信息不对称低时，基于产出的合同更好。 | **中高**：标题就是"在源头还是在终端"，对应"在关口检查还是在投运后考核"。不足：终端考核没有执行力折扣。 | 摘要 |
| 6 | Baiman, S., Fischer, P.E., Rajan, M.V. (2000). Information, Contracting, and Quality Costs. *MS* 46(6):776–789. doi:10.1287/mnsc.46.6.776.11939 | OR/OM（会计/OM） | 供应商的预防努力与买方的检验努力构成双边道德风险；内部失败（检验时发现）与外部失败（售出后失败）哪一种可签约，决定能否达到一阶最优。 | **中**：内部失败 vs 外部失败 ≈ 关口时发现 vs 投运后发现。是"哪种事件可签约"的经典基准，审稿人会视为标准结果。 | 摘要 |
| 7 | Balachandran, K.R., Radhakrishnan, S. (2005). Quality Implications of Warranties in a Supply Chain. *MS* 51(8):1266–1277. doi:10.1287/mnsc.1050.0408 | OR/OM | 惩罚合同分别基于进货检验信息或外部失败信息；双边道德风险；还检查惩罚是否满足"公平"条件（不超过损失）。 | **中**：可以直接对应"关口检验 vs 投运后违约罚款"；其中的公平上限在概念上接近我们的有限责任/罚款上限。 | 摘要 |
| 8 | Chen, L., Lee, H.L. (2017). Sourcing Under Supplier Responsibility Risk: The Effects of Certification, Audit, and Contingency Payment. *MS* 63(9):2795–2812. doi:10.1287/mnsc.2016.2466 | OR/OM | 三种工具：事前认证（甄别）、过程审计、或有付款（违规曝光后扣款）。单独使用时，审计和或有付款的甄别效果不如认证，但三者互补。 | **中**：最接近"前置要求 + 检查 + 事后扣款"的多工具组合。不足：静态模型，没有阶段执行力差异。 | 摘要 |
| 9 | Walker, M.J., Katok, E., Shachat, J. (2023). Trust and Trustworthiness in Procurement Contracts with Retainage. *MS* 69(6):3492–3515. doi:10.1287/mnsc.2022.4516 | OR/OM（实验 + 模型） | 保留金：完工后根据缺陷释放扣留的价款；买方在判定完工时有自己的道德风险；保留金比例高会抑制投标参与。 | **中**：保留金就是建设项目中的"关口人质"。不足：重点是信任和实验证据，不是阶段执行力设计。 | 摘要 |
| 10 | Silaghi, F., Sarkar, S. (2021). Agency problems in public-private partnerships investment projects. *EJOR* 290(3):1174–1191. doi:10.1016/j.ejor.2020.08.050 | OR/OM | 实物期权框架下的 PPP 特许合同，努力不可观测；对偷懒施加惩罚的监控技术会推迟投资，但提高政府收益；有退出期权时，常规付款与终止补偿在激励上互为替代。 | **中**：OR/OM 中少有的公共委托人 + 道德风险 + 监控 + 终止的 PPP 模型。不足：没有区分施工期与运营期的执行力。 | 摘要（经 RePEc 转述） |
| 11 | Kim, S.-H. (2015). Time to Come Clean? Disclosure and Inspection Policies for Green Production. *OR* 63(1):1–20. doi:10.1287/opre.2015.1345 | OR/OM | 监管者选择检查频率（随机或定期）和罚款；企业动态决定是否主动披露随机发生的违规；部分披露均衡中检查强度与罚款由替代变为互补。 | **中**：最接近"投运后的环境合规执行"阶段。只覆盖运营期，没有关口阶段。 | 摘要 |
| 12 | Kim, S.-H., Cohen, M.A., Netessine, S. (2007). Performance Contracting in After-Sales Service Supply Chains. *MS* 53(12):1843–1858. doi:10.1287/mnsc.1070.0741 | OR/OM | 多任务委托代理；基于可用率的合同；研究**合同条款如何随产品部署生命周期演变**（因为支持成本的不确定性变化）。 | **低中**：有生命周期阶段，但随阶段变化的是不确定性，不是执行力。 | 摘要 |
| 13 | Iossa, E., Martimort, D. (2015). The Simple Microeconomics of Public-Private Partnerships. *J. Public Economic Theory* 17(1):4–48. doi:10.1111/jpet.12114 | **经济学** | 捆绑建设与运营：风险厌恶企业做不可签约的降本与质量努力；建设期的投入影响运营期的成本或质量；讨论融资方、灵活性、成本超支、监管机会主义。 | **中（econ 基准）**：PPP 阶段文献的标准引用。不足：关注的是捆绑 vs 分包，而不是公共方执行杠杆随阶段衰减。推断：PPP 文献中通常是**政府**在事后有机会主义（企业投资已沉没），与我们"开发商在投运后杠杆更强"的方向相反。 | 摘要 |
| 14 | Danau, D., Vinella, A. (2021). Under/Over-Investment and Early Renegotiation in Public-Private Partnerships. *J. Industrial Economics* 69(4):923–966. doi:10.1111/joie.12280 | **经济学** | 建设期投资影响运营成本；政府在施工中替换企业的代价很高；道德风险严重时，诱导"施工中重谈"的合同反而更便宜。 | **中**：明确区分施工期和运营期，并让替换（执行）成本随阶段变化，是 econ 中最接近"阶段执行力"的一篇。 | 摘要（Bari 大学仓储页面） |
| 15 | Chen, M., Sun, P., Xiao, Y. (2020). Optimal Monitoring Schedule in Dynamic Contracts. *OR* 68(5):1285–1314, doi:10.1287/opre.2019.1968；Tian, F., Astashkina, E., Duenyas, I. (2025). Dynamic Contract Design in the Presence of Double Moral Hazard. *MS* 71(8):6475–6494, doi:10.1287/mnsc.2022.01169 | OR/OM | 都是无限期连续时间、平稳模型；监控和终止由承诺效用这一状态变量触发，**不随项目阶段变化**；终止在任何时点都可行。 | **低（就本问题而言）**：执行工具依赖状态而不依赖阶段；"终止始终可用"恰好与 CBA 投运后无法终止的情形相反。**仓库已有。** | 仓库笔记（本次未重读） |

**另外看到但相关性较低的文献：** Kwon, Lippman, McCardle & Tang (2010) *MSOM* 12(4):692–707（项目中的延期付款）；Crama, De Reyck & Degraeve (2008) *OR* 56(6):1539–1552（里程碑付款 vs 提成，即按阶段付款）；Hwang, Radhakrishnan & Su (2006) *MS* 52(10):1472–1482（供应商认证 vs 进货检验）；Chao, Iravani & Savaskan (2009) *MS* 55(7):1122–1138（召回成本分摊，即售后追责）；Lee & Li (2018) *POMS* 27(2):304–322（投资、检查、激励三种工具）；Plambeck & Taylor (2016) *MSOM* 18(2):184–197（供应商规避审计）；Yapar, Chick & Gans (2025) *MS* 71(8):6793–6815（有条件批准与上市后试验期间的临时价格）；Feng, Zhang, Gao & Zhang (2016) *TR-B* 91:466–491（私人收费公路，服务质量不可签约，用关系型合同；只核实了题录，没看到摘要）；Jin et al. (2021) *EJOR* 291(2):512–524 和 Wang et al. (2018) *TR-B* 110:137–159（BOT 特许期与最低收入保证，都是定价/期限问题，不涉及执行）；Páez-Pérez & Sánchez-Silva (2016) *EJOR* 254(2):576–594（PPP 绩效监控的动态委托代理，方法是基于主体的仿真）。econ/法学经典：Williamson (1983) *AER* 73(4):519–540（hostages，没有 DOI，未在线核实页码，按常见引用记录）；Hart (2003) *Economic Journal* 113(486):C69–C76, doi:10.1111/1468-0297.00119；Bennett & Iossa (2006) *J. Public Econ.* 90(10–11):2143–2160, doi:10.1016/j.jpubeco.2006.04.001；Iossa & Martimort (2012) *RAND J. Econ.* 43(3):442–474, doi:10.1111/j.1756-2171.2012.00181.x。

---

## 3. 研究空白（谨慎表述）

以下是基于摘要层面阅读的推断，读完 #1、#2、#4 的全文后需要复核。

1. **执行力是阶段的函数，而不是常数。** 现有 OR/OM 模型里，事后执行力要么完全可用（Babich & Tang 一类：扣款、退货始终可行；Chen et al.：终止始终可行），要么是一个外生参数（Xu et al. 的 enforceability）。我没有找到这样的模型：同一个公共委托人在关口 \(k = 1, \dots, K\) 拥有不同成本、不同力度的工具，并且投运这一事件本身使杠杆断崖式下降（如不再能扣发入住证），据此求解最优的前置时间表。这可能是新的，但审稿人很可能把它看作 Xu et al. 加 Babich & Tang 的组合，所以需要一个它们推不出的结果，例如：前置保证金的最优规模对"投运后执行力"不单调；或者最优检查应该放在最后一个仍有杠杆的关口，而不是投运后。
2. **执行力的不对称方向。** PPP 经济学文献主要担心政府在事后的机会主义，企业投资沉没后被政府套牢（Iossa & Martimort 2015；Danau & Vinella 2021 中的替换成本）。CBA/开发协议的情形方向相反：投运后是地方政府失去杠杆，开发商的沉没投资反而使县政府无法以撤销相威胁（推断，需要用条款数据中的补救期、无追回条款来支撑）。在 OR/OM 中，以这一方向为核心的模型我没有找到。
3. **绩效只在投运后揭示，且由第三方（居民）承受。** 质量文献中的"外部失败"由买方自己承受；Xu et al. 中的健康风险由患者承受，最接近这一点。CBA 中噪声和用水的外部性落在居民身上，而委托人（县政府）的目标中居民权重是一个设计选择，可以连接到仓库 04_fairness 中的公平维度。
4. **多工具的阶段分配。** Chen & Lee (2017) 和 Lee & Li (2018) 研究多工具的互补性，但都是静态模型。"哪种工具放在哪个阶段"（保证金在审批前、检查在验收时、纠正规则在投运后）这一分配问题，就摘要所见没有人直接建模过。

**这些数据无法排除的情况：** 可能存在我未检出的 EJOR、TR-B 或 IISE 论文，它们用"分阶段的惩罚上限"或"执行概率随时间下降"建模建设项目（检索词主要是英文 PPP/BOT/inspection/bond，没有覆盖"stage-dependent penalty"一类表述）；也可能存在 econ 中的 limited enforcement 文献（如 Guasch, Laffont & Straub 关于特许重谈的研究，本次没有检索）已经给出了核心直觉。

---

## 4. 建议下一步下载（最多 5 篇）

1. Xu, Zhao & Petruzzi (2021) MSOM：SSRN 预印本 <https://ssrn.com/abstract=3471632>；UNL 仓储 <https://digitalcommons.unl.edu/supplychain/14>。重点看 enforceability 参数如何进入模型，以及用户费是在批准前还是批准后支付。
2. Henry, Loseto & Ottaviani (2022) MS：CEPR DP13224 <https://repec.cepr.org/repec/cpr/ceprdp/DP13224.pdf>；HAL <https://hal-sciencespo.archives-ouvertes.fr/hal-03874153>。重点看两阶段之间的工具替代关系。
3. Rui & Lai (2015) POMS，doi:10.1111/poms.12313。重点看信息积累速度如何决定延期比例，可以直接映射到"投运后多久才能观测到噪声/用水"。
4. Danau & Vinella (2021) JIE，SSRN 版 doi:10.2139/ssrn.3474191。这是阶段相关替换成本的 econ 模板。
5. Silaghi & Sarkar (2021) EJOR，doi:10.1016/j.ejor.2020.08.050。这是 OR 期刊中公共委托人 + 监控 + 终止补偿的 PPP 模板，可作为 related-work 中 PPP 一段的锚点。
