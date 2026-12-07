# MD5 算法的前世今生

*历元技术笔记*

> MD5 还能帮你发现文件传坏了，但它已经不能在有人可能动手脚时，充当文件可信的证据。

老下载站常在安装包旁边放一串 32 个字符的十六进制摘要，前面写着 `MD5`。下载完在本地算一遍，对得上就放心些。今天换成 64 个字符的 `SHA-256` 摘要，动作几乎没变：还是算摘要，还是对清单。真正变了的是，这串字符能给我们多少理由相信眼前的文件。

## 1992 年：把长文件变成短摘要

1992 年 4 月，Ronald Rivest 在 RFC 1321 中发表了 MD5（Message-Digest Algorithm 5）。它接替了更快、但设计上不够保守的 MD4。RFC 提到的用途之一是数字签名：不必直接处理一大份消息，而是先算出短摘要，再交给签名机制。[1]

MD5 会先填充输入，再按 512 位分块处理，把中间状态从一块传到下一块，最后输出 128 位摘要，通常写成 32 个十六进制字符。[1] 这不是加密。加密通常需要能解回原文；摘要只留下一段固定长度的结果，无论原文件是几个字节还是几个 GB，都不能靠这段摘要还原原文件。

用 GNU `md5sum` 做个小实验：[2]

```sh
printf 'abc'   | md5sum  # 900150983cd24fb0d6963f7d28e17f72
printf 'abc\n' | md5sum  # 0bee89b07a248e27c83fc3d5951213c1
```

两次输入只差一个换行，摘要却完全不同。这也是它作为校验工具好用的地方：你不用逐字节拿两份文件对照，只要手里有一份可信的预期摘要，就能发现许多复制、下载或存储错误。

## 2004 年：不同的内容，可以有相同的摘要

输入可以任意长，摘要的长度却固定，所以不同输入得到同一个摘要，理论上不可避免。这叫**碰撞**。对要求抗碰撞的哈希来说，目标不是「永远没有碰撞」，而是让找到一对碰撞所需的计算量大到不切实际。[1][3]

2004 年，王小云、冯登国、来学嘉和于红波公开了 MD5 的碰撞结果。[4] 这并不意味着拿来任意一份已经发布的安装包，就能轻易改出一个同摘要的版本。前者允许研究者同时构造两份输入；后者把其中一份事先固定了，是另一个问题，叫**第二原像**。[3]

不过，对数字签名来说，能事先构造两份输入就已经危险。2008 年 12 月，研究团队展示了一个后果：在当时仍用 MD5 签发证书的条件下，他们利用碰撞做出一张不该被信任、却能通过信任链验证的中间 CA 证书。这不再只是两串字节恰好同摘要的实验；证书系统真的可能把对一份内容的信任，错给另一份内容。[5]

2011 年的 RFC 6151 更新了 MD5 的安全说明：凡是需要抗碰撞的用途，例如数字签名，都不应再用 MD5；如果目的只是查意外错误，情形不同。[3]

## 今天还用不用 MD5？

整理老档案时，如果当年只留了 `.md5` 清单，照样可以用它核对文件有没有明显损坏。给新项目做文件清单，我会直接用 SHA-256：标准明确，通用工具也能直接计算和复核，不必为了兼容一个旧清单格式给新系统留下包袱。[2][6]

但换成 SHA-256，只解决了摘要算法本身的问题。假如下载站上一个文件和旁边的校验清单能被一起替换，重新计算仍然可能得到「通过」。发布方可以给清单做数字签名，下载方用事先确认过的公钥验签，再用清单逐项核对文件。摘要负责核对字节，签名负责把清单和发布者关联起来。[7]

还有一个容易混淆的场景：**存密码不是校验文件**。MD5 算得快，普通 SHA-256 也算得快；在密码库泄露后，这反而方便离线试猜。新系统应使用带盐、专门为密码存储设计的算法，例如 Argon2id，而不是把 `MD5(password)` 换成 `SHA256(password)` 就算升级。[8]

回到那个下载页面：校验通过，说明文件与**你拿来比较的摘要**相符。至于这个摘要从哪来、能不能信，是另一件事。MD5 的历史把这两件事分得很清楚。

## 参考资料

1. [RFC 1321：The MD5 Message-Digest Algorithm](https://www.rfc-editor.org/rfc/rfc1321.html)，1992。
2. [GNU Coreutils 手册：Summarizing files](https://www.gnu.org/software/coreutils/manual/coreutils.pdf#page=56)。
3. [RFC 6151：Updated Security Considerations for the MD5 Message-Digest and the HMAC-MD5 Algorithms](https://www.rfc-editor.org/rfc/rfc6151.html)，2011。
4. [Wang、Feng、Lai、Yu：Collisions for Hash Functions MD4, MD5, HAVAL-128 and RIPEMD](https://eprint.iacr.org/2004/199)，2004。
5. [CWI：MD5 Considered Harmful Today — Creating a Rogue CA Certificate](https://ir.cwi.nl/pub/13874)，2008。
6. [NIST FIPS 180-4：Secure Hash Standard](https://csrc.nist.gov/pubs/fips/180-4/upd1/final)。
7. [GnuPG：Integrity Check](https://gnupg.org/download/integrity_check.html)。
8. [RFC 9106：Argon2 Memory-Hard Function for Password Hashing and Proof-of-Work Applications](https://www.rfc-editor.org/rfc/rfc9106.pdf)，2021。
