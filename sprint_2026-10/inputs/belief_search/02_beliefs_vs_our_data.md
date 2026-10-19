# 常见看法与我们自己的数据（2026-10-15）

角度：只用我们自己的文件，看哪些常见看法被推翻、哪些变得更复杂。数据来源：`dataset/clauses_v1.1.csv`（3,572 行，24 份文件）、`money_terms.csv`、`notes/clause_tables/commitments_cross_topic_2026-10-11.csv`（166 行），以及 `sources/pdftext/*.txt` 原文。标记方式：**[文件]** 表示文件原文或计数直接显示的内容；**[推断]** 是我的解读。

**每条结论都受这个限制：** 21 个数据中心项目，很多是草案、未签署副本或提案（Lancaster 是草案；Frederick 是被否决的提案；DeForest 是撤回的草案；Wallingford、Frye、Liberty、Middlesex 是未签署副本）。项目是通过搜索加 FAS 清单选出来的，不是随机样本。下面的数字只说明"这些机制存在、形式如何"，不能说明多常见，也不能做统计推断。我们也没有任何履约数据：合同写了什么，不等于实际上执行了什么。

## 总判断

数据最清楚地推翻的是看法 8（"地方政府是约束开发商的一方"）和看法 4（"暂停令和更严的地方规则保护居民"）。在发展协议和税收优惠类文件里，合同约束公共一方的程度与约束开发商相当：大约一半项目有冻结未来规则、排除暂停令或确认既得权利的条款。第二档是看法 6 和 3：就业承诺恰恰是执行条款最完整的议题，但数字很小，而且被写成有价格上限的选择权；真正没有执行手段的是运营期的伤害（噪声、用水、树木）。第三档是看法 1 和 2：所谓"社区收益"的付款对手方都是政府，金额只占所述投资的 0.01% 到 6%，其中最大的几笔出现在减税协议里，作用更像部分补回被放弃的税收。

**什么会让我改变看法：** 如果拿到签署后的终稿和履约记录（例如 El Paso 的补助是否真的被削减，Festus 的回购是否发生），并且发现冻结条款在诉讼中普遍被法院否定，看法 8 和看法 4 的结论就要大幅弱化。DeForest 6(L) 就是反例：它明确保留了村政府的治理权力。

**审稿人会认为是标准结论的部分：** 发展协议用"冻结规则、确认既得权利"换取开发商的捐建或付款，这是土地使用法文献中关于 development agreements 和 contract zoning 的老结论。优惠协议很少追回已发放的补贴，这一点 Good Jobs First 等已有大量记录。CBA 的第三方无法执行，也是 CBA 法律文献里的已知问题。相对新的内容只有：数据中心特有的资源优先权条款（供水短缺时项目排在哪里）、"暂停令超过 90 天就退还全部社区收益"这种条款，以及社区付款按减税年份排期的结构。

---

## 看法 8：地方政府是约束开发商的一方

**结论：被推翻（在 DA 和优惠类文件中）；证据在本样本中最强。**

[文件] 只看 deontic 为 `shall` 或 `shall_not` 的行，义务方为 city 的有 756 行，为 developer 的有 1,160 行。按项目看，分化很明显：

- 纯 CBA 或条款清单几乎不约束政府：pima_blue 0 行，liberty 0 行，stlouis 1 行，warrenton 1 行，lancaster 12 行（开发商 95 行）。
- 发展协议和优惠协议里，政府义务与开发商义务相当甚至更多。政府义务所占比例：beaverdam 0.74，dekalb_vector 0.72，frye 0.65，piqua 0.64，elpaso 0.55，port_washington 0.55，cedar_qts_full 0.54。

这些政府义务里有很大一部分是向开发商付补助（这在意料之中），但非货币类的限制也很多。[文件] 原文中有冻结规则、排除暂停令或确认既得权利条款的项目至少 10 个：

