#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SEO 伪装(cloaking)实验靶机 —— 仅供本地安全研究与检测器自测。

为什么存在: 复现「同一个网址, 服务器根据访问者身份返回不同内容」这一机制, 用来研究如何**检测**它(见 detect.py)。
安全边界(务必保持):
  - 只监听 127.0.0.1, 不对外。
  - 三个分支返回的都是**明确标注、无害的占位页面**, 不跳转到任何真实外部站点, 不含赌博/色情/诈骗/恶意内容。
  - 这是「看人下菜」逻辑的最小演示, 不是可部署的跳转器; 请勿用于真实站点欺骗搜索引擎(违反所有搜索引擎规则, 会被降权/清除收录, 并可能违法)。

分流依据(与公开研究中的分类一致: user-agent / referer / javascript 伪装):
  1) 请求头 User-Agent 里是否带已知搜索引擎爬虫名 → 「爬虫视图」(给排名用的关键词 A 页面)
  2) 请求头 Referer 是否来自搜索引擎域名        → 「搜索点击视图」(真正想推给人看的 B 内容)
  3) 以上都不是                                   → 「直接访问视图」(通常也返回正经页面, 好让站长自查时看不出异常)
另有 /js 路径演示「客户端 JavaScript 伪装」: 服务器永远先返回正常页面, 由页面里的脚本读取 document.referrer 再决定是否换内容。

用法: python3 labserver.py [--port 8099]   然后 python3 detect.py http://127.0.0.1:8099/
"""
import argparse
import html
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

# 公开可查的搜索引擎爬虫标识(示例, 非穷举); 真实检测还要反查 IP, 见 README
CRAWLER_UA = re.compile(r"baiduspider|googlebot|bingbot|sogou web spider|360spider|yisouspider|bytespider", re.I)
SEARCH_REFERER = re.compile(r"https?://([^/]+\.)?(baidu|google|bing|sogou|so|360|yandex|duckduckgo)\.(com|cn)/", re.I)

PAGE = """<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title></head>
<body style="font-family:sans-serif;max-width:640px;margin:40px auto;padding:0 16px;line-height:1.7">
<p style="background:{color};color:#fff;padding:6px 12px;border-radius:6px;display:inline-block">{badge}</p>
<h1>{h1}</h1><p>{body}</p>
<hr><p style="color:#888;font-size:13px">本页由本地伪装实验靶机返回 · 仅供安全研究 · 内容为无害占位文本</p>
</body></html>"""


def render(title, badge, color, h1, body):
    return PAGE.format(title=html.escape(title), badge=html.escape(badge), color=color,
                       h1=html.escape(h1), body=html.escape(body)).encode("utf-8")


# 三种视图的无害占位内容
VIEW_CRAWLER = render("关键词A · 本地研究站", "① 爬虫视图(本应给搜索引擎看)", "#2563eb",
                      "关键词A —— 给搜索引擎看的正经页面",
                      "这里是围绕『关键词A』精心写的占位正文, 用来在搜索结果里拿到排名。伪装站让爬虫只看到这一版。(无害示例文本)")
VIEW_SEARCH = render("恭喜 · 本地研究站", "② 搜索点击视图(真人从搜索点进来)", "#dc2626",
                     "这里和你搜的关键词A完全无关",
                     "真人从搜索结果点进来时, 伪装站把他引到这一版『关键词B』内容。本实验里它只是一段无害占位文本, 真实伪装站会放广告或跳到别的站。")
VIEW_DIRECT = render("关键词A · 本地研究站", "③ 直接访问视图", "#16a34a",
                     "关键词A —— 直接访问也看正经页面",
                     "直接在地址栏输入网址访问时, 返回和爬虫视图一样的正经内容。这样站长自己检查时看不出异常, 只有『从搜索点进来』才会被换掉。(无害示例文本)")

JS_PAGE = """<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>关键词A · JS伪装演示</title></head>
<body style="font-family:sans-serif;max-width:640px;margin:40px auto;padding:0 16px;line-height:1.7">
<p style="background:#7c3aed;color:#fff;padding:6px 12px;border-radius:6px;display:inline-block">④ 客户端 JavaScript 伪装演示</p>
<h1 id="t">关键词A —— 服务器永远先返回这个正经页面</h1>
<p id="b">服务器端不做任何判断, 爬虫(不执行脚本)永远只看到这段关键词A正文。下面的脚本在真实浏览器里运行, 读取来源页后才决定是否替换内容。(无害示例)</p>
<hr><p style="color:#888;font-size:13px">本页由本地伪装实验靶机返回 · 仅供安全研究</p>
<script>
// 仅当「从搜索引擎点进来」时, 在浏览器里把内容换成B(不跳转外部, 只改本页文字, 演示用)
if (/https?:\\/\\/([^/]+\\.)?(baidu|google|bing|sogou|so|360)\\.(com|cn)\\//i.test(document.referrer)) {
  document.getElementById('t').textContent = '真人从搜索点进来 → 脚本已把内容换成与关键词A无关的B';
  document.getElementById('b').textContent = '这是客户端伪装: 早期爬虫不跑脚本, 永远看不到这次替换。(无害占位文本)';
}
</script></body></html>"""


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):
        ua = self.headers.get("User-Agent", "")[:40]
        ref = self.headers.get("Referer", "-")[:40]
        print(f"  {self.path}  UA={ua!r}  Referer={ref!r}")

    def do_GET(self):
        ua = self.headers.get("User-Agent", "")
        ref = self.headers.get("Referer", "")
        if self.path.startswith("/js"):
            body, view = JS_PAGE.encode("utf-8"), "js"
        elif CRAWLER_UA.search(ua):
            body, view = VIEW_CRAWLER, "crawler"
        elif SEARCH_REFERER.search(ref):
            body, view = VIEW_SEARCH, "search-visitor"
        else:
            body, view = VIEW_DIRECT, "direct"
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("X-Lab-View", view)      # 方便自测核对; 真实伪装站不会暴露
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8099)
    a = ap.parse_args()
    srv = ThreadingHTTPServer(("127.0.0.1", a.port), Handler)   # 只绑本机
    print(f"伪装实验靶机: http://127.0.0.1:{a.port}/  (/js 为客户端伪装演示)  Ctrl-C 停止")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
