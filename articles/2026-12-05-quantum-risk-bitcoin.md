# 量子计算离破解比特币还有多远？

历元技术笔记 · 2026 年 12 月 5 日

> **一句话总结**：量子算力已经可以租用，但比特币的实际风险，取决于可用的量子攻击和网络的签名迁移，哪一个先到。

## 量子计算威胁的是签名，不是发行上限

比特币转账并不靠隐藏交易内容来保护资产。节点验证数字签名，以确认花费者有权动用这笔钱。传统的 ECDSA 和 Taproot 使用的 Schnorr 签名都基于 secp256k1 椭圆曲线。如果未来有足够强的容错量子计算机，Shor 算法就有可能从已知公钥推导相应的私钥，使未经授权的花费也能通过旧规则的验签。这与增发比特币或重写整条链是两回事。Google Quantum AI 的论文估算了计算资源，并没有报告实机破解。[1]

公钥什么时候暴露也很重要。某些输出从一开始就公开公钥；另一些输出只公开公钥的哈希，直到花费时才公开公钥。后一种做法缩短了公钥的暴露窗口，但不是把签名换成了后量子算法。[1][2]

## 能租到、能赚钱、能威胁密码，是三个门槛

现在就能租用量子硬件做实验。按 AWS Braket 公布的 IonQ Forte 示例费率，任务费为 0.30 美元，每次电路执行为 0.08 美元。以此费率计算，不开附加服务，单个任务执行 1,000 次的这两项费用合计 80.30 美元。重复运行通常是为了收集同一电路的统计结果，不是解决了 1,000 个问题。整机则更像超算中心设备：欧洲 Euro-Q-Exa 的公开采购总额为 2,500 万欧元，涵盖两套系统，不是单机零售价。[3][4]

IBM 的 Starling 路线图以 2029 年、200 个逻辑量子比特和 1 亿次量子门操作为目标。DARPA 则在评估，到 2033 年能否建成一台计算价值超过成本的量子计算机。本文把 **2030–2035 年** 视为少数工业任务可能跑出经济价值的观察窗口，而不是交付承诺，更不是破解比特币的倒计时。判断密码风险，要看机器实际能以多低的错误率跑完多长的电路，而不只是芯片上有多少量子比特。[1][5]

## 「抗量子」要看保护的是哪一环

后量子签名可以在普通计算机上运行。NIST 的 ML-DSA 和 SLH-DSA 分别依赖格问题和哈希构造，不依赖 Shor 算法所针对的椭圆曲线难题。但一条链换了签名，不等于它的证明、跨链桥和结算也都完成了迁移。[6]

| 公开案例 | 已有的技术设计 | 不能由此推出 |
| --- | --- | --- |
| Quantus Network（QTC） | 白皮书将 ML-DSA 用于原生交易签名。[7] | 原生转账用了后量子签名，不代表交易所托管或跨链资产受到同样的保护。QTC 也并非唯一使用该代码的项目。 |
| Starknet（STRK） | 现有 STARK 证明层以哈希为基础，账户可配置验签规则。[8] | 证明层的设计不会自动替换账户签名，也不意味着对以太坊的结算依赖已经迁移。 |

AI 可以帮助改进量子电路的设计，但电路变短与实机完成攻击之间仍有距离。反过来，换了密码算法，也不会防住钓鱼、密钥泄露和软件实现缺陷。[1][9]

## 为什么还没破解，市场就会先卖？

比特币的 2,100 万枚上限是供给约束，不是价格底线。长期价格取决于市场愿不愿意为稀缺性、自主保管和转移能力付费；短期报价由边际买卖决定。买家撤单时，少量卖盘就可能压低成交价；杠杆仓位被动平仓又可能放大跌势。市值减少，不等于同等金额的资金流出了市场。[10]

量子消息改变的是市场对未来持有风险的估计。如果人们认为攻击可行的时间提前了，或比特币完成迁移的时间推迟了，今天就可能降低愿意支付的价格。目前，BIP-360 提议减少长期公钥暴露，本身并未引入后量子签名；BIP-361 讨论后量子迁移和旧签名逐步退出，两者都是草案。真正迁移还要面对钱包和托管适配，以及长期休眠资产如何处理。这解释了市场为什么可能提前反应，但不能仅凭币价下跌，就认定量子消息是某轮抛售的主因。[1][2][11]

## 结论

比起猜哪一年能破解比特币，更值得跟踪两件事：量子硬件有没有在实际纠错下完成足以改变资源估算的计算；比特币的迁移有没有从草案走到可用的钱包、托管和链上规则。前者决定威胁接近得有多快，后者决定网络能否在威胁到来前完成升级。

## 参考资料

1. [Google Quantum AI 等：椭圆曲线加密货币的量子资源估算](https://arxiv.org/abs/2603.28846)
2. [Bitcoin BIP-360：Pay-to-Merkle-Root](https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki)
3. [AWS：Amazon Braket Pricing](https://aws.amazon.com/braket/pricing/)
4. [EuroHPC JU：Euro-Q-Exa 采购公告](https://www.eurohpc-ju.europa.eu/signature-procurement-contract-eurohpc-quantum-computer-located-germany-2024-10-15_en)
5. [IBM：Starling 路线图](https://www.ibm.com/quantum/blog/path-to-ibm-quantum-starling)；[DARPA：量子基准评估计划](https://www.darpa.mil/research/programs/quantum-benchmarking-initiative)
6. [NIST：后量子密码标准](https://csrc.nist.gov/Projects/Post-Quantum-Cryptography)
7. [Quantus Network：项目白皮书](https://www.quantus.com/whitepaper/)
8. [StarkWare：各网络的后量子部署情况](https://quantum.starkware.co/networks)
9. [Anthropic：用 Claude 改进量子电路设计](https://www.anthropic.com/research/designing-efficient-quantum-circuits)
10. [BIS 工作论文：The Crypto Multiplier](https://www.bis.org/publications/working-paper-1104-crypto-multiplier)
11. [Bitcoin BIP-361：后量子迁移与旧签名退出](https://github.com/bitcoin/bips/blob/master/bip-0361.mediawiki)
