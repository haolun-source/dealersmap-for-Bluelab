# dealersmap-for-Bluelab

台中地區連鎖五金行地圖資料收集專案。

## 線上地圖

點這裡看地圖：**https://haolun-source.github.io/dealersmap-for-Bluelab/**

- 使用 Leaflet + OpenStreetMap（免費，無需 API 金鑰）
- 點地圖上的圖標可看地址、電話、營業時間
- 左上角可勾選要顯示的品牌

## 收錄品牌

| 品牌 | 台中門市數 | 說明 |
|------|-----------|------|
| 振宇五金 | 30 | 台中起家，專業五金連鎖龍頭 |
| 小北百貨 | 22 | 24 小時全年無休 |
| 特力屋 | 7 | 大型量販 + 社區店 |
| Homebox 好博家 | 1 | 居家修繕 DIY |
| **合計** | **60** | |

## 資料格式

資料統一整理在 `data/` 資料夾，欄位如下：

| 欄位 | 說明 |
|------|------|
| 品牌 | 連鎖品牌名稱 |
| 店名 | 門市名稱 |
| 地址 | 門市地址 |
| 電話 | 聯絡電話 |
| 營業時間 | 營業時段 |
| 緯度 / 經度 | 門市座標（地圖用） |
| 資料來源 | 資料抓取來源網址 |

- `data/taichung_hardware_stores.csv`：全部品牌合併總表
- `data/ald_taichung.csv`：振宇五金台中門市
- `data/showba_taichung.csv`：小北百貨台中門市
- `data/trplus_taichung.csv`：特力屋台中門市
- `data/homebox_taichung.csv`：Homebox 台中門市
- `index.html` + `stores.js`：地圖網頁（GitHub Pages 使用）

## 使用方法

```bash
# 安裝套件
pip install -r requirements.txt

# 重新抓取各品牌資料
python scraper/scrape_ald.py
python scraper/scrape_showba.py
python scraper/scrape_trplus.py

# 合併成總表
python scraper/merge_data.py

# 產生地圖網頁資料
python scraper/make_map_data.py
```

## 資料來源

- 振宇五金門市資訊：https://www.ald.com.tw/information/
- 小北百貨門市資訊：https://www.showba.com.tw/store_page
- 特力屋門市據點：https://www.trplus.com.tw/store/locations
- Homebox 好博家：https://www.homebox.com.tw/
