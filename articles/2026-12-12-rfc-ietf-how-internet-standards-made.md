# RFC 是谁定的？读懂 IETF、IRTF、IAB 和互联网标准的来历

*历元技术笔记*

> 你查任何协议——TCP、DNS、HTTP、TLS、Ed25519——最终都会落到一篇「RFC」。那么 RFC 是谁写的、凭什么算数？本文把 RFC 的来历、rfc-editor.org 的权威从何而来，以及背后三个机构 IETF / IRTF / IAB 的分工讲清楚。科普向。

## 一、RFC 是什么，为什么叫「征求意见」

**RFC = Request for Comments（意见征求稿）**，是互联网的"标准文本库"。你今天能上网，靠的就是一篇篇 RFC 定义的协议。

- **第一篇**：RFC 1《Host Software》，Steve Crocker 写于 **1969 年 4 月 7 日**，当时 ARPANET（互联网前身）刚起步，作者们还是研究生。
- **名字刻意谦逊**：Crocker 不想让文档显得像自上而下的"命令"，怕吓退讨论，于是用"征求意见"的口吻鼓励任何人参与。这个"开放、协作、不端架子"的基因延续至今。

一个重要澄清：**不是所有 RFC 都是"标准"**。RFC 分很多类别——
- **Standards Track**（标准轨：Proposed Standard → Internet Standard）——这才是正经标准；
- **BCP**（最佳当前实践）、**Informational**（信息性）、**Experimental**（实验性）、**Historic**（已废弃）；
- 甚至有**愚人节玩笑**（如 RFC 1149《用信鸽传 IP 包》）。

所以引用时要看**类别和状态**（是否被 obsoleted、处于哪个标准级别），不能只看"它是 RFC"。

## 二、rfc-editor.org 的权威从何而来

它的权威**不是自封的**，来自四层：

1. **背后是开放共识流程**。标准类 RFC 主要出自 IETF，要走：Internet-Draft 草案 → 工作组 → IETF Last Call（全网公示）→ IESG 审批 → 发布。信条是 **"rough consensus and running code"（粗略共识 + 能跑的代码）**——先有能工作的实现，再成标准。
2. **它定义的东西就是互联网本身**。全球设备都在实现这些协议，不实现就无法互通。这是**事实权威**。
3. **连"标准怎么定"本身都是一篇 RFC**（RFC 2026 / BCP 9）——规则自洽、公开、可引用。
4. **永久、不可变、可引用**。RFC 一旦发布**永不修改**（只用勘误 errata，或由新 RFC "更新/废止"），编号永久有效。

> RFC Editor 早年近乎由 Jon Postel 一人主持（挂靠 USC/ISI，约 1969–1998，他同时管 IANA）；2009 年改成「制作 + 发布 + 系列主编」分工的模式；2022 年 RFC 9280 确立第 3 版模型（RSWG/RSAB/RSCE），用社区治理取代单一主编。

## 三、三个机构：工程、研究、架构

| 机构 | 全称 | 角色 | 类比 |
|---|---|---|---|
| **IETF** | Internet Engineering Task Force | 制定互联网**标准** | 工程部 / 标准制定 |
| **IRTF** | Internet Research Task Force | **长期预研**，还不到标准化的课题 | 研究院 / 预研 |
| **IAB** | Internet Architecture Board | **架构监督 + 治理** | 架构委员会 / 董事会 |

### IETF —— 把成熟技术做成标准
- 绝大多数标准类 RFC 出自这里（TCP/IP、HTTP、TLS、DNS、BGP…）。
- 按主题分成**工作组（WG）**，WG 归类到**领域（Area）**，每个 Area 由**领域主管（AD）**负责。
- 日常由 **IESG（工程指导组）** 运转（各 AD + IETF 主席），**负责审批标准**。
- **完全开放、无会员制**——订邮件列表、来开会就能参与。1986 年成立，每年 3 次大会。

### IRTF —— 面向未来的研究
- 研究**还不成熟、不急着标准化**的方向，产出研究性（非标准）RFC。
- 按主题分成**研究组（RG）**，由 **IRSG（研究指导组）** 管理。
- 典型如 **CFRG（密码论坛研究组）**：**Ed25519/Curve25519 就是经 CFRG 规范、出成 RFC 8032 的**；后量子的很多讨论也在这类研究组里先行。常见路径是"研究 → 成熟 → 交 IETF 做成标准"。

### IAB —— 架构监督与治理
- 不直接写标准，做高层架构把关与长期方向，具体：**监管 RFC 系列 / RFC Editor**、**任命 IRTF 主席**、**确认 IESG 成员**、**处理申诉**、**对外联络**其他标准组织（W3C、ISO、3GPP 等）。
- 历史上是最资深的机构（早年叫 Internet Activities Board）。

## 四、它们怎么拼在一起

```
     Internet Society(ISOC) / 行政法务资金走 IETF LLC(IASA 2.0, 2018起)
                        │
       ┌────────────────┼─────────────────┐
     IAB              IESG              IRSG
 (架构监督·管RFC出版) (管IETF·批标准)  (管IRTF·研究)
     │                   │                 │
 监管 RFC Editor      IETF 工作组(WG)   IRTF 研究组(RG, 如CFRG)
 任命IRTF主席/确认IESG     │                 │
                      标准类RFC          研究类RFC
```

还有两个配套角色：
- **NomCom（提名委员会）**：从社区随机抽选，遴选 IESG/IAB 成员，避免小圈子自我任命。
- **IANA**（由 ICANN 运营）：管号码/参数登记（端口号、协议号等），与标准制定分开但配套。

## 五、把链路走一遍

**IRTF 研究（还没定型）→ 成熟后交 IETF 工作组做成标准 → IESG 审批 → RFC Editor 出版（受 IAB 监督）**。整条链开放、靠共识、可追溯到一篇篇 RFC。

举几个你天天在用的例子：
- **Ed25519**：IRTF/CFRG → **RFC 8032**（SSH 用法 RFC 8709）
- **TLS 1.3**：IETF 工作组 → IESG → **RFC 8446**
- **HTTP/1.1→/3**：IETF → RFC 9110/9114
- **后量子迁移**：正处在"IRTF 研究 + IETF 工作组草案"并行推进阶段

## 一句话总结

**RFC 是互联网的标准文本库；IETF 做工程（定标准）、IRTF 做研究（预研）、IAB 管架构与治理（含监督 RFC 出版）。** 权威来自开放共识流程、全球实现的事实标准地位、以及不可变可引用的制度——但"是 RFC"不等于"是标准"，要看类别与状态。要查任何协议的一手定义，源头就是 rfc-editor.org 与 datatracker.ietf.org。

---

### 参考

[1] RFC 1《Host Software》（1969）；RFC 2026 / BCP 9《The Internet Standards Process》。

[2] RFC 9280《RFC Editor Model (Version 3)》（2022）。

[3] IETF / IRTF / IAB 官方站点与章程（ietf.org、irtf.org、iab.org）。

[4] RFC 8032（EdDSA/Ed25519）、RFC 8709（SSH 用 Ed25519）、RFC 8446（TLS 1.3）——均经上述流程产出。

*本文为公开资料的科普整理，机构职能与流程以各机构官方章程与现行 RFC 为准。*
