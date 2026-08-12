# -*- coding: utf-8 -*-
"""建立單一檔案的離線地圖網頁（內嵌 Leaflet + 資料）
輸入：data/taichung_hardware_stores.csv, 本地 leaflet.js / leaflet.css
輸出：index.html
"""
import csv
import json
import re

INPUT = "data/taichung_hardware_stores.csv"
OUTPUT = "index.html"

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

    stores_json = json.dumps(rows, ensure_ascii=False)
    leaflet_js = open("C:/Users/HAOLUN~1/AppData/Local/Temp/opencode/leaflet.js", encoding="utf-8").read()
    leaflet_css = open("C:/Users/HAOLUN~1/AppData/Local/Temp/opencode/leaflet.css", encoding="utf-8").read()

    html = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>台中連鎖五金行地圖</title>
  <style>
    html, body {{ margin: 0; height: 100%; font-family: "Microsoft JhengHei", Arial, sans-serif; }}
    #map {{ height: 100vh; width: 100vw; }}
    #filter {{
      position: absolute; top: 10px; left: 10px; z-index: 1000;
      background: #fff; padding: 12px; border-radius: 8px; box-shadow: 0 1px 5px rgba(0,0,0,.3);
      max-height: 80vh; overflow-y: auto; width: 210px;
    }}
    #filter h1 {{ font-size: 16px; margin: 0 0 8px; }}
    #filter label {{ display: block; font-size: 13px; margin: 3px 0; cursor: pointer; }}
    #filter input[type=checkbox] {{ margin-right: 6px; }}
    #count {{ font-size: 12px; color: #666; margin-top: 6px; }}
    .dot {{ display: inline-block; width: 10px; height: 10px; border-radius: 50%; margin-right: 4px; vertical-align: middle; }}
    {leaflet_css}
  </style>
</head>
<body>
  <div id="filter">
    <h1>台中連鎖五金行</h1>
    <div id="brands"></div>
    <div id="count"></div>
  </div>
  <div id="map"></div>
  <script>
{leaflet_js}
  </script>
  <script>
    const STORES = {stores_json};
    const map = L.map('map').setView([24.17, 120.67], 11);
    L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png', {{
      attribution: '&copy; OpenStreetMap contributors'
    }}).addTo(map);

    const brands = [...new Set(STORES.map(s => s.brand))];
    const markers = {{}};

    brands.forEach(brand => {{
      markers[brand] = L.layerGroup();
      STORES.filter(s => s.brand === brand).forEach(s => {{
        const popup = `<strong>${{s.name}}</strong><br>${{s.brand}}<br>${{s.address}}<br>電話：${{s.phone || '無'}}<br>營業：${{s.hours || '無'}}`;
        L.marker([s.lat, s.lng], {{ title: s.name }})
          .bindPopup(popup)
          .addTo(markers[brand]);
      }});
      markers[brand].addTo(map);
    }});

    const brandBox = document.getElementById('brands');
    const countBox = document.getElementById('count');

    brands.forEach(brand => {{
      const store = STORES.find(s => s.brand === brand);
      const label = document.createElement('label');
      label.innerHTML = `<input type="checkbox" checked> <span class="dot" style="background:${{store.color}}"></span>${{brand}} (${{STORES.filter(s => s.brand === brand).length}})`;
      label.querySelector('input').addEventListener('change', function () {{
        if (this.checked) markers[brand].addTo(map);
        else map.removeLayer(markers[brand]);
        updateCount();
      }});
      brandBox.appendChild(label);
    }});

    function updateCount() {{
      let n = 0;
      brands.forEach(b => {{
        if (markers[b]._map) n += markers[b].getLayers().length;
      }});
      countBox.textContent = `目前顯示 ${{n}} 家門市`;
    }}
    updateCount();
  </script>
</body>
</html>
"""
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"已產生單一檔案地圖，共 {len(rows)} 筆門市 -> {OUTPUT}")


if __name__ == "__main__":
    main()
