#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把当天新增的日更文章 URL 推给 IndexNow（Bing / Yandex / api.indexnow.org）
用法：python3 indexnow.py [YYYY-MM-DD]
"""
import json, os, sys
from datetime import date

BASE = os.path.dirname(os.path.abspath(__file__))
KEY = "a7f3c9e21b6d4f8085c1e7d9b2a46f31"
HOST = "yure.nhpwr.com"
ENDPOINTS = ("https://api.indexnow.org/indexnow", "https://www.bing.com/indexnow", "https://yandex.com/indexnow")


def main():
    import urllib.request
    day = sys.argv[1] if len(sys.argv) > 1 else date.today().isoformat()
    items = json.load(open(os.path.join(BASE, "daily_news.json"), encoding="utf-8"))
    slugs = [x["slug"] for x in items if x["day"] == day]
    urls = []
    for s in slugs:
        urls += ["https://%s/news/%s.html" % (HOST, s), "https://%s/en/news/%s.html" % (HOST, s)]
    if not urls:
        print("no new urls for", day)
        return 0
    payload = json.dumps({"host": HOST, "key": KEY,
                          "keyLocation": "https://%s/%s.txt" % (HOST, KEY),
                          "urlList": urls}).encode("utf-8")
    for ep in ENDPOINTS:
        req = urllib.request.Request(ep, data=payload,
                                     headers={"Content-Type": "application/json; charset=utf-8"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                print("IndexNow %s -> %s (%d urls)" % (ep, r.status, len(urls)))
        except Exception as exc:
            print("IndexNow %s -> FAIL %s" % (ep, exc))
    return 0


if __name__ == "__main__":
    sys.exit(main())