- Beaver Dam（p.11，标题为 "Moratoria or Interim Control Ordinances"）
- Piqua V.4（p.9）
- DeKalb 5.6（p.14，`dekalb_vector-035`）："No ordinance ... enacted after the Effective Date ... shall apply"
- Festus I.I.E（p.12–13，`festus-067/069`）：冻结的标准明确包括 "sound"
- Lancaster 12.2（p.19–20，`lancaster-239`）
- Frederick 8.3 与 9.4（`frederick-239/258/260`）
- El Paso 14.2 与 14.5（p.29，`elpaso-180`）："shall not add or modify any Applicable City Rule"
- DeSoto 5.9（`desoto-049`）
- Port Washington（p.5，开发商权益 "are vested"）
- DeForest 2（`deforest-005`），但 6(L)（`deforest-118`）保留了村政府的治理权力，是反例

[文件] 资源优先权方面：DeSoto Exh. H.E(1)（`desoto-230`）规定，宣布缺水时项目获得 "first priority classification"，排在它前面的只有居民室内饮用水、公共建筑和医疗机构。Hermantown 4.18(a)（`hermantown-082/083`）把居民放在前面，但要求市政府尽力减少对项目的限供。Frederick 3.1.C 和 8.3 规定，县政府降低项目的供水或排水配额即构成违约。Festus I.F.4 规定，市政府不能单方面修改供水计划。

[推断] 在这类文件里，"约束"是双向的；在冻结未来监管这一项上，合同约束的方向主要是公共一方。

**最可能错的地方：** 冻结条款在州法下可能无效，或者只在"有书面理由的公共健康需要"之外才适用。DeKalb 5.6 和 Beaver Dam 都留有例外，前提是 "reasonably found by the City, based on written findings"。我们看不到这些条款在实践中是否被援引过。

## 看法 4：暂停令和更严的地方规则保护居民

**结论：对已签约的项目被推翻；对尚未签约的项目，数据无法判断。**

[文件] 有三份文件出现了几乎逐字相同的 "Moratoria or Interim Control Ordinances" 条款：Beaver Dam（Meta）、DeKalb Project Vector 和 Piqua（J5/Shaytura）。[推断] 这是开发商一方律师的模板，不是地方政府起草的。

[文件] Frederick 9.4（`frederick-258/260`）规定，暂停令下开发商 "shall not be subjected to any additional regulation"；暂停令累计超过 90 天，开发商有权取回依据 4.5 和 4.6 已支付的全部款项。按 money_terms 加总，4.5 节涉及约 $81M（含实物捐建）。Frederick 3.2.B.4 和 8.3（`frederick-018`）还规定，县政府施加严于 55 dBA 的噪声限值即构成违约。Lancaster 12.2 写明，市政府在为数据中心分区修正案安排听证会之前签约，并同意项目 "shall not be affected or impacted by such legislation"。

[推断] 暂停令的保护作用只存在于签约之前：那时它是谈判威胁，与 `timeline_and_players_v0.tex` 说的"公共一方在闸口有筹码"一致。签约之后，合同把监管权变成一项有价格的负债：再收紧规则，就要退钱或承担违约责任。另一个相关现象：[文件] 被否决或撤回的项目（Frederick 2026-09-14 被否决，DeForest 2026-01-20 撤回，Provo 分区被拒）恰好是写给社区内容最多的几份文件。[推断] 地方的真实筹码可能是否决权，而不是从项目里抽取收益的能力。但这只是 3 个案例，不能当作规律。

## 看法 6：就业承诺是主要收益；看法 3：开发商承诺基本无法执行，只是公关

**结论：两条都需要修正。就业承诺是执行条款最完整的议题，但数字很小，而且被写成有价格上限的选择权；真正"无法执行"的是运营期的伤害。**

[文件] 跨议题表中，带金钱后果（罚款、减少补助、回购、追回）的行：就业 15 行（6 个项目），用水 13 行（12 行来自已撤回的 DeForest 草案），树木 2 行，噪声 1 行（同样是 DeForest 的回购条款）。有担保或保证金的行：噪声 2 行、用水 1 行、树木 4 行，全部来自 Loudoun，而且只担保施工前的缓解措施。就业 0 行。38 个"议题×项目"组合中，只有 12 个在运营期内有重复核实。

