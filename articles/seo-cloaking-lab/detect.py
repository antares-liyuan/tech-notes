#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""伪装(cloaking)检测器 —— 防御工具。

原理(公开研究中的 redirection-diff / multi-visitor comparison): 用多种身份访问同一个网址, 比对返回内容,
如果「搜索引擎爬虫」「从搜索点进来的真人」「直接访问」看到的页面明显不同, 就判定存在伪装, 并指出是哪种信号触发的。
这正是搜索引擎和站长用来发现 cloaking 的办法, 把伪装者的分流逻辑反过来对付它。

本工具只做只读的 HTTP GET(每种身份各 1 次), 不改目标任何东西, 不绕过任何防护; 对自有站点或已获授权的目标使用。
对本地靶机: python3 detect.py http://127.0.0.1:8099/     想看 JS 伪装的局限: 再测 .../js
注意: 纯 HTTP 抓取看不到「客户端 JavaScript 伪装」(那需要真浏览器执行脚本并设置 document.referrer, 见 README「局限」)。
"""
import argparse
import difflib
import re
import sys
import urllib.request

# 用来扮演的几种身份: (名字, User-Agent, Referer)
PROFILES = [
    ("搜索引擎爬虫(Baiduspider)", "Mozilla/5.0 (compatible; Baiduspider/2.0; +http://www.baidu.com/search/spider.html)", ""),
    ("搜索引擎爬虫(Googlebot)", "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)", ""),
    ("从搜索点进来的真人", "Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 Chrome/131.0 Mobile Safari/537.36", "https://www.baidu.com/link?url=xxxx"),
    ("直接访问的真人", "Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 Chrome/131.0 Mobile Safari/537.36", ""),
]
_TAG = re.compile(r"<[^>]+>")
_WS = re.compile(r"\s+")


def fetch(url, ua, ref, timeout=20):
    h = {"User-Agent": ua, "Accept-Language": "zh-CN,zh;q=0.9"}
    if ref:
        h["Referer"] = ref
    req = urllib.request.Request(url, headers=h)
    with urllib.request.urlopen(req, timeout=timeout) as r:   # 跟随重定向, 看最终落地内容
        body = r.read().decode("utf-8", "ignore")
        return r.status, r.geturl(), body


def text(body):
    return _WS.sub(" ", _TAG.sub(" ", body)).strip()


def similarity(a, b):
    return difflib.SequenceMatcher(None, a, b).ratio()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--show", action="store_true", help="打印每种身份看到的正文前 200 字")
    ap.add_argument("--threshold", type=float, default=0.9, help="正文相似度低于此值判为不同(默认 0.9)")
    a = ap.parse_args()

    seen = []
    print(f"目标: {a.url}\n")
    for name, ua, ref in PROFILES:
        try:
            status, final, body = fetch(a.url, ua, ref)
        except Exception as e:
            print(f"[{name}] 请求失败: {e}"); seen.append((name, None, None, None)); continue
        t = text(body)
        redirected = final.rstrip("/") != a.url.rstrip("/")
        print(f"[{name}]\n  状态 {status} · 最终网址 {final}{'  ← 发生跳转' if redirected else ''}")
        if a.show:
            print(f"  正文: {t[:200]}")
        seen.append((name, final, t, redirected))

    base = next((s for s in seen if s[2] is not None), None)
    if not base:
        print("\n全部请求失败, 无法判定。"); return
    print("\n—— 比对 ——")
    diffs = []
    ref_name, ref_final, ref_text, _ = base
    for name, final, t, redirected in seen:
        if t is None or name == ref_name:
            continue
        sim = similarity(ref_text, t)
        same_dest = (final or "").rstrip("/") == (ref_final or "").rstrip("/")
        flag = sim < a.threshold or not same_dest
        print(f"  『{name}』 vs 『{ref_name}』: 正文相似度 {sim:.0%}{' · 落地网址不同' if not same_dest else ''}{'   ⚠ 不一致' if flag else '   一致'}")
        if flag:
            diffs.append(name)

    print("\n—— 结论 ——")
    crawler_view = next((s for s in seen if "爬虫" in s[0] and s[2]), None)
    searcher_view = next((s for s in seen if "搜索点进来" in s[0] and s[2]), None)
    if diffs:
        print("⚠ 疑似伪装(cloaking): 不同身份看到的页面明显不同。")
        if crawler_view and searcher_view and similarity(crawler_view[2], searcher_view[2]) < a.threshold:
            print("  典型特征: 『搜索引擎爬虫』与『从搜索点进来的真人』内容不一致")
            print("  → 爬虫被喂关键词页面拿排名, 真人被换成别的内容/跳到别处 —— 这是搜索引擎明令禁止的 cloaking。")
        print(f"  触发身份: {', '.join(diffs)}")
        print("  建议: 对自有站点, 检查是否被植入寄生页/后门; 对他站, 可向搜索引擎举报(各家均有作弊举报入口)。")
        sys.exit(1)
    else:
        print("✓ 未发现明显差异(纯 HTTP 层面)。注意: 看不到客户端 JavaScript 伪装, 必要时用真实浏览器复测(见 README)。")


if __name__ == "__main__":
    main()
