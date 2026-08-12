# -*- coding: utf-8 -*-
"""抓取小北百貨台中門市資料：https://www.showba.com.tw/store_page?city=11
輸出：data/showba_taichung.csv
"""
import csv
import json
import re
import requests

URL = "https://www.showba.com.tw/store_page?city=11"
OUTPUT = "data/showba_taichung.csv"
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}


def fetch_html(url):
    resp = requests.get(url, headers=HEADERS, timeout=60)
    resp.raise_for_status()
    resp.encoding = "utf-8"
    return resp.text


def extract_stores(html):
    match = re.search(r"storeList = (\[.*?\]);", html, re.S)
    if not match:
        raise RuntimeError("找不到 storeList 資料")
    return json.loads(match.group(1))


def main():
    html = fetch_html(URL)
    stores = extract_stores(html)
    rows = []
    for s in stores:
        rows.append({
            "品牌": "小北百貨",
            "店名": s.get("name", ""),
            "地址": s.get("address", ""),
            "電話": s.get("phone", ""),
            "營業時間": s.get("openTime", ""),
            "緯度": s.get("lat", ""),
            "經度": s.get("lng", ""),
            "資料來源": URL,
        })
    rows.sort(key=lambda r: r["地址"])
    with open(OUTPUT, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "品牌", "店名", "地址", "電話", "營業時間", "緯度", "經度", "資料來源"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"成功抓取 {len(rows)} 家台中市小北百貨門市 -> {OUTPUT}")


if __name__ == "__main__":
    main()
