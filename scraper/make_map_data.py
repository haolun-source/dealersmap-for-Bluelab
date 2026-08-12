# -*- coding: utf-8 -*-
"""把合併後的 CSV 轉成網頁用 JSON 檔
輸入：data/taichung_hardware_stores.csv
輸出：web/stores.js
"""
import csv
import json
import re

INPUT = "data/taichung_hardware_stores.csv"
OUTPUT = "web/stores.js"

# 品牌對應顏色
COLORS = {
    "振宇五金": "#e11d48",
    "小北百貨": "#2563eb",
    "特力屋": "#16a34a",
    "Homebox好博家": "#d97706",
}


def main():
    rows = []
    with open(INPUT, encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            lat, lng = r.get("緯度", ""), r.get("經度", "")
            if not lat or not lng:
                continue
            rows.append({
                "brand": r["品牌"],
                "name": r["店名"],
                "address": r["地址"],
                "phone": r["電話"],
                "hours": r["營業時間"],
                "lat": float(lat),
                "lng": float(lng),
                "color": COLORS.get(r["品牌"], "#64748b"),
            })
    js = "const STORES = " + json.dumps(rows, ensure_ascii=False, indent=1) + ";"
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(js)
    print(f"已產生 {len(rows)} 筆地圖資料 -> {OUTPUT}")


if __name__ == "__main__":
    main()