[文件] 就业数字（`jobs_clause_table_2026-10-11.csv`）：

- El Paso：$800M 投资对应 50 个全职岗位
- Cedar QTS：每期 $250M 对应 15 个 FTE
- Pima：75 个 FTE，对应第一期 $3.6B 资本投资（MOA 第 2(a) 节引用 EIS 的数字）
- Warrenton：70 个岗位（意向）
- St. Louis：第 3 年起 100 个岗位

[推断] 每个承诺岗位对应 $16M 到 $48M 的投资。

[文件] 就业承诺的法律形式：

- El Paso 4.3（`elpaso-055`，p.12）："Nothing in this Agreement shall be construed to require the Company to achieve the Employment Commitment"。达不到时，"sole and exclusive remedy" 是削减当年补助：41–49 人时每缺 1 人减 8 个百分点，40 人及以下当年全部取消；不追回以前年份。
- Cedar Google 5.2(c) 和 Cedar QTS 5.2(b)（`cedar_google-040`、`cedar_qts_full-064`）规定，就业未达标 "shall not constitute an Event of Default"。
- Pima 17.6.3（`pima_acquisition-168/169`）：每缺 1 人赔 $12,500，每期上限 $250,000，总额上限 $1,000,000，且为唯一补救。

[推断] Pima 的例子可以算一笔账：75 人、年薪不低于 $75,000，每年的工资总额是 $5.6M；一个人都不雇，最多赔 $1M。所以就业承诺在经济上是一项行权价已知的选择权。St. Louis 每缺 1 人赔 $2,000，也远低于一个岗位一年的工资。

这一组结论不太常见：常说"就业是虚的、环境条款是实的"，但我们的数据显示正好相反。就业条款有核实（年度自我认证）、有分级后果；噪声和用水在开业之后基本没有核实和后果。原因可能是：就业与政府自己的付款挂钩，政府可以停付；噪声没有这样的抓手。[推断] 由此可以得到一个可检验的说法：公共一方只能执行它自己付钱的那部分。

**最可能错的地方：** 噪声和用水的限值多半写在被引用的地方法规里（Frye、St. Louis、Festus、DeForest），执行可能走法规罚则，不走合同。我们只编码了合同，所以会低估这两类议题的执行力度。

## 看法 1：CBA 是社区获取价值的渠道，社区有筹码

**结论：需要修正，部分被推翻。**

[文件] 我们样本里的 CBA，签约方都是地方政府：Lancaster 是市政府，Liberty 是市政府加受款的非营利机构，Middlesex 是镇政府，Pima 是县政府，St. Louis 是市政府。没有一份由居民联盟签署。不允许第三方受益的条款出现在 21 份原文中的 14 份，包括 CBA 本身：Lancaster 13.3（p.20）、Liberty 5(l)（p.5）、Festus IV.U（p.21）："may only be enforced by City and Developer"。

[文件] 钱由谁分配：Middlesex（`middlesex-015`）和 Festus（`festus-023`）由政府 "sole discretion" 决定；Pima（`pima_blue-019`）由开发商 "sole discretion" 决定；Festus（`festus-024`）和 Lancaster 9.5.1（`lancaster-213`）规定开发商对钱的用途不承担责任。

[文件和推断] 社区付款相对项目规模的比例。分子是开发商付给地方政府、基金会或公共机构的款项（不含规费和成本分摊）；分母是文件里写明的投资额或面积。分母口径各不相同，下面的比例只能看数量级：

