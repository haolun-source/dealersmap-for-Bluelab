# -*- coding: utf-8 -*-
"""合併各品牌台中門市資料成單一 CSV 檔案
輸入：data/*_taichung.csv
輸出：data/taichung_hardware_stores.csv
"""
import csv
import glob

FILES = [
    "data/ald_taichung.csv",
    "data/showba_taichung.csv",
    "data/trplus_taichung.csv",
    "data/homebox_taichung.csv",
]
OUTPUT = "data/taichung_hardware_stores.csv"
FIELDNAMES = ["品牌", "店名", "地址", "電話", "營業時間", "緯度", "經度", "資料來源"]


def main():
    rows = []
    for path in FILES:
        with open(path, encoding="utf-8-sig") as f:
            for row in csv.DictReader(f):
                rows.append({k: row.get(k, "") for k in FIELDNAMES})
    rows.sort(key=lambda r: (r["品牌"], r["地址"]))
    with open(OUTPUT, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(rows)
    print(f"合併完成，共 {len(rows)} 家門市 -> {OUTPUT}")


if __name__ == "__main__":
    main()
