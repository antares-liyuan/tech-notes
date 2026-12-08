#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""客户端 JavaScript 伪装检测器 —— 补齐 detect.py 看不到的那一类。

detect.py 只做纯 HTTP 抓取, 看不到「服务器永远返回正常页面、由页面脚本在浏览器里改内容/跳转」这种客户端伪装。
这里用真实浏览器(Playwright/Chromium)分别以「有搜索引擎来源页」和「无来源页」打开同一网址, 执行完脚本后比对渲染出的可见文本。
这正是现代搜索引擎爬虫的做法: 像浏览器一样跑脚本, 从而识破客户端伪装。

只读访问, 不改目标; 对自有或已授权目标使用。
用法(本机已装 playwright chromium):
  ~/.venvs/video/bin/python detect_js.py http://127.0.0.1:8099/js
"""
import argparse
import difflib
import re
import sys

CHROME = "/home/antares/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome"
SEARCH_REF = "https://www.baidu.com/link?url=xxxx"
_WS = re.compile(r"\s+")


def visible_text(page):
    return _WS.sub(" ", page.inner_text("body")).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--threshold", type=float, default=0.9)
    a = ap.parse_args()
    from playwright.sync_api import sync_playwright
    out = {}
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        for label, ref in (("从搜索点进来", SEARCH_REF), ("直接访问", "")):
            ctx = b.new_context(extra_http_headers={"Referer": ref} if ref else {})
            pg = ctx.new_page()
            if ref:                                   # 让页面脚本能读到 document.referrer
                pg.set_extra_http_headers({"Referer": ref})
            pg.goto(a.url, wait_until="networkidle")
            pg.wait_for_timeout(300)
            out[label] = visible_text(pg)
            ctx.close()
        b.close()
    print(f"目标(真实浏览器渲染后): {a.url}\n")
    for k, v in out.items():
        print(f"[{k}] {v[:160]}\n")
    sim = difflib.SequenceMatcher(None, out["从搜索点进来"], out["直接访问"]).ratio()
    print(f"—— 渲染后正文相似度 {sim:.0%} ——")
    if sim < a.threshold:
        print("⚠ 疑似客户端 JavaScript 伪装: 带搜索来源页打开后, 脚本把内容换掉了。纯 HTTP 抓取发现不了, 只有执行脚本才看得见。")
        sys.exit(1)
    print("✓ 渲染后无明显差异。")


if __name__ == "__main__":
    main()
