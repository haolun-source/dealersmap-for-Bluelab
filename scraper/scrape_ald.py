# -*- coding: utf-8 -*-
"""抓取振宇五金門市資料（含經緯度座標）：https://www.ald.com.tw/information/
輸出：data/ald_taichung.csv
"""
import csv
import json
import requests

API = "https://www.ald.com.tw/wp-admin/admin-ajax.php"
OUTPUT = "data/ald_taichung.csv"
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)", "Referer": "https://www.ald.com.tw/information/"}

# 台中市行政區列表，用來判斷門市是否在台中
TAICHUNG_DISTRICTS = [
    "中區", "東區", "南區", "西區", "北區", "西屯", "南屯", "北屯",
    "豐原", "東勢", "大甲", "清水", "沙鹿", "梧棲", "后里", "神岡",
    "潭子", "大雅", "新社", "石岡", "外埔", "大安", "烏日", "大肚",
    "龍井", "霧峰", "太平", "大里", "和平",
]


# 用多個中心點抓取，避免半徑限制漏掉門市
CENTER_POINTS = [
    (24.0, 121.0, 1000),
    (24.25, 120.5, 2000),
]


def fetch_stores():
    merged = {}
    for lat, lng, radius in CENTER_POINTS:
        resp = requests.post(API, data={
            "action": "get_stores",
            "lat": lat,
            "lng": lng,
            "radius": radius,
        }, headers=HEADERS, timeout=60)
        resp.raise_for_status()
        data = json.loads(resp.text)
        for k, v in data.items():
            merged.setdefault(v.get("gu", k), v)
    return merged


def is_taichung(address):
    return any(d in address for d in TAICHUNG_DISTRICTS)


def main():
    data = fetch_stores()
    stores = []
    for item in data.values():
        address = item.get("st", "")
        if "台中" not in address and "臺中" not in address:
            continue
        # 店名：清除 HTML 標籤後去掉「line@」尾綴
        import re as _re
        name = _re.sub(r"<[^>]+>", "", item.get("na", "")).replace("line@", "").strip()
        phone = item.get("te", "").strip()
        stores.append({
            "品牌": "振宇五金",
            "店名": name,
            "地址": address.strip(),
            "電話": phone,
            "營業時間": "07:30~22:00",
            "緯度": item.get("lat", ""),
            "經度": item.get("lng", ""),
            "資料來源": "https://www.ald.com.tw/information/",
        })
    stores.sort(key=lambda s: s["地址"])
    with open(OUTPUT, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "品牌", "店名", "地址", "電話", "營業時間", "緯度", "經度", "資料來源"])
        writer.writeheader()
        writer.writerows(stores)
    print(f"成功抓取 {len(stores)} 家台中振宇五金門市 -> {OUTPUT}")


if __name__ == "__main__":
    main()
