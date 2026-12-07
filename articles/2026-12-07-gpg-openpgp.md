# 关于 GPG 与 OpenPGP：下载页上的签名到底在验什么？

*历元技术笔记*

> SHA-256 能核对文件是否与清单一致；OpenPGP 签名能核对清单是否由你信任的发布密钥签署。

1999 年 9 月 7 日，Werner Koch 发布 GnuPG 1.0。他在公告里提醒读者检查签名或 MD5 校验值，还直接附上了 MD5。二十多年后，下载页上的 MD5 多半换成了 SHA-256，但旁边的 `.sig` 还在。这两样东西放在一起，不是因为其中一个过时了，而是因为它们回答不同的问题。[1][2]

## PGP、OpenPGP 和 GPG 不是三个算法

PGP（Pretty Good Privacy）最初是软件。后来，其消息交换格式经 IETF 标准化，形成 OpenPGP。1998 年的 RFC 2440、2007 年的 RFC 4880，以及 2024 年 7 月发布的 RFC 9580，串起了标准的演进。OpenPGP 规定签名、加密消息和密钥等数据如何表示和交换；GnuPG（GNU Privacy Guard）是实现 OpenPGP 的软件套件，`gpg` 是其中处理 OpenPGP 的命令。它们的区别，类似文件格式规范和读写该格式的工具。[3][4]

标准更新不等于所有工具当天就互通。如果要给长期归档选格式，或和另一套工具交换加密文件，最好用双方的实际版本试一次加密、解密和验签，不要只看软件介绍里有没有写「支持 OpenPGP」。[3]

## 有了 SHA-256，为什么还要签名？

假设一个项目发布 `release.tar.gz`、`SHA256SUMS` 和 `SHA256SUMS.sig`。哈希清单能帮你发现下载缺块、磁盘读取出错，或者拿错了版本。可如果有人能同时换掉下载包和同一页面的哈希清单，就可以为换过的包重算摘要。此时，校验照样可能通过。[2][3]

分离签名 `SHA256SUMS.sig` 保护的是清单。验证时，先用可信的发布公钥确认清单的签名，再按清单校验下载包。这样，即使有人能改下载页面，没有发布私钥也不能为换过的清单生成能通过验证的签名。反过来说，有效签名不保证包里没有漏洞，也不保证下载到的是最新版本：他们签过的旧包仍可能验签通过。[2][3]

## `Good signature` 之后，还要看什么？

关键是公钥的**完整指纹**。首次拿到发布公钥时，应从独立或事先可信的渠道确认指纹，例如此前已经核实过的项目公告或组织维护的密钥清单。不要把同一个不可信下载页面上的公钥、指纹和签名当成三份独立证据。如果只核对 `Good signature`，最多知道「签名和某把公钥匹配」，还不知道那是不是你要找的发布者。[2][5]

以 GNU 工具为例，假设可信公钥已导入，`RELEASE_FPR` 已设为你核实过的完整指纹；在下载目录中执行：[2][5]

```sh
gpg --assert-signer "$RELEASE_FPR" --verify SHA256SUMS.sig SHA256SUMS &&
  sha256sum --check SHA256SUMS
```

`--assert-signer` 要求 GnuPG 版本支持该选项，它把「签名有效」和「签名来自预期密钥」放到同一个检查里。`&&` 则保证验签失败时不继续跑清单校验。对于长期自动运行的任务，还要有密钥轮换办法，并单独检查允许的版本，不能让一个「签名正确但版本过旧」的包悄悄过关。[3][5]

## 签名和加密，方向相反

签名时，发布者用自己的私钥签，读者用发布者的公钥验；文件内容依旧可读。加密时，发送方通常用随机会话密钥加密内容，再用接收方的公钥保护会话密钥；接收方用私钥解开它。能解密不代表知道是谁发的，需要确认发件人时还得验签。[3]

给公开下载包，通常想解决的是发布来源，用签名；给指定接收人发私密文件，想解决的是保密，用加密。两者都需要认清密钥是谁的，否则命令跑得再顺，也只是在和一把来历不明的钥匙打交道。

## Linux 登录用的 SSH 密钥，和 OpenPGP 是一回事吗？

在 Linux 上用 OpenSSH 登录时，用户私钥通常留在客户端，比如 `~/.ssh/id_ed25519`；对应的公钥可以登记在服务器目标账号的 `~/.ssh/authorized_keys`。登录时，客户端用私钥对包含本次会话标识的认证数据签名，服务器检查签名是否正确、这把公钥是否获准登录该账号。如果服务器只要求公钥认证，就不必输入服务器账号密码；本地私钥仍可能有口令保护。私钥不会发给服务器，也不用来加密整条连接。[6][7]

