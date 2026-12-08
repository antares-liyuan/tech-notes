# 为什么搜 A 点进去是 B：SEO 伪装（Cloaking）的原理与检测

*历元技术笔记*

> 同一个网址，服务器可以根据来访者是搜索引擎爬虫还是真人，返回完全不同的内容。这类手法叫 Cloaking（伪装），有二十多年历史，学术界早有系统研究。本文从**防御**角度，用一个只在本机运行、只返回无害内容的实验，讲清它怎么区分访客、以及怎么检测它。配套代码见文末仓库。

在搜索引擎里搜关键词 A，点开排在前面的几条，落地页却是跟 A 毫无关系的内容——广告、另一个关键词，甚至跳到别的站。这不是你看错了，而是对方在做 **Cloaking（伪装）**：给搜索引擎的爬虫看围绕 A 精心写的正经页面以换取排名，给真人看另一套内容。[1][2]

这是一类典型的黑帽 SEO，所有主流搜索引擎都明令禁止，发现后会降权甚至清除收录。本文不教怎么做伪装，而是讲**它靠什么区分访客、以及作为站长或研究者怎么把它检测出来**——因为检测用的正是把伪装者的分流逻辑反过来对付它。[1]

## 一次请求里，网站能看到什么

每次打开网页，浏览器（或爬虫）都会向服务器发一个 HTTP 请求，请求头里带着几行「自我介绍」。伪装靠的就是其中三样，再加访客 IP：

| 信息 | 含义 | 举例 |
|---|---|---|
| **User-Agent** | 「我是谁」：浏览器/系统，或爬虫名字 | 真人 `… Chrome/131 Mobile …`；百度爬虫 `… Baiduspider/2.0 …` |
| **Referer** | 「我从哪个页面点来的」 | 从百度点进来带 `https://www.baidu.com/…`；直接输网址则**没有这一项** |
| **IP 地址** | 访客网络地址 | 搜索引擎爬虫有固定 IP 段，可反查 `*.baidu.com`、`*.googlebot.com` |

据此，文献把伪装分成几类：**User-Agent 伪装、Referer 伪装、IP 伪装、JavaScript 伪装**，以及它们的组合。[1][2][3]

## 它怎么区分三种访客

逻辑很简单，核心就是三个分支：

```python
if 请求头 User-Agent 含已知爬虫名:   # 且 IP 反查确属搜索引擎
    返回「关键词 A」的正经页面        # 给爬虫拿排名
elif 请求头 Referer 来自搜索引擎域名:
    返回「关键词 B」或跳到别处        # 真人从搜索点进来 → 换内容
else:
    返回「关键词 A」的正经页面        # 直接访问也给正经页, 站长自查时看不出异常
```

最后一个分支是关键：**只对「从搜索点进来的真人」下手**，直接输网址访问时一切正常。所以站长自己在地址栏输入网址检查，往往发现不了问题。

还有一种**客户端 JavaScript 伪装**：服务器永远返回正常页面，由页面里的脚本在浏览器里读 `document.referrer`，发现是从搜索引擎来的再改内容或跳转。早期爬虫不执行脚本，就永远看不到这次替换。

## 一个只在本机跑的无害实验

为了把上面的机制看清楚、并验证检测方法，我写了一个实验靶机。**它只监听 127.0.0.1，三个分支返回的都是明确标注的无害占位页面，不跳转任何外部站点**——它演示的是「看人下菜」的判断逻辑，不是能部署去害人的跳转器。

`labserver.py`（核心片段）：

```python
CRAWLER_UA = re.compile(r"baiduspider|googlebot|bingbot|sogou web spider|360spider|bytespider", re.I)
SEARCH_REFERER = re.compile(r"https?://([^/]+\.)?(baidu|google|bing|sogou|so|360)\.(com|cn)/", re.I)

def do_GET(self):
    ua  = self.headers.get("User-Agent", "")
    ref = self.headers.get("Referer", "")
    if self.path.startswith("/js"):              # 客户端 JS 伪装演示
        body = JS_PAGE
    elif CRAWLER_UA.search(ua):                  # ① 爬虫 → 关键词 A 正经页
        body = VIEW_CRAWLER
    elif SEARCH_REFERER.search(ref):             # ② 搜索点击 → 换成 B
        body = VIEW_SEARCH
    else:                                        # ③ 直接访问 → 也给正经页
        body = VIEW_DIRECT
    self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8")
    self.end_headers(); self.wfile.write(body)
```

## 检测：把分流逻辑反过来对付它

学术上叫 **redirection-diff / multi-visitor comparison**：用多种身份各抓一次同一个网址，比对返回内容，不一致就判伪装。[2][4] `detect.py` 扮演四种身份——伪装成 Baiduspider、伪装成 Googlebot、模拟「从百度点进来」（带搜索 Referer）、模拟直接访问——去掉 HTML 标签后两两比相似度：

