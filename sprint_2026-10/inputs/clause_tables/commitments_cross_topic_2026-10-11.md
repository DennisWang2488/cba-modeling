# 跨议题承诺总表：噪声、用水、树木、就业（2026-10-11）

行级合并表：`notes/commitments_cross_topic_2026-10-11.csv`（166 行）。来源是三张对照原文核实过的表：

- `notes/noise_clause_table_2026-10-11.*`（33 行）
- `notes/water_trees_clause_table_2026-10-11.*`（89 行）
- `notes/jobs_clause_table_2026-10-11.*`（44 行）

## 方法

- 三张表的列统一为同一套：议题、项目、承诺类别、条款类型、参照方式、数量、受保护或受益对象、核实方式、运行期内是否重复核实、补救、担保、对公共一方的限制、原文引用、数据集条款编号。
- 噪声表的列名不同，按下面的方式映射：`standard_type` 的 absolute → fixed，background_tied → baseline_relative；`detection_mode` 的 scheduled → scheduled_test，complaint → complaint_or_request。
- 核实方式另加一个粗分组 `verification_group`：
  - scheduled_or_inspection：定期检测、定期报告、独立审计或检查；
  - permit_approval_only：只在审批许可时看一次；
  - self_certification：企业自我认证；
  - complaint_or_request：投诉或申请触发；
  - none：没有核实；
  - unclear：不清楚。
- Pima 土地出售协议的行，项目编号改为 `pima_acquisition`，与数据集一致。
- **项目级汇总只用核心行**：承诺类别为 harm_limiting（限制伤害）或 benefit_delivery（兑现收益），并去掉定义、成本分担、条例引用和"其他"类行。
- **一个项目算"运行期内重复核实"，只要它有任何一条核心行编码为 yes。** 这个规则比各分表的口径宽。例如就业分表按"每个项目一条主要承诺"计为 3 个，这里是 5 个。

## 项目级汇总

| 议题 | 项目数 | 运行期内重复核实：是 | 否 | 不清楚 |
|---|---|---|---|---|
| 噪声 | 8 | 2（frye、stlouis） | 4（lancaster、loudoun、wallingford、deforest） | 2（frederick、port_washington） |
| 用水 | 9 | 4（deforest、frye、hermantown、stlouis） | 5 | 0 |
| 树木 | 9 | 1（loudoun，5 年监测） | 7 | 1（stlouis） |
| 就业 | 12 | 5（cedar_google、cedar_qts_full、elpaso、pima_acquisition、desoto） | 6 | 1（warrenton） |

噪声和用水中的"是"，大多来自协议引用的地方法规或许可条件，而不是协议本身。就业中的"是"，多数是企业自我认证，而且有期限：例如 pima_acquisition 只持续 2 年。

### 噪声

| 项目 | 核心行 | 参照方式 | 核实方式 | 重复核实 |
|---|---|---|---|---|
| lancaster | 8 | 挂背景 4、定性 3 | 无 4、检测 3、投诉 1（两年一次） | 否 |
| loudoun_crossmill | 6 | 固定 5（55 dB(A)） | 检测 5 | 否 |
| wallingford | 3 | 不清楚（"设计目标"无数值） | 检测 2 | 否（只在扩建后重测） |
| deforest | 2 | 定性 | 检测 1、投诉 1 | 否 |
| frye | 2 | 挂背景（移动基线） | 检测 2 | 是（市法规） |
| stlouis | 3 | 条例、定性 | 第三方年度报告 | 是 |
| frederick | 1 | 固定（55 dBA） | 不清楚（附件不在 sources/） | 不清楚 |
| port_washington | 1 | 定性 | 无 | 不清楚（适用性不明） |

### 用水

| 项目 | 核心行 | 参照方式 | 核实方式 | 重复核实 |
|---|---|---|---|---|
| deforest | 10 | 混合 | 审批 3、无 3、检测 2、投诉 1 | 是 |
| loudoun_crossmill | 6 | 指定技术、条例 | 审批 6 | 否 |
| lancaster | 5 | 定性、固定 1（20,000 gpd） | 无 5 | 否 |
| stlouis | 5 | 混合 | 审批 2、不清楚 2、检测 1 | 是 |
| festus | 3 | 定性、固定 | 无 2、检测 1 | 否 |
| hermantown | 3 | 条例、定性 | 检测、审批、无各 1 | 是 |
| frye | 2 | 指定技术（禁止蒸发冷却） | 审批 1、检测 1 | 是 |
| pima_blue | 2 | 指定技术、条例 | 无、审批 | 否 |
| frederick | 1 | 固定（0.3 MGD，提案被否决） | 无 | 否 |

