# 變更紀錄

## 0.7.0（2026-12-23）

- 新增十三個 CC0 素材包，素材總數由 2903 增為 5927 個檔案（29 包）
  - Ninja Adventure 整套，依用途拆成七包：角色 91 個（站立圖、頭像、四方向動畫合圖）、怪物 66 隻＋動物＋頭目 18 隻（頭目附動畫資料）、道具裝備與技能圖示 513 個、特效動畫 48 組、介面（對話框、愛心血量、表情、按鍵圖示）、地圖磚塊、背景音樂 41 首與音效 147 個
  - Kenney UI Pack（彩色扁平按鈕，五種顏色）
  - Kenney Tiny Town（村莊）、Kenney RPG Urban Pack（現代都市，含六個四方向路人與走路動作），常用物件另外切成有名字的單張
  - Pixel-boy Battlebacks（12 個戰鬥場景，各有白天與夜晚）
  - Superpowers RPG Battle System（側視戰鬥角色與怪物）
  - breezy-the-cat 視覺小說立繪（4 個角色多種表情，縮為高 900 像素）
- 素材庫開始有背景音樂；音樂與音效一律轉成 mp3
- 連結清單更正授權欄：Ninja Adventure 確認為 CC0；Ragnapixel Parallax Backgrounds 為 CC BY 4.0（需署名，不收錄）；doublefree 立繪的 CC0 只見於作者留言，不收錄
- 挑選頁各分類的提示配合新素材包改寫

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