```python
PROFILES = [
    ("爬虫(Baiduspider)", "Mozilla/5.0 (compatible; Baiduspider/2.0; +http://www.baidu.com/search/spider.html)", ""),
    ("爬虫(Googlebot)",   "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)", ""),
    ("从搜索点进来",       "Mozilla/5.0 (Linux; Android 14) … Mobile Safari/537.36", "https://www.baidu.com/link?url=xxxx"),
    ("直接访问",           "Mozilla/5.0 (Linux; Android 14) … Mobile Safari/537.36", ""),
]
# 对每种身份 fetch 一次 → 取可见正文 → difflib 比相似度, 低于阈值即判「不一致」
```

对着靶机跑，结果一目了然：

```
『从搜索点进来』 vs 『爬虫(Baiduspider)』: 正文相似度 53%   ⚠ 不一致
『直接访问』     vs 『爬虫(Baiduspider)』: 正文相似度 55%   ⚠ 不一致
⚠ 疑似伪装(cloaking): 爬虫被喂关键词页面拿排名, 真人被换成别的内容/跳到别处。
```

**纯 HTTP 抓取有个盲区**：客户端 JavaScript 伪装。服务器返回的 HTML 一模一样，差异只在脚本执行后出现。所以 `detect_js.py` 用真实浏览器（Playwright/Chromium），分别以「带搜索 Referer」和「不带」打开同一页，比对**渲染后**的可见文本——这正是现代搜索引擎爬虫的做法：像浏览器一样跑脚本，从而识破客户端伪装。

```
纯 HTTP：  python3 detect.py http://127.0.0.1:8099/js      → 看不出异常
真实浏览器：python3 detect_js.py http://127.0.0.1:8099/js   → 渲染后相似度 53%, 抓到脚本在换内容
```

## 不写代码，怎么自己判断可疑链接

- **换个方式打开**：从搜索结果点进去 vs 直接在地址栏输入同一网址，内容不一样 → 基本就是伪装。
- **对比快照**：搜索引擎快照显示关键词 A，实际页面不是 → 有问题。
- **看落地域名**：最终跳到和原站毫无关系的赌博/色情/贷款站 → 典型黑帽 SEO。

## 防御方视角

- **站长（防自己站被利用）**：高权重老站常被入侵后植入「寄生页」，借原站权重冲关键词排名，用户点进去被跳走。定期用上面的检测器扫自己的站；发现异常查后门、清理被注入的目录、补漏洞。
- **搜索引擎**：现代爬虫会用非官方 IP 抽查、像浏览器一样执行脚本、结合用户举报来识破伪装并降权。[2][5]
- **正当使用 UA/Referer 的边界**：按设备返回不同布局、按来路做访问统计，都是正常的。**区别只在于：是否向搜索引擎隐瞒了真人看到的真实内容。**

## 局限

- 基于 UA/Referer 的检测对 **IP 伪装**无效——对方只认搜索引擎 IP 段时，扮演爬虫也会被当成普通访客；要破需从搜索引擎实际 IP 段发起抽查。[3]
- 爬虫标识可伪造，严肃的检测应配合 IP 反查（百度、谷歌均公开了反查域名的方法）。
- 真实伪装站还会做频次控制（同一 IP 只跳一次）、时间窗、地域判断等，本实验是最小演示。

## 配套代码

完整实验（靶机 + 两个检测器 + 说明）见本仓库 [`articles/seo-cloaking-lab/`](seo-cloaking-lab/)。只用于本机或自有/已授权环境，遵守当地法律与各平台规则。

## 参考

1. Wikipedia, [Cloaking](https://en.wikipedia.org/wiki/Cloaking)。
2. B. Wu, B. D. Davison, 及 Wang & Ma, *Detecting Stealth Web Pages That Use Click-Through Cloaking*, Microsoft Research, TR-2006-178：[PDF](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/tr-2006-178.pdf)。
3. R. Wang 等, *Cloaker Catcher: A Client-based Cloaking Detection System*, arXiv:1710.01387：[arXiv](https://arxiv.org/abs/1710.01387) · [PDF](https://arxiv.org/pdf/1710.01387)。
4. L. Invernizzi 等（Google / UCSD），关于 search 与 ads cloaking 的大规模检测研究，IEEE S&P / CCS：[Google Research PDF](https://research.google.com/pubs/archive/45365.pdf) · [UCSD CSE PDF](https://cseweb.ucsd.edu/~dywang/pubs/ccs298-wang.pdf)。
5. iPullRank, [Quick Tip: How to Diagnose Cloaking](https://ipullrank.com/quick-tip-how-to-diagnose-cloaking)。

---

<sub>本文仅供安全研究与教育，从防御角度讨论检测方法；用伪装手段欺骗搜索引擎违反各平台规则并可能违法。文中实验只在本机运行、只返回无害内容。内容采用 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.zh-hans)，转载请注明出处「历元 Antares」。</sub>