| 项目 | 社区付款（合同上限或计划总额） | 规模（来源） | 比例 |
|---|---|---|---|
| Port Washington | $150k×5 = $0.75M 付给 Town | 估计 $8B（`port_washington-005`） | 0.01% |
| Pima | $15M（`pima_blue-015`） | 第一期 $3.6B（MOA 第 2 节） | 0.4% |
| Festus | $3M×5 + $5M×5 = $40M，另有消防站 ≤$5M | 至少 $6B（原文 p.1） | 0.75% |
| Cedar QTS | $300k/年/期，总额上限 $18M（`cedar_qts_full-182`） | 预期 $750M；给开发商的补助上限 $1B（`cedar_qts_full-137`） | 投资的 2.4%；补助上限的 1.8% |
| Warrenton | $79.35M，其中 95% 给应急服务委员会、警长办公室、消防区 | 设备估值 $2.35B；债券上限 $85B | 3.4% 或 0.09% |
| Cedar Google | $400k/年/栋，总额上限 $36M（`cedar_google-089`） | 最低投资 $576M | ≤6.3% |
| 按面积计 | Liberty $27.75M/568,800 sq ft ≈ $49/sq ft（其中开发商自付约 $16/sq ft，`liberty-021` 规定开发商不承担租户份额）；St. Louis $30/sq ft；Frederick ≈ $81M/18.3M sq ft ≈ $4.4/sq ft；Loudoun $0.28/sq ft | | |

[文件] 几乎所有付款都以建设事件为触发：施工开始、取得入住许可、每栋或每期完工（`middlesex-008`、`pima_blue-016/017` "Payment will not be made for portions ... not developed"，以及 Lancaster 8.1、Cedar 6.7）。同时，开发商"没有义务建设"：El Paso 4.2（`elpaso-049`）、Beaver Dam 7(j)、DeKalb 5.9、DeSoto Exh. H.C。

[推断] 社区付款的规模跨越将近三个数量级，看不出与规模或伤害有关。付款跟着建设走，而开发商可以不建，所以社区其实是给了开发商一个免费的推迟或放弃选择权：分区和既得权利立即生效，钱要等建成才付。"社区有筹码"在签约前或许成立；签约后，合同结构把筹码交了出去。

**数据不能排除的情况：** 付款比例低，可能只是因为公共收益主要来自正常税收，CBA 付款本来就只是附加项。这就引出看法 2。

## 看法 2：数据中心带来税收但岗位很少

**结论："岗位很少"得到支持；"带来税收"需要修正：税收本身就是合同里的谈判条款。**

[文件] 至少 12 个项目在同一套文件里给了开发商减税或返还：

- El Paso：80% 财产税补助加上 Ch.312 减免
- Cedar Google：70% 价值减免 20 年，加上 75% 电力特许费返还
- Cedar QTS：补助上限 $1B
- DeKalb：电力税减免 50%，为期 20 年（`dekalb_vector-026/027`）
- Beaver Dam：TIF，两笔 MRO 各 $50M
- DeSoto：IRB 减免，按每平方英尺缴 PILOT（2026 年 $0.405）
- Piqua：CRA 减免加 PILOT
- Warrenton：Ch.100 债券
- Festus：减免
- Port Washington：TIF 偿付
- Wallingford：免税，以东道主费替代
- Middlesex：以 PILOT 作为后备

[文件] 社区付款与税收是相互替代的关系：

- Festus 的付款按 "Abatement Year 1–10" 排期（`festus-019/020`）。登记表注明付款以获得减免为前提；但 I.B.1(iii) 的原文在 OCR 中缺失，这一点有待核实。
- Middlesex 的 PILOT "shall be credited against the Community Benefits Payment"（`middlesex-017`），而且如果镇政府用这笔钱降低了税率，开发商要补差额（`middlesex-016`）。
- 反方向的条款也存在：DeForest 保证评估值不低于 $1.2B（`deforest-041`）；Wallingford 承诺不就评估值提出申诉（`wallingford-146/147`）。

[推断] "带来税收"这个说法默认税收是自动流入的；在我们的文件里，税额是双方谈出来的。社区付款中较大的几笔（Festus、Warrenton、Middlesex）可以理解为把被减免的税收部分退回给地方政府，并重新贴上"社区收益"的标签。要检验这一点，需要每个项目减免额的估计，我们手上没有。

## 看法 5：噪声限值保护邻居

**结论：需要修正。保护的对象和地点由合同界定，而且常常是一个上限。**

[文件] 受保护对象的写法各不相同：

