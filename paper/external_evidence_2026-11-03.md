# External evidence for the two gaps（2026-11-03 搜集）

两个缺口（补偿范围 vs 成本范围；居民不可执行）在我们 24 份文件之外是否也成立。按缺口分，每条标来源和它能证明什么、不能证明什么。反证单列。

## 缺口一：成本是区域的，补偿是地方的

**成本在区域扩散（实证）**

- Yue & Zeng, Georgia Tech, "The Local Economic Effects of Data Center Entry"（2026-03）。县级 DiD，EIA-861M 电价。低扩散县（共享 utility 的县 ≤ 65 个）首次 data center 进入后总电价 +5.1%（显著）；高扩散县电价反而 −5.4%，作者解释为成本沿 utility 服务区扩散到其他县。**这是"成本离开东道县"的直接证据**，但作者自称是 qualified support，样本不平衡。
- Dallas Fed WP 2606（2026-03，10 月修订）。23 个 eGRID 子区域的逐小时调度模型。全国批发价 2025 年 +6.9%，2028 年预计 +12.3%；北弗吉尼亚 +15.0%，ERCOT +12.6%，加州 +$3.70/MWh 虽然本地 data center 很少（来自邻区进口减少）。约一半（$94.5B / $186.7B）是对已有发电机的 inframarginal 转移，由全市场的既有负荷承担。**明确说 market-wide, not just host localities**。零售层面不在范围。
- Wang, Yale, "The Data Center Next Door"（2026-05）。县级面板 + 两区域 DSGE。受管制市场：固定费用在整个 balancing authority 内分摊，东道县 +0.74%/100MW、县外 +0.06%/100MW，负担"relatively symmetric"；去管制市场：congestion 成本集中在东道区。Loudoun 案例：东道县每户 $98.68/年，PJM 其余地区每户 $40.77/年。**给了东道/非东道的数字对比**，可直接进 paper。
- E3 2026（Data Center Coalition 资助）。25/26 容量拍卖涨价约 50% 归因负荷增长，PJM 93% 负荷增长归 data center；容量和区域输电成本按全 PJM 客户分摊。
- Economy League（费城）。$6.3B/$16.4B 容量成本归 data center；"costs reach Greater Philadelphia households even when no data center is built nearby"；明确说未做成本 vs 税收的净比较。

**补偿只给东道地（案例）**

- Hazle Township, PA（NorthPoint / Amazon，Project Hazelnut）。**顺序要改正**：镇监事会 2025-11-14 全票否决 land development plan（200 多居民到场）；2026 年 6 月宣布 zoning 无效、暂停约 180 天；**然后** 6 月开发商才提出 $165M 的 benefits package，含每户 $10,000（约 4,500 户），9 月寄信；居民仍然说不，称"bribe"。Commonwealth Court 上诉待决，镇的新规 2026-12-07 前通过。来源：nearbydatacenters.org 时间线、Propmodo、Times Leader。**这个顺序对缺口二更有利：现金是在信任已经没了之后出的，q 已经低了，面值多大都不够。**
- Harrington, DE（Maguire Hayden）。$1M 草案 CBA 给市政府，24 MW。市议会 2026-08-18 全票否决，现场约 100 人全部反对，报道点名电费担忧。
- Spotlight PA（2026-09）：Lancaster $20M 给市和社区基金；文中指出非正式捐赠不可执行，反贿赂法让"以利益换批准"难以成立。

**什么都没找到**

- 没有找到任何一份 CBA 或类似协议补偿东道辖区以外的 ratepayer。也没有找到州级机制把 data center 的区域电价影响返还给非东道县（有的是让大用户自付接入成本，PA/NJ/DE 2026 年推进，这是前端分摊不是补偿）。

## 缺口二：居民不能执行

- Stephan, "Contracting with Communities", Minn. J. L. & Ineq. 40(2)（2022）。CBA 的第三方执行是三个问题里最不确定的；**没有法院判过居民能否以第三方受益人身份执行 CBA**；Hill District CBA（Pittsburgh）有 "No Third Party Rights" 条款；建议靠起草（定义 community、把条款绑到个人）而不是法律改革。这说明我们 15/24 的发现不是 data center 特有，是 CBA 的一般状况，但 data center 协议把它写得更彻底（Festus "may only be enforced by City and Developer"）。
- FAS（2026）。找到 8 份已执行的 data center CBA，写作时只有 Lancaster 公开；谈判多在 NDA 下进行；Lancaster 把大量实质留给后续提交给市的 plan。PA 州长 2026 年行政令禁止地方政府与 data center 公司签 NDA。**NDA 是 λ 低的另一个来源：居民连文本都看不到。**
- Hazle 案例里 Propmodo 的解释和我们模型一致："a direct payment tends to produce this reaction when trust is already low"；官员投赞成票会被指"vote was bought"，提高了批准的政治成本。

## 反证（必须引）

- arXiv 2606.19777 / EPRI "Have Data Centers Raised Your Electric Bill?"（2026）。州级面板 2015–2024，IV 用 1947 州际公路规划。data center 容量翻倍对应居民电价 −3.5%（AR 95% CI −12.1% 到 −1.4%）；utility 层面有规模经济、无跨类别成本转移证据；邻州外溢估计不显著且 instrument 极弱（F = 0.6）。**结论：历史上 data center 降低了平均电价，但对区域外溢"不能证实也不能证伪"。** 要和 Dallas Fed、Yue & Zeng 并排放：历史平均 vs 2024 年后的 PJM 容量市场是不同对象。
- Rainey Center（行业）：各地税收数字真实，但承认没有净核算。
- 共同点：没有任何一方做过"东道县税收 vs 区域电费"的同口径比较。这正是我们要说的核算范围不重合。

## Frederick 更新（11/3 夜）

Fitzwater 22,933 vs Holtzinger 12,635（首批非正式结果，约 64.5%）。拒绝 $110M 协议并延长 moratorium 的县长在选举中领先。这不能证明 moratorium 是选民要的，但和"拒绝协议是政治负担"的说法相反。

## 对 paper 的含义

1. 缺口一有三篇独立的实证支持成本区域化（Yue & Zeng 县级、Dallas Fed 批发、Wang 东道/非东道对比），一篇反证（EPRI 州级历史平均）。足够写成"证据分歧但方向一致于 PJM 2024 年后"。
2. 补偿只给东道地：我们 0/24 + Hazle 按户发钱 + Harrington。没有找到反例。
3. 缺口二：法学文献确认第三方执行无判例，data center 协议是该一般问题的极端版本；NDA 加一层。
4. 新案例可以进 intro：Hazle（$45M 现金 + $120M，否决，起诉，moratorium）和 Harrington（$1M，全票否决）和 Frederick（$110M，拒绝，起诉，县长领先）形成一个序列：**出价越来越直接，拒绝越来越干脆**。

## 待核

- Hazle 否决日期已核：2025-11-14，全票。
- Harrington 的草案 CBA 文本是否可取得（Spotlight Delaware 提到 summary）。
- Wang 论文后 9,323 字符未读，模型部分不完整。
