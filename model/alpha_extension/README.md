# Alpha extension：社区信任进入 CBA 模型

在基础模型（县为 principal、开发商为 agent，`model/timeline_and_players_v0.tex`）之上加一个群体信任状态 α_j。一句话：**信任是适应性承诺的价格**，q = α + (1−α)λ 进参与约束 x + qb ≥ H。四轮推导（v0.1–v0.4，2026-10-21 至 10-23）由 GPT Pro 完成，我们负责出题、评估和决定方向。

## 先读什么

1. `teaching_notes.html`：教学版，不含证明。机制、每条结论为什么成立、依赖哪条假设、哪些能用数据检验，三个可拖动面板。
2. `discussion_log_2026-10-23.md`：四轮之间的评估、收回的判断、待导师决定的问题。
3. `research_notes/cba_alpha_extension_v04_2026-10-23.pdf` §2 的 24 条命题表，再按需回看 v0.1–v0.3。

## 文件

| 路径 | 内容 |
|---|---|
| `teaching_notes.html` | 教学文档（中文，含交互面板）。推导不在这里。 |
| `discussion_log_2026-10-23.md` | 讨论与决策记录。 |
| `research_notes/cba_alpha_extension_v0{1,2,3,4}_*.pdf` | 四版研究稿，含命题、证明、数值表。v0.1 12 页，v0.2 24 页，v0.3 23 页，v0.4 44 页。 |
| `prompts/v0{1,2,3,4}_prompt_*.md` | 每轮发出的 prompt。v0.1 是原始想法；v0.2 起带 (a)(b)(c) 工作规则。 |
| `gpt_replies/v0{1,2,3,4}_reply_*.md` | 每轮 GPT 的文字回复（研究稿之外的汇报）。 |

复现代码（v0.2–v0.4 各有一个 zip，Python 标准库）未入库；需要时从原始对话下载。

## 各版做了什么

- **v0.1**：拆开五个对象（engagement、物理信息、trust、support、welfare）；定机制 q = α + (1−α)λ；三个命题：trust 改变 upfront/adaptive 组成（阈值 ρ = c₁/c₀）、λ 先诱发 engagement 再替代、continuation 阈值。
- **v0.2**：沉没 vs contingent 成本并排（contingent 下 q 抵消，但面值 H/q 膨胀）；λ* 的比较静态；审查风险折回合同选择（不动进入门槛，只限规模）。
- **v0.3**：县选目标 T ≥ H，开发商 IR bind，S* = M/c(q) − H；谁的约束 bind 决定节约归属；两组可分成本下剩余集中给高信任组；风险福利下底线 verified、增量 adaptive；p ≠ q 时说服的损害是组成切换，x + λb ≥ H 是下界。
- **v0.4**：shared-b 技术下两组分配（三种情形，由底线是否绑定决定）；24 条命题去重分类；假设审计；可验证性评估（现有文件只能验条款组成和面值；没有信任面板）；Frederick 算术；52,920 点参数扫描和一条三时期路径。

## 状态（2026-10-23）

主线六条命题已定（见 `discussion_log` §7）。完整 paper tex 未写，等导师两个决定：claim 是"设计影响分配"还是"CBA 优于无 CBA"；主文技术用共享还是可分。

## 与 repo 其他部分的关系

- 基础模型：`model/timeline_and_players_v0.tex`、`model/stylized_v0.tex`。alpha extension 不改它们的结构，只在县的问题上加 T 和 q。
- 条款数据：`dataset/clauses_v1.1.csv`。v0.4 §4 的可验证性评估说明哪些预测能用这套编码检验（P1 面值/保障、P2 组成），需要补的字段是成本发生时点（沉没 / 交付付款 / 面值费用）和 fallback 条款强度。
- 之前的 sprint 结论（`sprint_2026-10/`）：没有候选通过筛选的根本原因是协议只记录承诺不记录实际发生。alpha extension 的 p ≠ q 那条正好把这个缺口写进了模型，但也继承了它：实际交付没有数据。