- Lancaster 3.1.1（`lancaster-001`）只保护 "residence existing on the Effective Date"。
- Loudoun III.E 只保护相邻的、允许建独户住宅的地块，也就是按分区界定，而不是按实际住了谁。
- Frederick 3.2.B.4（`frederick-017`）在设施所在地块的 "boundary line" 处测量 55 dBA，同时禁止县政府设定更严的限值（`frederick-018`）。
- DeForest 以 1/4 英里为界，Festus 回购以 1,000 英尺为界，Port Washington 以住宅区边界为界。
- Frye 的基线只能由开发商委托更新；Wallingford 的 "design goals" 由业主的顾问设定。

[文件] 8 个有噪声条款的项目中，只有 2 个在运营期重复核实（frye、stlouis，都来自市法规）；33 行中只有 1 行带金钱后果。

[推断] 噪声条款同时起两个作用：保护现有邻居，以及给项目划定"最多受这么严的限制"。签约后新来的居民不在保护范围内。El Paso 14.1（p.29）在城市收到 250 英尺内住宅分区申请时规定了某项处理，但具体内容在 OCR 中丢失，需要回到 PDF 核对。如果内容是通知或保护项目，就是"保护项目不受新邻居影响"的直接证据。

## 看法 9：用水是这些协议主要处理的本地伤害

**结论：需要修正。用水条款有一大部分是在保障开发商的供水。**

[文件] 用水共 62 行，涉及 9 个项目。其中：

- 22 行是资源分配或公共一方的供水义务。DeSoto 的 Exh. H 一份就占 10 行，内容包括市政府 "warrants" 任何时候都有足够供水、项目享有优先级、不得收取针对项目的费率。
- 38 行是限制伤害的条款，其中 17 行没有写明保护谁。
- 明确写到居民或纳税人的只有 8 行，分布在 4 个项目：DeForest（撤回）、Hermantown、St. Louis、Cedar Google。
- 用水量的硬上限只有 Lancaster（每天 20,000 加仑）和 Frederick（0.3 MGD，提案已被否决），都没有计量条款。
- 多数项目通过规定技术（闭环、风冷）来回避耗水，这只在审批时检查一次。

[推断] 冷却耗水大多被技术规定排除在外，所以合同里真正要谈的用水问题，转成了短缺时谁优先、扩容费用由谁承担。

## 看法 7：收益惠及整个辖区，伤害集中在附近

**结论：得到支持，而且合同主动切断了钱和伤害之间的联系。**

[文件] 针对附近居民的条款只有两个项目：

- Festus I.G：12 户住宅自愿回购，价格为 2025-06-01 的市场价加 10%，评估师从开发商指定的三人中选。
- DeForest 5(H)–(I)：1/4 英里内的井修复和房屋收购；索赔必须在运营开始后一年内提出。这是撤回的草案。

其余付款都进入政府一般用途、基金会、应急服务或学校，由政府或开发商自行决定分配，而且开发商不对用途负责（见看法 1）。

[推断] 这是 CBA 文献里常见的批评，不新。新的只有一个细节：回购和索赔都有时间窗口（Festus 在入住许可后 36 个月关闭；DeForest 为运营开始后 1 年），伤害如果在之后出现，就不在覆盖范围内。

---

## 可以留作模型素材的两个模式（推断）

1. **执行力跟着公共资金走。** 有政府付款可以停付的议题（就业、投资额）才有分级后果；没有政府付款的议题（噪声、用水）只有一般违约条款。对应条款：El Paso 6.3、Cedar 6.5/6.9、Pima 17.6.3，对比噪声表。
2. **签约把公共一方的监管权变成一项负债。** 签约前，暂停令和否决权是筹码；签约后，同样的行为会触发退款（Frederick 9.4）或违约（Frederick 8.3、DeKalb 5.6）。对应条款：Frederick 9.4、Lancaster 12.2，以及模板化的 "Moratoria or Interim Control Ordinances" 条款。

两者都需要终稿和履约数据才能检验，我们的数据只能用来提出动机和情景。