SSH 还要做一次反方向的确认：客户端验证服务器的**主机密钥**，普通 OpenSSH 部署常用 `known_hosts` 记录已知主机。`authorized_keys` 回答「谁可以登录我」，`known_hosts` 回答「我连的是哪台主机」。首次连接时看到的主机指纹，最好与从可信渠道拿到的指纹核对，而不是看到提示就接受。[6]

SSH 和 OpenPGP 都能使用 Ed25519 等公钥算法，但算法相同，不代表密钥文件、签名格式和信任规则通用。两者确实能接起来：GnuPG 可以用 `gpg --export-ssh-key` 把合适的认证子密钥的公钥导出为 OpenSSH 格式，再由 `gpg-agent` 通过 SSH agent 接口代做签名。服务器照旧按 SSH 规则验证，既不需要安装 GnuPG，也不因为这把密钥在 OpenPGP 里有身份信息就自动给它登录权限。普通 SSH 登录不需要 OpenPGP；日常也没必要把登录和发布签名共用一把私钥，以免一次泄露波及两边。[3][5][8]

## HTTPS 证书怎么签发，自签又差在哪？

以 Let’s Encrypt 的域名验证证书为例，申请方生成网站密钥对，把公钥和要申请的域名放进证书签名请求（CSR），并用网站私钥签署请求；私钥不用交给 CA。CA 核验域名控制权，例如通过 HTTP 或 DNS 挑战，再签发绑定该域名和公钥的 X.509 证书。这证明的是申请方在验证时能控制域名，不是给网站的经营者或内容背书。[9][14]

浏览器访问网站时，会检查证书能否沿签名链追溯到客户端信任的根、是否在有效期内，以及证书的名称是否匹配访问的域名（通常看 SAN，即主题备用名称）。在常见的 TLS 1.3 证书认证里，服务器还用网站私钥为本次握手签名，证明自己不是只复制了一份公开的证书。CA 签证书和网站签握手，是两次不同的签名。[10][11][12]

**自签站点证书**用网站自己的私钥给自己签，没有外部 CA 为这个绑定作证。它可以用于加密连接，但如果客户端没有通过可信渠道预先信任这份证书，普通浏览器不会默认认可它，不能靠忽略告警来解决。**私有 CA** 则是另一种做法：组织把自己的根证书通过受控渠道分发给客户端，由内部 CA 为站点签发叶证书。公开 Web 的根证书也常是自签的；它被认可，是因为已作为信任锚进入客户端的信任库，不是因为它给自己签过名。[10][13]

回到下载页：HTTPS 验的是这次连接的服务端身份，OpenPGP 验的是这份发布清单由哪把密钥签过。一份文件下载后被转存、镜像或离线分发，仍可以用原来的 OpenPGP 签名核对，不必依赖当初那条 HTTPS 连接。[3][11][12]

## 参考资料

1. [Werner Koch：GnuPG 1.0 发布公告](https://lists.gnupg.org/pipermail/gnupg-announce/1999q3/000037.html)，1999。
2. [GnuPG：Integrity Check](https://gnupg.org/download/integrity_check.html)。
3. [IETF RFC 9580：OpenPGP](https://www.rfc-editor.org/rfc/rfc9580.html)，2024。
4. [GNU Privacy Guard 项目主页](https://gnupg.org/)。
5. [GnuPG 2.4 手册：gpg、`--verify` 与 `--assert-signer`](https://gnupg.org/documentation/manuals/gnupg24/gpg.1.html)。
6. [OpenBSD 手册：ssh(1)，认证与主机验证](https://man.openbsd.org/ssh.1)。
7. [IETF RFC 4252：The Secure Shell (SSH) Authentication Protocol，§7](https://www.rfc-editor.org/rfc/rfc4252.html#section-7)。
8. [GnuPG 手册：gpg-agent 与 SSH 支持](https://www.gnupg.org/documentation/manuals/gnupg26/gpg-agent.1.html)。
9. [Let’s Encrypt：How It Works](https://letsencrypt.org/how-it-works/)。
10. [IETF RFC 5280：X.509 PKI Certificate and CRL Profile，§6](https://www.rfc-editor.org/rfc/rfc5280.html#section-6)。
11. [IETF RFC 9525：Service Identity in TLS](https://www.rfc-editor.org/rfc/rfc9525.html)。
12. [IETF RFC 8446：TLS 1.3，CertificateVerify](https://www.rfc-editor.org/rfc/rfc8446.html#section-4.4.3)。
13. [IETF RFC 9925：Unsigned X.509 Certificates，§1 对自签用途的说明](https://www.rfc-editor.org/rfc/rfc9925.html#section-1)。
14. [Let’s Encrypt：验证方式](https://letsencrypt.org/zh-cn/docs/challenge-types/)。
