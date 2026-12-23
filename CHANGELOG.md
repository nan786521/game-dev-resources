# 變更紀錄

## 0.6.0（2026-12-23）

- 新增素材挑選頁 `pick.html`：看縮圖挑素材、試聽音效、預覽特效動畫，按一個鈕複製成可貼給 AI Studio 的文字（只含選到的檔案與用法提醒）
- 挑選頁內含給學生的使用說明：操作步驟、各類素材特性、遇到問題時可以對 AI 說的話、名詞小辭典
- 三個範例題目：點擊打怪、撲克牌比大小、地城尋寶
- 每個素材包補上給學生看的中文名稱與說明、給 AI 的用法提醒、分組中文名
- 建置腳本多產生 `assets.json` 供挑選頁讀取
- 新增挑選頁的 QR code 圖 `pick-qr.png`

## 0.5.0（2026-12-23）

- 新增八個 CC0 素材包，素材總數由 396 增為 2903 個檔案
  - 音效：Kenney Interface Sounds（100 個）、Kenney RPG Sounds（51 個），由 ogg 轉成 mp3 讓各瀏覽器都能播
  - 圖示：7Soul 的 496 張 RPG 道具與技能圖示、Kenney Game Icons（介面符號，黑白各 105 個）
  - 怪物與地城：Dungeon Crawl Stone Soup 怪物圖 1070 張、Kenney Tiny Dungeon 132 張
  - 撲克牌與桌遊：Kenney Playing Cards Pack、Kenney Board Game Icons
- 素材對照表依分類拆成 9 份 `assets-<分類>.md`，`assets.md` 改為索引
- 尺寸相同的一組檔案改為只列檔名，縮短篇幅
- 資源清單新增「音效」分類與 8 筆對應項目，共 55 筆

## 0.4.0（2026-12-23）

- 資源連結清單由 9 筆測試資料擴充為 47 筆（特效、介面、角色、地圖、戰鬥背景、工具）
- 新增兩個 CC0 特效素材包：Free Pixel Effects Pack（20 組像素特效動畫）、Kenney Particle Pack（80 張粒子貼圖）

## 0.3.0（2026-12-23）

- 新增五個 CC0 素材包：Kenney Roguelike/RPG Pack（地圖磚塊，另切出 20 張常用單張）、Kenney UI Pack RPG、Kenney UI Pack Adventure、Puny Characters（八方向角色）、Nidhoggn 戰鬥背景 10 張
- 對照表改為每組列一次網址開頭，縮短篇幅

## 0.2.0（2026-12-23）

- 新增可直接用網址載入的素材與對照表 `assets.md`
- 先放 Kenney Pixel UI Pack（CC0）作為載入測試

## 0.1.0（2026-12-23）

- 建立資料檔與頁面產生器，先放 9 筆測試資料
- 表單貼網址自動新增資源
- 每週自動檢查連結，可手動觸發
