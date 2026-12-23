# 遊戲開發資源清單

遊戲開發可用的免費特效、角色、介面、地圖資源與工具，含授權與適用引擎。

- 網頁版：https://nan786521.github.io/game-dev-resources/
- 純文字版：https://nan786521.github.io/game-dev-resources/resources.md
- 素材挑選頁（看圖挑、一鍵複製給 AI Studio，含使用說明）：https://nan786521.github.io/game-dev-resources/pick.html
- 可直接載入的素材對照表（索引，各分類另有 `assets-<分類>.md`）：https://nan786521.github.io/game-dev-resources/assets.md

授權以各資源原站最新說明為準，使用前請回原站確認。

版本：0.6.0（變更紀錄見 [CHANGELOG.md](CHANGELOG.md)）

## 檔案

- `data/resources.json`：唯一的資料來源，要改內容只改這個檔
- `assets/`：允許再散布的素材，每包附授權檔與 `pack.json` 說明
- `tools/build.py`：由資料檔產生 `index.html`、`resources.md`、`assets.md`、各分類的 `assets-<分類>.md` 與挑選頁用的 `assets.json`
- `tools/add_resource.py`：表單送出後抓網頁、整理欄位、寫回資料檔
- `tools/check_links.py`：檢查所有連結

手動改完資料檔後執行 `python tools/build.py` 再推送。
