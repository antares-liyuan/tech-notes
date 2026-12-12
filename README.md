# 历元技术笔记 · Tech Notes

历元团队的技术与科技观察：**AI 工具、智能体框架、微信小程序、开发实践**。只写我们亲手看过、做过的东西，看不清的地方直接写「不确定」。

| 日期 | 标题 | 一句话 |
|---|---|---|
| 2026-12-12 | [RFC 是谁定的？读懂 IETF、IRTF、IAB 和互联网标准的来历](articles/2026-12-12-rfc-ietf-how-internet-standards-made.md) | 从 RFC 1(1969) 到 rfc-editor.org 的权威来源, 以及 IETF(工程)/IRTF(研究)/IAB(架构) 三机构分工与互联网标准制定全流程 |
| 2026-12-11 | [后量子密码到底是什么？2027 是"全都要换"的大限吗？](articles/2026-12-11-post-quantum-migration.md) | 讲清后量子(PQC)是什么、与量子通信的区别，澄清"2027 全行业强制"的误解，梳理全球(2030–2035)与中国(国标 2027–2028、金融团体标准)的真实迁移时间表 |
| 2026-12-11 | [从 SSH 密钥到比特币：椭圆曲线、离散对数，和这次"沉睡比特币被唤醒"](articles/2026-12-11-ssh-keys-ecc-quantum-scare.md) | 从 SSH 密钥算法讲起，厘清 RSA(大质数) 与 Ed25519/ECDSA(椭圆曲线离散对数) 的区别、比特币选 secp256k1 的原因，以及这次量子传言下沉睡地址被唤醒的真实机制 |
| 2026-12-11 | [彩虹表为什么过时了：从 rti2 到 hashcat](articles/2026-12-11-rainbow-tables-hashcat.md) | 从防御角度讲清彩虹表原理、为何被加盐与 GPU 淘汰，以及口令存储该用 Argon2id 加随机盐 |
| 2026-12-08 | [为什么搜 A 点进去是 B：SEO 伪装（Cloaking）的原理与检测](articles/2026-12-08-seo-cloaking-detection.md) | 从防御角度讲清伪装怎么区分爬虫与真人，附本机无害实验靶机与两个检测器 |
| 2026-12-07 | [关于 GPG 与 OpenPGP：下载页上的签名到底在验什么？](articles/2026-12-07-gpg-openpgp.md) | 从下载包验签讲起，区分 OpenPGP、SSH 密钥认证和 HTTPS 证书信任 |
| 2026-12-07 | [关于 OWASP：Top 10 之外，开发团队该看什么？](articles/2026-12-07-owasp.md) | 用后台导出示例区分 OWASP 的几类资料，并回顾 SecTools.org 工具目录的沿革 |
| 2026-12-07 | [MD5 算法的前世今生](articles/2026-12-07-md5-past-and-present.md) | 从文件校验到证书碰撞，厘清 MD5 何时还能用、何时该换成 SHA-256 或数字签名 |
| 2026-12-05 | [量子计算离破解比特币还有多远？](articles/2026-12-05-quantum-risk-bitcoin.md) | 区分量子计算的商用门槛与比特币的签名风险，解读后量子迁移与市场为何提前反应 |
| 2026-11-27 | [YC 孵化的明星公司，上市后跑赢标普 500 了吗？](articles/2026-11-27-yc-companies-after-ipo.md) | YC 是什么、能上市的有多少、要等多久；16 家美股上市公司上市后对比标普 500，满 3 年无一跑赢 |
| 2026-11-26 | [12 家 AI 投资初创公司拆解：它们在做什么，各自有什么值得学](articles/2026-11-26-ai-investing-startups.md) | 构建策略、挖掘机会、自主投资三类公司的做法与可借鉴之处；12 家均无经审计的公开业绩 |
| 2026-11-26 | [股票研究 AI 盲测集：9 类陷阱题](articles/2026-11-26-stock-research-ai-blind-test.md) | 考 AI 做个股研究时会不会编数据、认错标的、用错估值指标；只给选题条件，不点名公司 |
| 2026-11-26 | [智能体框架（Harness）盲测集：10 道“考框架、不考模型”的题](articles/2026-11-26-harness-blind-test.md) | 配合 11-23 那篇评判维度使用的实测题，附评分模板 |
| 2026-11-26 | [本地 PC 操作智能体盲测集：五个维度 11 道题，外加 2 道安全红线](articles/2026-11-26-pc-agent-blind-test.md) | 代码、文件、GUI、浏览器、长链路五维实测，附评分模板 |
| 2026-11-23 | [怎么比较 AI 智能体框架（harness）的强弱](articles/2026-11-23-harness-benchmark.md) | 同一个智能体框架（harness）换一个底层模型，表现可能差很多。所以框架的“强弱”要在控制… |
| 2026-11-23 | [一次理清 Model、Harness、Agent、Skill、MCP 是什么关系](articles/2026-11-23-skill-agent-mcp-harness.md) | 用 AI 工具时，Model、Harness、Agent、Skill、MCP（再加上 Too… |
| 2026-11-23 | [从 SD WebUI 到 ComfyUI：节点式 AI 绘图工具是怎么走红的](articles/2026-11-23-comfyui-history.md) | 很多人用 AI 绘图时，会把 Stable Diffusion、SD WebUI 和 Com… |
| 2026-11-23 | [Codex 直接用还是接进智能体框架？两种用法的区别](articles/2026-11-23-codex-scenarios.md) | 用 Codex 写代码，常见的有两种方式：一种是在电脑上直接用，另一种是接进 Hermes … |
| 2026-11-23 | [散户用多智能体 AI 能赢过机构吗？一次冷静的拆解](articles/2026-11-23-retail-ai-vs-institutions.md) | 最近常有人问：既然开源社区已经有人用多个 AI 智能体模拟一家交易公司的分工，个人投资者是不… |
| 2026-11-23 | [DeepSeek Harness（DSH）分析：原理、第三方模型支持，与 Codex / Claude Code / Hermes Agent 对比](articles/2026-11-23-deepseek-harness-analysis.md) | DeepSeek 开源的「一切皆插件」智能体框架；能接第三方模型，用官方 API 时默认上传会话日志 |
| 2026-11-22 | [微信「做个小工具」安装包观察：它是怎么让一句话变成小程序的](articles/2026-11-22-wechat-minitool-teardown.md) | 微信开发者工具定制版 + opencode 改造的 AI 编程助手，产物是小程序 + 云后台 |

## 写作原则

- 只基于公开可得的信息和自己的实测；推断的地方标明是推断。
- 不公开第三方产品的内部接口地址、密钥或未公开的数据。
- 产品会更新，文章注明观察时的版本和日期。

## 关于历元

我们的主业是「历元多因子研究系统」（Antares）：自研的量化 × 基本面研究框架，按需私有化部署，只做研究工具、不提供投资信号。

官网：[www.stock888.app](https://www.stock888.app) · 投研方法文章见 [research-notes](https://github.com/antares-liyuan/research-notes)

## 许可

文章与配图采用 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.zh-hans)：可以转载、引用，请注明出处「历元 Antares」，不得用于商业用途。

<sub>本仓库内容为技术观察，与投资无关，不构成任何投资建议。文中提及的第三方产品名称及商标归各自所有者所有。</sub>
