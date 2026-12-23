# 遊戲開發資源清單

遊戲開發可用的免費特效、角色、介面、地圖資源與工具，含授權與適用引擎。

- 網頁版：https://nan786521.github.io/game-dev-resources/
- 純文字版：https://nan786521.github.io/game-dev-resources/resources.md

授權以各資源原站最新說明為準，使用前請回原站確認。

版本：0.1.0（變更紀錄見 [CHANGELOG.md](CHANGELOG.md)）

## 檔案

- `data/resources.json`：唯一的資料來源，要改內容只改這個檔
- `tools/build.py`：由資料檔產生 `index.html` 與 `resources.md`
- `tools/add_resource.py`：表單送出後抓網頁、整理欄位、寫回資料檔
- `tools/check_links.py`：檢查所有連結

手動改完資料檔後執行 `python tools/build.py` 再推送。
