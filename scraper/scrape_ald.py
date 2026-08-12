# -*- coding: utf-8 -*-
"""抓取振宇五金門市資料：https://www.ald.com.tw/information/
輸出：data/ald_taichung.csv (只保留台中市的門市)
"""
import csv
import re
import requests
from bs4 import BeautifulSoup

URL = "https://www.ald.com.tw/information/"
OUTPUT = "data/ald_taichung.csv"
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

# 台中市行政區列表，用來判斷門市是否在台中
TAICHUNG_DISTRICTS = [
    "中區", "東區", "南區", "西區", "北區", "西屯", "南屯", "北屯",
    "豐原", "東勢", "大甲", "清水", "沙鹿", "梧棲", "后里", "神岡",
    "潭子", "大雅", "新社", "石岡", "外埔", "大安", "烏日", "大肚",
    "龍井", "霧峰", "太平", "大里", "和平",
]


def fetch_html(url):
    resp = requests.get(url, headers=HEADERS, timeout=30)
    resp.raise_for_status()
    resp.encoding = "utf-8"
    return resp.text


def parse_tables(html):
    soup = BeautifulSoup(html, "html.parser")
    rows = []
    for table in soup.find_all("table"):
        for tr in table.find_all("tr"):
            cells = [td.get_text(strip=True) for td in tr.find_all(["td", "th"])]
            if cells:
                rows.append(cells)
    return rows


def is_taichung(address):
    return any(d in address for d in TAICHUNG_DISTRICTS)


def main():
    html = fetch_html(URL)
    rows = parse_tables(html)
    stores = []
    for row in rows:
        if len(row) < 2:
            continue
        name, address = row[0], row[1]
        if "台中" not in address:
            continue
        phone = row[2] if len(row) > 2 else ""
        business_hours = row[4] if len(row) > 4 else ""
        stores.append({
            "品牌": "振宇五金",
            "店名": name,
            "地址": address,
            "電話": phone,
            "營業時間": business_hours,
            "資料來源": URL,
        })
    stores.sort(key=lambda s: s["地址"])
    with open(OUTPUT, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "品牌", "店名", "地址", "電話", "營業時間", "資料來源"])
        writer.writeheader()
        writer.writerows(stores)
    print(f"成功抓取 {len(stores)} 家台中振宇五金門市 -> {OUTPUT}")


if __name__ == "__main__":
    main()
