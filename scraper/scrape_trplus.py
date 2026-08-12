# -*- coding: utf-8 -*-
"""從特力屋門市頁提取台中門市：https://www.trplus.com.tw/store/locations
輸出：data/trplus_taichung.csv
"""
import csv
import json
import re
import requests

URL = "https://www.trplus.com.tw/store/locations"
OUTPUT = "data/trplus_taichung.csv"
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}


def fetch_html(url):
    resp = requests.get(url, headers=HEADERS, timeout=60)
    resp.raise_for_status()
    resp.encoding = "utf-8"
    return resp.text


def extract_json(html):
    # 在 HTML 中找內嵌 JSON 物件，內含 "posName" 欄位
    m = re.search(r"(`\{.*?posName.*?\}`)", html, re.S)
    if not m:
        raise RuntimeError("找不到門市資料")
    raw = m.group(1).strip("`")
    data = json.loads(raw)
    # 依實際資料結構取出門市清單
    stores = data.get("data", data)
    if isinstance(stores, dict):
        stores = stores.get("pos", [])
    if isinstance(stores, list):
        return stores
    return data


def main():
    html = fetch_html(URL)
    data = extract_json(html)
    rows = []
    for s in data:
        address = s.get("posAddress", "")
        if "台中" not in address and "臺中" not in address:
            continue
        name = s.get("posName", "")
        phone = s.get("posPhone", "")
        open_time = " / ".join(s.get("posOpenTime", []))
        rows.append({
            "品牌": "特力屋",
            "店名": name,
            "地址": address,
            "電話": phone,
            "營業時間": open_time,
            "緯度": s.get("latitude", ""),
            "經度": s.get("longitude", ""),
            "資料來源": URL,
        })
    rows.sort(key=lambda r: r["地址"])
    with open(OUTPUT, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "品牌", "店名", "地址", "電話", "營業時間", "緯度", "經度", "資料來源"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"成功抓取 {len(rows)} 家台中特力屋門市 -> {OUTPUT}")


if __name__ == "__main__":
    main()
