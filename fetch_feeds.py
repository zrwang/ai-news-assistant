#!/usr/bin/env python3
"""专属AI资讯助手 · RSS 抓取器
输出清洗后的 JSON 条目到 stdout: [{source,title,link,date,desc}, ...]
用法: python3 fetch_feeds.py [--overseas]
"""
import re, html, json, sys, urllib.request, xml.etree.ElementTree as ET

DOMESTIC = {
    "量子位": "https://www.qbitai.com/feed",
    "InfoQ":  "https://www.infoq.cn/feed",
    "36氪":   "https://36kr.com/feed",
    "少数派": "https://sspai.com/feed",
}
# 进阶对比用（网络稳定时）——仅 XML 源，JSON API 另行处理
OVERSEAS = {
    "TheVerge AI":   "https://www.theverge.com/rss/ai-artificial-intelligence/index.xml",
    "TechCrunch AI": "https://techcrunch.com/category/artificial-intelligence/feed/",
    "MIT TR AI":     "https://www.technologyreview.com/topic/artificial-intelligence/feed/",
}
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")

def fetch(url, tries=3, timeout=25):
    last = None
    for _ in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception as e:
            last = e
    raise last

def strip(s):
    if not s:
        return ""
    s = re.sub(r'<!\[CDATA\[(.*?)\]\]>', r'\1', s, flags=re.S)
    s = re.sub(r'<[^>]+>', '', s)
    return re.sub(r'\s+', ' ', html.unescape(s)).strip()

def textof(item, *tags):
    for t in tags:
        e = item.find(t)
        if e is not None and (e.text or len(list(e))):
            return e.text or ''.join(e.itertext())
    return ""

def parse_rss(src, data, limit=15):
    out = []
    try:
        root = ET.fromstring(data)
    except Exception:
        return out
    items = root.findall(".//item") or root.findall(".//{http://www.w3.org/2005/Atom}entry")
    for it in items[:limit]:
        title = strip(textof(it, "title", "{http://www.w3.org/2005/Atom}title"))
        link = textof(it, "link").strip()
        if not link:
            le = it.find("{http://www.w3.org/2005/Atom}link")
            link = le.get("href") if le is not None else ""
        date = strip(textof(it, "pubDate", "{http://purl.org/dc/elements/1.1/}date", "published"))
        desc = strip(textof(it, "description", "{http://purl.org/dc/elements/1.1/}description",
                             "content", "summary"))[:300]
        if title and link:
            out.append({"source": src, "title": title, "link": link.strip(),
                        "date": date, "desc": desc})
    return out

def main():
    feeds = dict(DOMESTIC)
    if "--overseas" in sys.argv:
        feeds.update(OVERSEAS)
    items, seen = [], set()
    for src, url in feeds.items():
        try:
            data = fetch(url)
        except Exception as e:
            sys.stderr.write(f"[warn] {src} fetch failed: {e}\n")
            continue
        for it in parse_rss(src, data):
            if it["link"] in seen:
                continue
            seen.add(it["link"])
            items.append(it)
    json.dump(items, sys.stdout, ensure_ascii=False)

if __name__ == "__main__":
    main()