### 树木

| 项目 | 核心行 | 参照方式 | 核实方式 | 重复核实 |
|---|---|---|---|---|
| loudoun_crossmill | 11 | 固定、比例、条例等 | 审批 6、检测 3 | 是（5 年年度监测） |
| lancaster | 6 | 定性 4 | 审批 5 | 否 |
| dekalb_vector | 2 | 条例、定性 | 审批 | 否 |
| frederick | 2 | 固定 | 审批、无 | 否 |
| port_washington | 2 | 强度、条例 | 不清楚 | 否（适用性不明） |
| deforest、festus、wallingford | 各 1 | 定性 | 审批或无 | 否 |
| stlouis | 1 | 强度 | 不清楚 | 不清楚 |

### 就业

| 项目 | 核心行 | 参照方式 | 核实方式 | 重复核实 | 补救如何随缺口变化 |
|---|---|---|---|---|---|
| pima_acquisition | 4 | 固定（75 FTE、$75,000） | 自我认证 | 是（2 年，半年一次） | 按比例：每缺一人 $12,500，有上限；另有回购权 |
| cedar_qts_full | 4 | 固定（每期 15 FTE） | 自我认证 | 是（每年） | 全有或全无：差 1 人等于差全部，失去当年补助与返还 |
| cedar_google | 5 | 固定、条例 | 自我认证 | 是（每年） | 全有或全无 |
| elpaso | 6 | 固定 | 报告、自我认证 | 是 | 按比例并带断崖：41–49 人每缺 1 人减 8 个百分点，≤40 人归零 |
| stlouis | 5 | 固定、条例 | 不清楚 | 否 | 按比例：每缺 1 人 $2,000 |
| warrenton | 2 | 固定（$100,000 工资） | 不清楚 | 不清楚 | 不清楚（公式在债券文件中） |
| desoto | 2 | 定性 | 申请、报告 | 是 | 无专门补救 |
| lancaster | 4 | 比例（只有计划，没有数字） | 无 | 否 | 无专门补救 |
| deforest、frederick、pima_blue | 各 1 | 定性或固定 | 无 | 否 | 无专门补救 |
| stlouis_ord | 4 | 条例 | 报告 | 否 | 2017 年 TIF 协议，早于数据中心，属边缘样本 |

## 跨议题的共同发现

1. **运行期内的持续核实很少。** 在 38 个"议题 × 项目"组合中，只有 12 个有任何形式的重复核实。即便有，也多半来自外部法规，或是企业自我认证，或只持续几年。
2. **最常见的核实是"审批时看一次"或"不核实"。** 用水和树木尤其如此：承诺写进 site plan，审批通过之后就没有后续检查。
3. **可量化的承诺很少。** 噪声有数值限值的只有 Loudoun 和 Frederick；用水的硬上限只有 Lancaster 和 Frederick，而且都没有计量；树木多为定性要求；就业的数字目标最多。
4. **补救方式在就业议题上分化最明显。** 有按比例的（Pima、St. Louis），有全有或全无的（两份 Cedar Rapids 协议），也有按比例但带断崖的（El Paso）。没有任何条款追回已经发放的优惠。唯一带追溯性的是 Wallingford 的税款追回，而且它只追到违约通知日。
5. **对公共一方的限制在各议题都出现。** 例如：缺水时项目优先于居民（DeSoto）；县方减少配额即算县方违约（Frederick，提案被否决）；冻结签约时的标准（Festus）；之后的暂停令不适用于本项目（DeKalb）；分区修改不适用（Lancaster）；只有开发商可以委托更新基线（Frye）。
6. **有约束力的承诺常常不在 CBA 里。** Pima 的就业承诺在土地出售协议中，Cedar QTS 的在完整重述协议中。只读 CBA 会低估承诺，也会读错补救方式。

## 注意事项

- 样本小，而且很多不是终稿：Lancaster 是草案，Frederick 是被否决的提案，DeForest 是撤回的草案，Wallingford 和 Frye 是未签署副本。这些数据只能用作研究动机和情景来源，不能做统计推断。
- 多处实际限值写在 `sources/` 之外的地方法规或附件中：Frye、St. Louis、Festus、DeForest 的地方法规，Frederick 的 Bill 25-05（Exhibit J）。
- Cedar QTS 的 OCR 会丢行，受影响的条款已逐条标注。
- 数据集已在 codebook v1.4 中把"计划经审批"类条款统一编为 `plan_approval`（51 行），对应本表的 `permit_approval_only`。
