# 可直接載入的素材對照表：介面

這份清單裡的每個檔案都放在公開網址，可以在網頁遊戲中直接用網址載入，不需要另外下載。
全部是允許再散布的授權（各包授權寫在該段開頭）。網址規則：
`https://nan786521.github.io/game-dev-resources/assets/<素材包>/<路徑>`

使用方式：依每一組的說明挑檔案，完整網址＝該組的「網址開頭」＋檔名。跨網域載入已允許。
例如：`https://nan786521.github.io/game-dev-resources/assets/kenney-pixel-ui-pack/9-slice/colored/blue.png`

其他分類見索引：https://nan786521.github.io/game-dev-resources/assets.md

## Kenney Pixel UI Pack

- 作者：Kenney Vleugels（www.kenney.nl），協力 Lynn Evers
- 授權：CC0（公眾領域，可商用，不需署名）
- 原始出處：https://opengameart.org/content/pixel-ui-pack-750-assets
- 風格與用法：像素風介面。面板圖為 48x48，採九宮格縮放：四個角各 16px 不變形，邊與中心可拉伸，適合做任意大小的面板與按鈕。

### 9-slice/ancient

仿古皮革或羊皮紙質感的面板，邊緣有縫線般的小點。檔名的顏色為 brown（棕）、grey（灰）、tan（米）、white（淺灰白）。無後綴＝一般狀態（有立體下緣），_pressed＝按下狀態，_inlay＝無邊框的內底（44x44，放在面板內當內容區）。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/kenney-pixel-ui-pack/9-slice/ancient/`（後面接檔名）

| 檔名 | 尺寸 |
|---|---|
| brown.png | 48x48 |
| brown_inlay.png | 44x44 |
| brown_pressed.png | 48x48 |
| grey.png | 48x48 |
| grey_inlay.png | 44x44 |
| grey_pressed.png | 48x48 |
| tan.png | 48x48 |
| tan_inlay.png | 44x44 |
| tan_pressed.png | 48x48 |
| white.png | 48x48 |
| white_inlay.png | 44x44 |
| white_pressed.png | 48x48 |

### 9-slice/colored

實心彩色面板或按鈕，有立體下緣。顏色為 blue（藍）、green（綠）、grey（實際是淺灰白）、red（實際偏橘紅）、yellow（黃）。無後綴＝一般狀態，_pressed＝按下狀態。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/kenney-pixel-ui-pack/9-slice/colored/`（後面接檔名）

共 10 個檔案，尺寸全部是 48x48。檔名：

blue.png、blue_pressed.png、green.png、green_pressed.png、grey.png、grey_pressed.png、red.png、red_pressed.png、yellow.png、yellow_pressed.png

### 9-slice/outline

淺灰底加彩色外框的面板或按鈕。顏色為 blue（藍）、green（綠）、red（實際偏橘紅）、yellow（黃）。無後綴＝一般狀態，_pressed＝按下狀態。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/kenney-pixel-ui-pack/9-slice/outline/`（後面接檔名）

共 8 個檔案，尺寸全部是 48x48。檔名：

blue.png、blue_pressed.png、green.png、green_pressed.png、red.png、red_pressed.png、yellow.png、yellow_pressed.png

### 9-slice

space＝藍灰色的科幻風面板，space_inlay＝它的淺灰內底（44x44），list＝白底帶橫線的清單底板。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/kenney-pixel-ui-pack/9-slice/`（後面接檔名）

| 檔名 | 尺寸 |
|---|---|
| list.png | 48x48 |
| space.png | 48x48 |
| space_inlay.png | 44x44 |

### spritesheet

整包 750 個元件的合圖（透明底，538x592）。每格 16x16，格與格之間間隔 2px。內容含面板九宮格零件、勾選框、圓鈕、滑桿、進度條、各色箭頭、游標。要取用需自行依格子座標裁切。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/kenney-pixel-ui-pack/spritesheet/`（後面接檔名）

共 1 個檔案，尺寸全部是 538x592。檔名：

uipack_sheet_transparent.png

### （根目錄）

preview＝整包預覽圖，只供人看，遊戲中不要使用。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/kenney-pixel-ui-pack/`（後面接檔名）

共 1 個檔案，尺寸全部是 918x515。檔名：

preview.png

## Kenney UI Pack

- 作者：Kenney
- 授權：CC0（公眾領域，可商用，不需署名）
- 原始出處：https://opengameart.org/content/ui-pack
- 風格與用法：乾淨的扁平風格介面元件，藍、綠、灰、紅、黃五種顏色各 82 個：長方形／方形／圓形按鈕（純色、反光、漸層、外框、立體）、箭頭、勾選框、滑桿、星星。不是像素風，適合休閒遊戲、益智遊戲、問答遊戲。

### blue

藍色的元件。檔名開頭：button_rectangle 長方形按鈕（192x64）、button_square 方形按鈕（64x64）、button_round 圓形按鈕（64x64）；button 後面有 depth 的是有立體厚度的版本，結尾 flat 是純色、gloss 是有反光、gradient 是漸層、border 是有邊框、line 是只有外框。arrow_basic 與 arrow_decorative 是箭頭（結尾 n、e、s、w 是上、右、下、左）。check_ 是勾選框與單選鈕。slide_ 是滑桿的軌道與把手。icon_ 是打勾、打叉、圓形、方形的小圖示。star 是星星（star_outline 是空心）。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/kenney-ui-pack/blue/`（後面接檔名）

| 檔名 | 尺寸 |
|---|---|
| arrow_basic_e.png | 32x32 |
| arrow_basic_e_small.png | 24x24 |
| arrow_basic_n.png | 32x32 |
| arrow_basic_n_small.png | 24x24 |
| arrow_basic_s.png | 32x32 |
| arrow_basic_s_small.png | 24x24 |
| arrow_basic_w.png | 32x32 |
| arrow_basic_w_small.png | 24x24 |
| arrow_decorative_e.png | 32x32 |
| arrow_decorative_e_small.png | 24x24 |
| arrow_decorative_n.png | 32x32 |
| arrow_decorative_n_small.png | 24x24 |
| arrow_decorative_s.png | 32x32 |
| arrow_decorative_s_small.png | 24x24 |
| arrow_decorative_w.png | 32x32 |
| arrow_decorative_w_small.png | 24x24 |
| button_rectangle_border.png | 192x64 |
| button_rectangle_depth_border.png | 192x64 |
| button_rectangle_depth_flat.png | 192x64 |
| button_rectangle_depth_gloss.png | 192x64 |
| button_rectangle_depth_gradient.png | 192x64 |
| button_rectangle_depth_line.png | 192x64 |
| button_rectangle_flat.png | 192x64 |
| button_rectangle_gloss.png | 192x64 |
| button_rectangle_gradient.png | 192x64 |
| button_rectangle_line.png | 192x64 |
| button_round_border.png | 64x64 |
| button_round_depth_border.png | 64x64 |
| button_round_depth_flat.png | 64x64 |
| button_round_depth_gloss.png | 64x64 |
| button_round_depth_gradient.png | 64x64 |
| button_round_depth_line.png | 64x64 |
| button_round_flat.png | 64x64 |
| button_round_gloss.png | 64x64 |
| button_round_gradient.png | 64x64 |
| button_round_line.png | 64x64 |
| button_square_border.png | 64x64 |
| button_square_depth_border.png | 64x64 |
| button_square_depth_flat.png | 64x64 |
| button_square_depth_gloss.png | 64x64 |
| button_square_depth_gradient.png | 64x64 |
| button_square_depth_line.png | 64x64 |
| button_square_flat.png | 64x64 |
| button_square_gloss.png | 64x64 |
| button_square_gradient.png | 64x64 |
| button_square_line.png | 64x64 |
| check_round_color.png | 32x32 |
| check_round_grey.png | 32x32 |
| check_round_grey_circle.png | 32x32 |
| check_round_round_circle.png | 32x32 |
| check_square_color.png | 32x32 |
| check_square_color_checkmark.png | 32x32 |
| check_square_color_cross.png | 32x32 |
| check_square_color_square.png | 32x32 |
| check_square_grey.png | 32x32 |
| check_square_grey_checkmark.png | 32x32 |
| check_square_grey_cross.png | 32x32 |
| check_square_grey_square.png | 32x32 |
| icon_checkmark.png | 20x18 |
| icon_circle.png | 16x16 |
| icon_cross.png | 18x18 |
| icon_outline_checkmark.png | 20x18 |
| icon_outline_circle.png | 16x16 |
| icon_outline_cross.png | 18x18 |
| icon_outline_square.png | 16x16 |
| icon_square.png | 16x16 |
| slide_hangle.png | 24x32 |
| slide_horizontal_color.png | 96x16 |
| slide_horizontal_color_section.png | 16x16 |
| slide_horizontal_color_section_wide.png | 32x16 |
| slide_horizontal_grey.png | 96x16 |
| slide_horizontal_grey_section.png | 16x16 |
| slide_horizontal_grey_section_wide.png | 32x16 |
| slide_vertical_color.png | 16x96 |
| slide_vertical_color_section.png | 16x16 |
| slide_vertical_color_section_wide.png | 16x32 |
| slide_vertical_grey.png | 16x96 |
| slide_vertical_grey_section.png | 16x16 |
| slide_vertical_grey_section_wide.png | 16x32 |
| star.png | 64x60 |
| star_outline.png | 64x60 |
| star_outline_depth.png | 64x60 |

### green

綠色的元件。檔名開頭：button_rectangle 長方形按鈕（192x64）、button_square 方形按鈕（64x64）、button_round 圓形按鈕（64x64）；button 後面有 depth 的是有立體厚度的版本，結尾 flat 是純色、gloss 是有反光、gradient 是漸層、border 是有邊框、line 是只有外框。arrow_basic 與 arrow_decorative 是箭頭（結尾 n、e、s、w 是上、右、下、左）。check_ 是勾選框與單選鈕。slide_ 是滑桿的軌道與把手。icon_ 是打勾、打叉、圓形、方形的小圖示。star 是星星（star_outline 是空心）。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/kenney-ui-pack/green/`（後面接檔名）

| 檔名 | 尺寸 |
|---|---|
| arrow_basic_e.png | 32x32 |
| arrow_basic_e_small.png | 24x24 |
| arrow_basic_n.png | 32x32 |
| arrow_basic_n_small.png | 24x24 |
| arrow_basic_s.png | 32x32 |
| arrow_basic_s_small.png | 24x24 |
| arrow_basic_w.png | 32x32 |
| arrow_basic_w_small.png | 24x24 |
| arrow_decorative_e.png | 32x32 |
| arrow_decorative_e_small.png | 24x24 |
| arrow_decorative_n.png | 32x32 |
| arrow_decorative_n_small.png | 24x24 |
| arrow_decorative_s.png | 32x32 |
| arrow_decorative_s_small.png | 24x24 |
| arrow_decorative_w.png | 32x32 |
| arrow_decorative_w_small.png | 24x24 |
| button_rectangle_border.png | 192x64 |
| button_rectangle_depth_border.png | 192x64 |
| button_rectangle_depth_flat.png | 192x64 |
| button_rectangle_depth_gloss.png | 192x64 |
| button_rectangle_depth_gradient.png | 192x64 |
| button_rectangle_depth_line.png | 192x64 |
| button_rectangle_flat.png | 192x64 |
| button_rectangle_gloss.png | 192x64 |
| button_rectangle_gradient.png | 192x64 |
| button_rectangle_line.png | 192x64 |
| button_round_border.png | 64x64 |
| button_round_depth_border.png | 64x64 |
| button_round_depth_flat.png | 64x64 |
| button_round_depth_gloss.png | 64x64 |
| button_round_depth_gradient.png | 64x64 |
| button_round_depth_line.png | 64x64 |
| button_round_flat.png | 64x64 |
| button_round_gloss.png | 64x64 |
| button_round_gradient.png | 64x64 |
| button_round_line.png | 64x64 |
| button_square_border.png | 64x64 |
| button_square_depth_border.png | 64x64 |
| button_square_depth_flat.png | 64x64 |
| button_square_depth_gloss.png | 64x64 |
| button_square_depth_gradient.png | 64x64 |
| button_square_depth_line.png | 64x64 |
| button_square_flat.png | 64x64 |
| button_square_gloss.png | 64x64 |
| button_square_gradient.png | 64x64 |
| button_square_line.png | 64x64 |
| check_round_color.png | 32x32 |
| check_round_grey.png | 32x32 |
| check_round_grey_circle.png | 32x32 |
| check_round_round_circle.png | 32x32 |
| check_square_color.png | 32x32 |
| check_square_color_checkmark.png | 32x32 |
| check_square_color_cross.png | 32x32 |
| check_square_color_square.png | 32x32 |
| check_square_grey.png | 32x32 |
| check_square_grey_checkmark.png | 32x32 |
| check_square_grey_cross.png | 32x32 |
| check_square_grey_square.png | 32x32 |
| icon_checkmark.png | 20x18 |
| icon_circle.png | 16x16 |
| icon_cross.png | 18x18 |
| icon_outline_checkmark.png | 20x18 |
| icon_outline_circle.png | 16x16 |
| icon_outline_cross.png | 18x18 |
| icon_outline_square.png | 16x16 |
| icon_square.png | 16x16 |
| slide_hangle.png | 24x32 |
| slide_horizontal_color.png | 96x16 |
| slide_horizontal_color_section.png | 16x16 |
| slide_horizontal_color_section_wide.png | 32x16 |
| slide_horizontal_grey.png | 96x16 |
| slide_horizontal_grey_section.png | 16x16 |
| slide_horizontal_grey_section_wide.png | 32x16 |
| slide_vertical_color.png | 16x96 |
| slide_vertical_color_section.png | 16x16 |
| slide_vertical_color_section_wide.png | 16x32 |
| slide_vertical_grey.png | 16x96 |
| slide_vertical_grey_section.png | 16x16 |
| slide_vertical_grey_section_wide.png | 16x32 |
| star.png | 64x60 |
| star_outline.png | 64x60 |
| star_outline_depth.png | 64x60 |

### red

紅色的元件。檔名開頭：button_rectangle 長方形按鈕（192x64）、button_square 方形按鈕（64x64）、button_round 圓形按鈕（64x64）；button 後面有 depth 的是有立體厚度的版本，結尾 flat 是純色、gloss 是有反光、gradient 是漸層、border 是有邊框、line 是只有外框。arrow_basic 與 arrow_decorative 是箭頭（結尾 n、e、s、w 是上、右、下、左）。check_ 是勾選框與單選鈕。slide_ 是滑桿的軌道與把手。icon_ 是打勾、打叉、圓形、方形的小圖示。star 是星星（star_outline 是空心）。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/kenney-ui-pack/red/`（後面接檔名）

| 檔名 | 尺寸 |
|---|---|
| arrow_basic_e.png | 32x32 |
| arrow_basic_e_small.png | 24x24 |
| arrow_basic_n.png | 32x32 |
| arrow_basic_n_small.png | 24x24 |
| arrow_basic_s.png | 32x32 |
| arrow_basic_s_small.png | 24x24 |
| arrow_basic_w.png | 32x32 |
| arrow_basic_w_small.png | 24x24 |
| arrow_decorative_e.png | 32x32 |
| arrow_decorative_e_small.png | 24x24 |
| arrow_decorative_n.png | 32x32 |
| arrow_decorative_n_small.png | 24x24 |
| arrow_decorative_s.png | 32x32 |
| arrow_decorative_s_small.png | 24x24 |
| arrow_decorative_w.png | 32x32 |
| arrow_decorative_w_small.png | 24x24 |
| button_rectangle_border.png | 192x64 |
| button_rectangle_depth_border.png | 192x64 |
| button_rectangle_depth_flat.png | 192x64 |
| button_rectangle_depth_gloss.png | 192x64 |
| button_rectangle_depth_gradient.png | 192x64 |
| button_rectangle_depth_line.png | 192x64 |
| button_rectangle_flat.png | 192x64 |
| button_rectangle_gloss.png | 192x64 |
| button_rectangle_gradient.png | 192x64 |
| button_rectangle_line.png | 192x64 |
| button_round_border.png | 64x64 |
| button_round_depth_border.png | 64x64 |
| button_round_depth_flat.png | 64x64 |
| button_round_depth_gloss.png | 64x64 |
| button_round_depth_gradient.png | 64x64 |
| button_round_depth_line.png | 64x64 |
| button_round_flat.png | 64x64 |
| button_round_gloss.png | 64x64 |
| button_round_gradient.png | 64x64 |
| button_round_line.png | 64x64 |
| button_square_border.png | 64x64 |
| button_square_depth_border.png | 64x64 |
| button_square_depth_flat.png | 64x64 |
| button_square_depth_gloss.png | 64x64 |
| button_square_depth_gradient.png | 64x64 |
| button_square_depth_line.png | 64x64 |
| button_square_flat.png | 64x64 |
| button_square_gloss.png | 64x64 |
| button_square_gradient.png | 64x64 |
| button_square_line.png | 64x64 |
| check_round_color.png | 32x32 |
| check_round_grey.png | 32x32 |
| check_round_grey_circle.png | 32x32 |
| check_round_round_circle.png | 32x32 |
| check_square_color.png | 32x32 |
| check_square_color_checkmark.png | 32x32 |
| check_square_color_cross.png | 32x32 |
| check_square_color_square.png | 32x32 |
| check_square_grey.png | 32x32 |
| check_square_grey_checkmark.png | 32x32 |
| check_square_grey_cross.png | 32x32 |
| check_square_grey_square.png | 32x32 |
| icon_checkmark.png | 20x18 |
| icon_circle.png | 16x16 |
| icon_cross.png | 18x18 |
| icon_outline_checkmark.png | 20x18 |
| icon_outline_circle.png | 16x16 |
| icon_outline_cross.png | 18x18 |
| icon_outline_square.png | 16x16 |
| icon_square.png | 16x16 |
| slide_hangle.png | 24x32 |
| slide_horizontal_color.png | 96x16 |
| slide_horizontal_color_section.png | 16x16 |
| slide_horizontal_color_section_wide.png | 32x16 |
| slide_horizontal_grey.png | 96x16 |
| slide_horizontal_grey_section.png | 16x16 |
| slide_horizontal_grey_section_wide.png | 32x16 |
| slide_vertical_color.png | 16x96 |
| slide_vertical_color_section.png | 16x16 |
| slide_vertical_color_section_wide.png | 16x32 |
| slide_vertical_grey.png | 16x96 |
| slide_vertical_grey_section.png | 16x16 |
| slide_vertical_grey_section_wide.png | 16x32 |
| star.png | 64x60 |
| star_outline.png | 64x60 |
| star_outline_depth.png | 64x60 |

### yellow

黃色的元件。檔名開頭：button_rectangle 長方形按鈕（192x64）、button_square 方形按鈕（64x64）、button_round 圓形按鈕（64x64）；button 後面有 depth 的是有立體厚度的版本，結尾 flat 是純色、gloss 是有反光、gradient 是漸層、border 是有邊框、line 是只有外框。arrow_basic 與 arrow_decorative 是箭頭（結尾 n、e、s、w 是上、右、下、左）。check_ 是勾選框與單選鈕。slide_ 是滑桿的軌道與把手。icon_ 是打勾、打叉、圓形、方形的小圖示。star 是星星（star_outline 是空心）。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/kenney-ui-pack/yellow/`（後面接檔名）

| 檔名 | 尺寸 |
|---|---|
| arrow_basic_e.png | 32x32 |
| arrow_basic_e_small.png | 24x24 |
| arrow_basic_n.png | 32x32 |
| arrow_basic_n_small.png | 24x24 |
| arrow_basic_s.png | 32x32 |
| arrow_basic_s_small.png | 24x24 |
| arrow_basic_w.png | 32x32 |
| arrow_basic_w_small.png | 24x24 |
| arrow_decorative_e.png | 32x32 |
| arrow_decorative_e_small.png | 24x24 |
| arrow_decorative_n.png | 32x32 |
| arrow_decorative_n_small.png | 24x24 |
| arrow_decorative_s.png | 32x32 |
| arrow_decorative_s_small.png | 24x24 |
| arrow_decorative_w.png | 32x32 |
| arrow_decorative_w_small.png | 24x24 |
| button_rectangle_border.png | 192x64 |
| button_rectangle_depth_border.png | 192x64 |
| button_rectangle_depth_flat.png | 192x64 |
| button_rectangle_depth_gloss.png | 192x64 |
| button_rectangle_depth_gradient.png | 192x64 |
| button_rectangle_depth_line.png | 192x64 |
| button_rectangle_flat.png | 192x64 |
| button_rectangle_gloss.png | 192x64 |
| button_rectangle_gradient.png | 192x64 |
| button_rectangle_line.png | 192x64 |
| button_round_border.png | 64x64 |
| button_round_depth_border.png | 64x64 |
| button_round_depth_flat.png | 64x64 |
| button_round_depth_gloss.png | 64x64 |
| button_round_depth_gradient.png | 64x64 |
| button_round_depth_line.png | 64x64 |
| button_round_flat.png | 64x64 |
| button_round_gloss.png | 64x64 |
| button_round_gradient.png | 64x64 |
| button_round_line.png | 64x64 |
| button_square_border.png | 64x64 |
| button_square_depth_border.png | 64x64 |
| button_square_depth_flat.png | 64x64 |
| button_square_depth_gloss.png | 64x64 |
| button_square_depth_gradient.png | 64x64 |
| button_square_depth_line.png | 64x64 |
| button_square_flat.png | 64x64 |
| button_square_gloss.png | 64x64 |
| button_square_gradient.png | 64x64 |
| button_square_line.png | 64x64 |
| check_round_color.png | 32x32 |
| check_round_grey.png | 32x32 |
| check_round_grey_circle.png | 32x32 |
| check_round_round_circle.png | 32x32 |
| check_square_color.png | 32x32 |
| check_square_color_checkmark.png | 32x32 |
| check_square_color_cross.png | 32x32 |
| check_square_color_square.png | 32x32 |
| check_square_grey.png | 32x32 |
| check_square_grey_checkmark.png | 32x32 |
| check_square_grey_cross.png | 32x32 |
| check_square_grey_square.png | 32x32 |
| icon_checkmark.png | 20x18 |
| icon_circle.png | 16x16 |
| icon_cross.png | 18x18 |
| icon_outline_checkmark.png | 20x18 |
| icon_outline_circle.png | 16x16 |
| icon_outline_cross.png | 18x18 |
| icon_outline_square.png | 16x16 |
| icon_square.png | 16x16 |
| slide_hangle.png | 24x32 |
| slide_horizontal_color.png | 96x16 |
| slide_horizontal_color_section.png | 16x16 |
| slide_horizontal_color_section_wide.png | 32x16 |
| slide_horizontal_grey.png | 96x16 |
| slide_horizontal_grey_section.png | 16x16 |
| slide_horizontal_grey_section_wide.png | 32x16 |
| slide_vertical_color.png | 16x96 |
| slide_vertical_color_section.png | 16x16 |
| slide_vertical_color_section_wide.png | 16x32 |
| slide_vertical_grey.png | 16x96 |
| slide_vertical_grey_section.png | 16x16 |
| slide_vertical_grey_section_wide.png | 16x32 |
| star.png | 64x60 |
| star_outline.png | 64x60 |
| star_outline_depth.png | 64x60 |

### grey

灰色的元件。檔名開頭：button_rectangle 長方形按鈕（192x64）、button_square 方形按鈕（64x64）、button_round 圓形按鈕（64x64）；button 後面有 depth 的是有立體厚度的版本，結尾 flat 是純色、gloss 是有反光、gradient 是漸層、border 是有邊框、line 是只有外框。arrow_basic 與 arrow_decorative 是箭頭（結尾 n、e、s、w 是上、右、下、左）。check_ 是勾選框與單選鈕。slide_ 是滑桿的軌道與把手。icon_ 是打勾、打叉、圓形、方形的小圖示。star 是星星（star_outline 是空心）。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/kenney-ui-pack/grey/`（後面接檔名）

| 檔名 | 尺寸 |
|---|---|
| arrow_basic_e.png | 32x32 |
| arrow_basic_e_small.png | 24x24 |
| arrow_basic_n.png | 32x32 |
| arrow_basic_n_small.png | 24x24 |
| arrow_basic_s.png | 32x32 |
| arrow_basic_s_small.png | 24x24 |
| arrow_basic_w.png | 32x32 |
| arrow_basic_w_small.png | 24x24 |
| arrow_decorative_e.png | 32x32 |
| arrow_decorative_e_small.png | 24x24 |
| arrow_decorative_n.png | 32x32 |
| arrow_decorative_n_small.png | 24x24 |
| arrow_decorative_s.png | 32x32 |
| arrow_decorative_s_small.png | 24x24 |
| arrow_decorative_w.png | 32x32 |
| arrow_decorative_w_small.png | 24x24 |
| button_rectangle_border.png | 192x64 |
| button_rectangle_depth_border.png | 192x64 |
| button_rectangle_depth_flat.png | 192x64 |
| button_rectangle_depth_gloss.png | 192x64 |
| button_rectangle_depth_gradient.png | 192x64 |
| button_rectangle_depth_line.png | 192x64 |
| button_rectangle_flat.png | 192x64 |
| button_rectangle_gloss.png | 192x64 |
| button_rectangle_gradient.png | 192x64 |
| button_rectangle_line.png | 192x64 |
| button_round_border.png | 64x64 |
| button_round_depth_border.png | 64x64 |
| button_round_depth_flat.png | 64x64 |
| button_round_depth_gloss.png | 64x64 |
| button_round_depth_gradient.png | 64x64 |
| button_round_depth_line.png | 64x64 |
| button_round_flat.png | 64x64 |
| button_round_gloss.png | 64x64 |
| button_round_gradient.png | 64x64 |
| button_round_line.png | 64x64 |
| button_square_border.png | 64x64 |
| button_square_depth_border.png | 64x64 |
| button_square_depth_flat.png | 64x64 |
| button_square_depth_gloss.png | 64x64 |
| button_square_depth_gradient.png | 64x64 |
| button_square_depth_line.png | 64x64 |
| button_square_flat.png | 64x64 |
| button_square_gloss.png | 64x64 |
| button_square_gradient.png | 64x64 |
| button_square_line.png | 64x64 |
| check_round_color.png | 32x32 |
| check_round_grey.png | 32x32 |
| check_round_grey_circle.png | 32x32 |
| check_round_round_circle.png | 32x32 |
| check_square_color.png | 32x32 |
| check_square_color_checkmark.png | 32x32 |
| check_square_color_cross.png | 32x32 |
| check_square_color_square.png | 32x32 |
| check_square_grey.png | 32x32 |
| check_square_grey_checkmark.png | 32x32 |
| check_square_grey_cross.png | 32x32 |
| check_square_grey_square.png | 32x32 |
| icon_checkmark.png | 20x18 |
| icon_circle.png | 16x16 |
| icon_cross.png | 18x18 |
| icon_outline_checkmark.png | 20x18 |
| icon_outline_circle.png | 16x16 |
| icon_outline_cross.png | 18x18 |
| icon_outline_square.png | 16x16 |
| icon_square.png | 16x16 |
| slide_hangle.png | 24x32 |
| slide_horizontal_color.png | 96x16 |
| slide_horizontal_color_section.png | 16x16 |
| slide_horizontal_color_section_wide.png | 32x16 |
| slide_horizontal_grey.png | 96x16 |
| slide_horizontal_grey_section.png | 16x16 |
| slide_horizontal_grey_section_wide.png | 32x16 |
| slide_vertical_color.png | 16x96 |
| slide_vertical_color_section.png | 16x16 |
| slide_vertical_color_section_wide.png | 16x32 |
| slide_vertical_grey.png | 16x96 |
| slide_vertical_grey_section.png | 16x16 |
| slide_vertical_grey_section_wide.png | 16x32 |
| star.png | 64x60 |
| star_outline.png | 64x60 |
| star_outline_depth.png | 64x60 |

### extra

不分顏色的零件：input_ 開頭是白色的輸入框底圖，divider 是分隔線，icon_play 播放、icon_repeat 重來、icon_arrow_up 與 icon_arrow_down 上下箭頭（結尾 dark 深色、light 淺色、outline 外框），button_ 開頭是只有外框的透明按鈕。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/kenney-ui-pack/extra/`（後面接檔名）

| 檔名 | 尺寸 |
|---|---|
| button_rectangle_depth_line.png | 192x64 |
| button_rectangle_line.png | 192x64 |
| button_round_depth_line.png | 64x64 |
| button_round_line.png | 64x64 |
| button_square_depth_line.png | 64x64 |
| button_square_line.png | 64x64 |
| divider.png | 64x4 |
| divider_edges.png | 64x4 |
| icon_arrow_down_dark.png | 34x22 |
| icon_arrow_down_light.png | 34x22 |
| icon_arrow_down_outline.png | 38x26 |
| icon_arrow_up_dark.png | 34x22 |
| icon_arrow_up_light.png | 34x22 |
| icon_arrow_up_outline.png | 38x26 |
| icon_play_dark.png | 30x34 |
| icon_play_light.png | 30x34 |
| icon_play_outline.png | 34x38 |
| icon_repeat_dark.png | 41x36 |
| icon_repeat_light.png | 41x36 |
| icon_repeat_outline.png | 45x40 |
| input_outline_rectangle.png | 192x64 |
| input_outline_square.png | 64x64 |
| input_rectangle.png | 192x64 |
| input_square.png | 64x64 |

## Kenney UI Pack - Adventure

- 作者：Kenney（www.kenney.nl）
- 授權：CC0（公眾領域，可商用，不需署名）
- 原始出處：https://opengameart.org/content/ui-pack-adventure
- 風格與用法：冒險與策略遊戲風格的平滑（非像素）介面，木質棕色與金屬灰藍兩種主題，多數面板為 64x64，可九宮格縮放。

### png

依檔名開頭分類。panel_brown＊＝木質面板，panel_grey＊＝金屬面板（_dark 深色、_bolts 帶螺栓、_blue／_green／_red 彩色邊、_damaged 破損、_corners 與 _arrows 帶裝飾角）；panel_border_＊＝只有外框中間透明；panel_grid_＊＝藍圖或方格紙底。button_＊＝小型長按鈕，_close 為帶叉號的關閉鈕。banner_＊＝標題橫幅。checkbox_＊＝勾選框（checked 勾、cross 叉、empty 空）。hexagon_＊ 與 round_＊＝六角形與圓形的框，可當頭像框或技能格。progress_＊＝進度條或血條（blue、green、red、white 填充，transparent 為底槽，_small 為圓點版，_border 帶邊框）。scrollbar_＊＝捲軸。minimap_＊＝小地圖用的圓環、方位字母 N E S W、箭頭與標記圖示（驚嘆號、寶石、星星）。pattern_＊＝可平鋪的斜紋與方格底紋。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/kenney-ui-pack-adventure/png/`（後面接檔名）

| 檔名 | 尺寸 |
|---|---|
| banner_classic_curtain.png | 256x64 |
| banner_hanging.png | 256x64 |
| banner_modern.png | 256x48 |
| button_brown.png | 48x24 |
| button_brown_close.png | 48x24 |
| button_grey.png | 48x24 |
| button_grey_close.png | 48x24 |
| button_red.png | 48x24 |
| button_red_close.png | 48x24 |
| checkbox_beige_checked.png | 24x24 |
| checkbox_beige_cross.png | 24x24 |
| checkbox_beige_empty.png | 24x24 |
| checkbox_brown_checked.png | 24x24 |
| checkbox_brown_cross.png | 24x24 |
| checkbox_brown_empty.png | 24x24 |
| checkbox_grey_checked.png | 24x24 |
| checkbox_grey_cross.png | 24x24 |
| checkbox_grey_empty.png | 24x24 |
| hexagon_brown.png | 48x64 |
| hexagon_brown_dark.png | 48x64 |
| hexagon_damaged_brown.png | 48x64 |
| hexagon_damaged_brown_dark.png | 48x64 |
| hexagon_grey.png | 48x64 |
| hexagon_grey_dark.png | 48x64 |
| hexagon_grey_green.png | 48x64 |
| hexagon_grey_red.png | 48x64 |
| minimap_arrow_a.png | 16x16 |
| minimap_arrow_b.png | 16x16 |
| minimap_arrow_c.png | 12x16 |
| minimap_arrow_d.png | 16x16 |
| minimap_compass_future_e.png | 20x22 |
| minimap_compass_future_n.png | 20x22 |
| minimap_compass_future_s.png | 20x22 |
| minimap_compass_future_w.png | 20x22 |
| minimap_compass_toon_e.png | 16x20 |
| minimap_compass_toon_n.png | 20x20 |
| minimap_compass_toon_s.png | 16x20 |
| minimap_compass_toon_w.png | 26x20 |
| minimap_icon_exclamation_red.png | 8x16 |
| minimap_icon_exclamation_white.png | 8x16 |
| minimap_icon_exclamation_yellow.png | 8x16 |
| minimap_icon_jewel_red.png | 16x16 |
| minimap_icon_jewel_white.png | 16x16 |
| minimap_icon_jewel_yellow.png | 16x16 |
| minimap_icon_star_red.png | 16x16 |
| minimap_icon_star_white.png | 16x16 |
| minimap_icon_star_yellow.png | 16x16 |
| minimap_ring_brown.png | 128x128 |
| minimap_ring_brown_detail.png | 128x128 |
| minimap_ring_grey.png | 128x128 |
| minimap_ring_grey_detail.png | 128x128 |
| minimap_ring_white.png | 128x128 |
| panel_border_brown.png | 64x64 |
| panel_border_brown_detail.png | 64x64 |
| panel_border_grey.png | 64x64 |
| panel_border_grey_detail.png | 64x64 |
| panel_brown.png | 64x64 |
| panel_brown_arrows.png | 64x64 |
| panel_brown_arrows_dark.png | 64x64 |
| panel_brown_arrows_dark_detail.png | 64x64 |
| panel_brown_arrows_detail.png | 64x64 |
| panel_brown_corners_a.png | 64x64 |
| panel_brown_corners_b.png | 64x64 |
| panel_brown_damaged.png | 64x64 |
| panel_brown_damaged_dark.png | 64x64 |
| panel_brown_dark.png | 64x64 |
| panel_brown_dark_corners_a.png | 64x64 |
| panel_brown_dark_corners_b.png | 64x64 |
| panel_grey.png | 64x64 |
| panel_grey_blue.png | 64x64 |
| panel_grey_bolts.png | 64x64 |
| panel_grey_bolts_blue.png | 64x64 |
| panel_grey_bolts_dark.png | 64x64 |
| panel_grey_bolts_detail_a.png | 64x64 |
| panel_grey_bolts_detail_b.png | 64x64 |
| panel_grey_bolts_green.png | 64x64 |
| panel_grey_bolts_red.png | 64x64 |
| panel_grey_dark.png | 64x64 |
| panel_grey_green.png | 64x64 |
| panel_grey_red.png | 64x64 |
| panel_grid_blueprint.png | 64x64 |
| panel_grid_paper.png | 64x64 |
| pattern_diagonal_grey_large.png | 32x32 |
| pattern_diagonal_grey_small.png | 32x32 |
| pattern_diagonal_red_large.png | 32x32 |
| pattern_diagonal_red_small.png | 32x32 |
| pattern_diagonal_transparent_large.png | 32x32 |
| pattern_diagonal_transparent_small.png | 32x32 |
| pattern_grid_blueprint.png | 32x32 |
| pattern_grid_paper.png | 32x32 |
| progress_blue.png | 16x32 |
| progress_blue_border.png | 16x32 |
| progress_blue_small.png | 16x16 |
| progress_blue_small_border.png | 16x16 |
| progress_green.png | 16x32 |
| progress_green_border.png | 16x32 |
| progress_green_small.png | 16x16 |
| progress_green_small_border.png | 16x16 |
| progress_red.png | 16x32 |
| progress_red_border.png | 16x32 |
| progress_red_small.png | 16x16 |
| progress_red_small_border.png | 16x16 |
| progress_transparent.png | 16x32 |
| progress_transparent_small.png | 16x16 |
| progress_white.png | 16x32 |
| progress_white_border.png | 16x32 |
| progress_white_small.png | 16x16 |
| progress_white_small_border.png | 16x16 |
| round_brown.png | 64x64 |
| round_brown_dark.png | 64x64 |
| round_damaged_brown.png | 64x64 |
| round_damaged_brown_dark.png | 64x64 |
| round_grey.png | 64x64 |
| round_grey_dark.png | 64x64 |
| round_grey_detailed_green.png | 64x64 |
| round_grey_detailed_red.png | 64x64 |
| scrollbar_brown.png | 16x64 |
| scrollbar_brown_small.png | 16x24 |
| scrollbar_future_grey.png | 16x64 |
| scrollbar_future_grey_small.png | 16x24 |
| scrollbar_future_red.png | 16x64 |
| scrollbar_future_red_small.png | 16x24 |
| scrollbar_future_transparent.png | 16x64 |
| scrollbar_future_transparent_small.png | 16x24 |
| scrollbar_grey.png | 16x64 |
| scrollbar_grey_small.png | 16x24 |
| scrollbar_transparent.png | 16x64 |
| scrollbar_transparent_small.png | 16x24 |

## Kenney UI Pack: RPG Extension

- 作者：Kenney Vleugels（www.kenney.nl）
- 授權：CC0（公眾領域，可商用，不需署名）
- 原始出處：https://opengameart.org/content/ui-pack-rpg-extension
- 風格與用法：奇幻 RPG 風格的平滑（非像素）介面，米色、棕色、灰藍、白四種配色。

### png

依檔名開頭分類。panel_＊＝100x100 面板，四邊有缺口造型，可九宮格縮放；panelInset_＊＝圓角內框面板。buttonLong_＊＝長條按鈕，_pressed 為按下狀態；buttonSquare_＊＝方形按鈕；buttonRound_＊＝圓形按鈕。bar＊＝血條或魔力條的零件，一條由 Left、Mid、Right 三段拼成（直條為 Top、Mid、Bottom），Mid 可橫向重複拉長；barBack 是底槽，barRed、barBlue、barGreen、barYellow 是填充色（注意藍色中段的檔名是 barBlue_horizontalBlue）。arrow＊＝左右箭頭。cursorSword、cursorHand、cursorGauntlet＝滑鼠游標（劍、手、鐵手套）。iconCheck、iconCross、iconCircle＝勾、叉、圓點小圖示。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/kenney-ui-pack-rpg/png/`（後面接檔名）

| 檔名 | 尺寸 |
|---|---|
| arrowBeige_left.png | 22x21 |
| arrowBeige_right.png | 22x21 |
| arrowBlue_left.png | 22x21 |
| arrowBlue_right.png | 22x21 |
| arrowBrown_left.png | 22x21 |
| arrowBrown_right.png | 22x21 |
| arrowSilver_left.png | 22x21 |
| arrowSilver_right.png | 22x21 |
| barBack_horizontalLeft.png | 9x18 |
| barBack_horizontalMid.png | 18x18 |
| barBack_horizontalRight.png | 9x18 |
| barBack_verticalBottom.png | 18x9 |
| barBack_verticalMid.png | 18x18 |
| barBack_verticalTop.png | 18x9 |
| barBlue_horizontalBlue.png | 18x18 |
| barBlue_horizontalLeft.png | 9x18 |
| barBlue_horizontalRight.png | 9x18 |
| barBlue_verticalBottom.png | 18x9 |
| barBlue_verticalMid.png | 18x18 |
| barBlue_verticalTop.png | 18x9 |
| barGreen_horizontalLeft.png | 9x18 |
| barGreen_horizontalMid.png | 18x18 |
| barGreen_horizontalRight.png | 9x18 |
| barGreen_verticalBottom.png | 18x9 |
| barGreen_verticalMid.png | 18x18 |
| barGreen_verticalTop.png | 18x9 |
| barRed_horizontalLeft.png | 9x18 |
| barRed_horizontalMid.png | 18x18 |
| barRed_horizontalRight.png | 9x18 |
| barRed_verticalBottom.png | 18x9 |
| barRed_verticalMid.png | 18x18 |
| barRed_verticalTop.png | 18x9 |
| barYellow_horizontalLeft.png | 9x18 |
| barYellow_horizontalMid.png | 18x18 |
| barYellow_horizontalRight.png | 9x18 |
| barYellow_verticalBottom.png | 18x9 |
| barYellow_verticalMid.png | 18x18 |
| barYellow_verticalTop.png | 18x9 |
| buttonLong_beige.png | 190x49 |
| buttonLong_beige_pressed.png | 190x45 |
| buttonLong_blue.png | 190x49 |
| buttonLong_blue_pressed.png | 190x45 |
| buttonLong_brown.png | 190x49 |
| buttonLong_brown_pressed.png | 190x45 |
| buttonLong_grey.png | 190x49 |
| buttonLong_grey_pressed.png | 190x45 |
| buttonRound_beige.png | 35x38 |
| buttonRound_blue.png | 35x38 |
| buttonRound_brown.png | 35x38 |
| buttonRound_grey.png | 35x38 |
| buttonSquare_beige.png | 45x49 |
| buttonSquare_beige_pressed.png | 45x45 |
| buttonSquare_blue.png | 45x49 |
| buttonSquare_blue_pressed.png | 45x45 |
| buttonSquare_brown.png | 45x49 |
| buttonSquare_brown_pressed.png | 45x45 |
| buttonSquare_grey.png | 45x49 |
| buttonSquare_grey_pressed.png | 45x45 |
| cursorGauntlet_blue.png | 30x30 |
| cursorGauntlet_bronze.png | 30x30 |
| cursorGauntlet_grey.png | 30x30 |
| cursorHand_beige.png | 27x28 |
| cursorHand_blue.png | 27x28 |
| cursorHand_grey.png | 27x28 |
| cursorSword_bronze.png | 34x37 |
| cursorSword_gold.png | 34x37 |
| cursorSword_silver.png | 34x37 |
| iconCheck_beige.png | 16x15 |
| iconCheck_blue.png | 16x15 |
| iconCheck_bronze.png | 16x15 |
| iconCheck_grey.png | 16x15 |
| iconCircle_beige.png | 17x17 |
| iconCircle_blue.png | 17x17 |
| iconCircle_brown.png | 17x17 |
| iconCircle_grey.png | 17x17 |
| iconCross_beige.png | 16x15 |
| iconCross_blue.png | 16x15 |
| iconCross_brown.png | 16x15 |
| iconCross_grey.png | 16x15 |
| panel_beige.png | 100x100 |
| panel_beigeLight.png | 100x100 |
| panel_blue.png | 100x100 |
| panel_brown.png | 100x100 |
| panelInset_beige.png | 93x94 |
| panelInset_beigeLight.png | 93x94 |
| panelInset_blue.png | 93x94 |
| panelInset_brown.png | 93x94 |

## Ninja Adventure：介面

- 作者：Pixel-boy 與 AAA
- 授權：CC0（公眾領域，可商用，不需署名）
- 原始出處：https://pixel-boy.itch.io/ninja-adventure-asset-pack
- 風格與用法：像素風木質介面：對話框、表情符號、愛心血量、木頭風格的按鈕與面板、鍵盤滑鼠手把的按鍵圖示。多數元件只有 16x16，要放大使用。

### dialog

DialogBox 是 300x58 的對話框，DialogBoxFaceset 是左邊留了頭像位置的版本，DialogueBoxSimple 是簡單版，FacesetBox 是 48x48 的頭像框（裡面放 38x38 的頭像），ChoiceBox 是選項框，YesButton、NoButton 是是否按鈕，DialogInfo 是名字標籤。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/ninja-adventure-ui/dialog/`（後面接檔名）

| 檔名 | 尺寸 |
|---|---|
| ChoiceBox.png | 64x20 |
| DialogBox.png | 300x58 |
| DialogBoxFaceset.png | 300x58 |
| DialogInfo.png | 80x16 |
| DialogueBoxSimple.png | 316x60 |
| FacesetBox.png | 48x48 |
| NoButton.png | 26x16 |
| YesButton.png | 26x16 |

### hearts

Heart.png 是 80x16 的合圖，橫排 5 格、每格 16x16，由左到右是從滿到空的愛心；Heart2、Heart3 是 64x16 橫排 4 格的其他樣式。IconHeart 是單顆小愛心。LifeBarMiniUnder 是 18x4 的小血條底，LifeBarMiniProgress 是填滿的部分。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/ninja-adventure-ui/hearts/`（後面接檔名）

| 檔名 | 尺寸 |
|---|---|
| Heart.png | 80x16 |
| Heart2.png | 64x16 |
| Heart3.png | 64x16 |
| IconHeart.png | 14x12 |
| LifeBarMiniProgress.png | 18x4 |
| LifeBarMiniUnder.png | 18x4 |

### emote

30 個 14x13 的小表情，顯示在角色頭上，包含驚嘆號、問號、愛心、生氣、睡覺、音符等。檔名只有編號，請依畫面挑選。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/ninja-adventure-ui/emote/`（後面接檔名）

共 30 個檔案，尺寸全部是 14x13。檔名：

emote01.png、emote02.png、emote03.png、emote04.png、emote05.png、emote06.png、emote07.png、emote08.png、emote09.png、emote10.png、emote11.png、emote12.png、emote13.png、emote14.png、emote15.png、emote16.png、emote17.png、emote18.png、emote19.png、emote20.png、emote21.png、emote22.png、emote23.png、emote24.png、emote25.png、emote26.png、emote27.png、emote28.png、emote29.png、emote30.png

### theme_wood

木質介面零件，都很小：button_ 開頭是按鈕的各種狀態（normal 一般、hover 滑過、pressed 按下、disabled 不可用），nine_path_ 開頭是九宮格面板，checked、unchecked 是勾選框，radio_ 是單選鈕，tab 是分頁標籤，arrow_ 是箭頭，slider、slidder 是滑桿，inventory_cell 是背包格子。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/ninja-adventure-ui/theme_wood/`（後面接檔名）

| 檔名 | 尺寸 |
|---|---|
| arrow_left.png | 16x16 |
| arrow_left_hover.png | 16x16 |
| arrow_right.png | 16x16 |
| arrow_right_hover.png | 16x16 |
| button_checked.png | 26x14 |
| button_checked_disabled.png | 26x14 |
| button_disabled.png | 16x8 |
| button_hover.png | 16x8 |
| button_normal.png | 16x8 |
| button_pressed.png | 16x8 |
| button_unchecked.png | 26x14 |
| button_unchecked_disabled.png | 26x14 |
| checked.png | 16x16 |
| checked_disabled.png | 16x16 |
| h_slidder_grabber.png | 13x11 |
| h_slidder_grabber_disabled.png | 13x11 |
| h_slidder_grabber_hover.png | 13x11 |
| inventory_cell.png | 16x16 |
| nine_path_bg.png | 16x16 |
| nine_path_bg_2.png | 16x16 |
| nine_path_focus.png | 8x8 |
| nine_path_panel.png | 16x16 |
| nine_path_panel_2.png | 16x16 |
| nine_path_panel_3.png | 16x16 |
| nine_path_panel_disabled.png | 16x16 |
| nine_path_panel_interior.png | 16x16 |
| radio_checked.png | 16x16 |
| radio_checked_disabled.png | 16x16 |
| radio_unchecked.png | 16x16 |
| radio_unchecked_disabled.png | 16x16 |
| slider_progress.png | 16x16 |
| slider_progress_hover.png | 16x16 |
| tab.png | 16x12 |
| tab_disabled.png | 16x12 |
| tab_hover.png | 16x12 |
| tab_selected.png | 16x12 |
| tab_unselected.png | 16x12 |
| unchecked.png | 16x16 |
| unchecked_disabled.png | 16x16 |
| v_slidder_grabber.png | 11x13 |
| v_slidder_grabber_disabled.png | 11x13 |
| v_slidder_grabber_hover.png | 11x13 |

### panels

13 種材質的 16x16 九宮格面板小圖：Wood 木頭、Wood2 到 Wood4、Bamboo 竹子、Metal 金屬、Metal2、Metal3、Dark 深色、Red 紅色、Map 地圖紙、Bubble 泡泡、Bocal 玻璃罐。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/ninja-adventure-ui/panels/`（後面接檔名）

共 13 個檔案，尺寸全部是 16x16。檔名：

Bamboo.png、Bocal.png、Bubble.png、Dark.png、Map.png、Metal.png、Metal2.png、Metal3.png、Red.png、Wood.png、Wood2.png、Wood3.png、Wood4.png

### gauge

Rect_ 開頭是長方形容器（背包、竹筒、瓶子、卷軸的底圖和彈藥圖示），Sphere_ 開頭是 32x32 的圓形容器底圖與前景，可以疊起來做圓形血量球。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/ninja-adventure-ui/gauge/`（後面接檔名）

| 檔名 | 尺寸 |
|---|---|
| Rect_Ammokunai.png | 22x10 |
| Rect_AmmoSkill.png | 22x10 |
| Rect_AmmoSpecial.png | 11x10 |
| Rect_BackgroundBag.png | 42x58 |
| Rect_BackgroundBamboo.png | 34x56 |
| Rect_BackgroundBottle.png | 32x63 |
| Rect_BackgroundScroll.png | 38x66 |
| Rect_BackgroundWood.png | 34x56 |
| Rect_Preview.png | 960x364 |
| Rect_ProgressHealth.png | 22x40 |
| Rect_ProgressWhite.png | 22x40 |
| Sphere_BackgroundBamboo.png | 32x32 |
| Sphere_BackgroundFlask.png | 32x32 |
| Sphere_BackgroundIron.png | 32x32 |
| Sphere_BackgroundIron2.png | 32x32 |
| Sphere_BackgroundMetal.png | 32x32 |
| Sphere_BackgroundRed.png | 32x32 |
| Sphere_BackgroundWood.png | 32x32 |
| Sphere_Over.png | 32x32 |
| Sphere_Preview.png | 680x352 |
| Sphere_ProgressBlack.png | 22x22 |
| Sphere_ProgressGreen.png | 22x22 |
| Sphere_ProgressHealth.png | 22x22 |
| Sphere_ProgressMana.png | 22x22 |
| Sphere_ProgressPurple.png | 22x22 |
| Sphere_ProgressWhite.png | 22x22 |
| Sphere_ProgressYellow.png | 22x22 |

### keys

Key 開頭是鍵盤按鍵（KeyA 到 KeyZ、Key0 到 Key9、KeySpace 空白鍵、KeyEnter、KeyShift、KeyUp、KeyDown、KeyLeft、KeyRight 方向鍵），Mouse 開頭是滑鼠與左右鍵，Gamepad 開頭是手把按鍵。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/ninja-adventure-ui/keys/`（後面接檔名）

| 檔名 | 尺寸 |
|---|---|
| GamepadButtonA.png | 16x15 |
| GamepadButtonB.png | 16x15 |
| GamepadButtonDown.png | 17x17 |
| GamepadButtonLB.png | 17x11 |
| GamepadButtonLeft.png | 17x17 |
| GamepadButtonLT.png | 17x13 |
| GamepadButtonMinus.png | 14x5 |
| GamepadButtonPlus.png | 14x13 |
| GamepadButtonRB.png | 17x11 |
| GamepadButtonRight.png | 17x17 |
| GamepadButtonRT.png | 17x13 |
| GamepadButtonUp.png | 17x17 |
| GamepadButtonX.png | 16x15 |
| GamepadButtonY.png | 16x15 |
| GamepadDPad.png | 15x14 |
| GamepadDPadDown.png | 15x15 |
| GamepadDPadLeft.png | 16x14 |
| GamepadDPadRight.png | 16x14 |
| GamepadDPadUp.png | 15x16 |
| GamepadJoystickLeft.png | 15x18 |
| GamepadJoystickLeftPressed.png | 15x22 |
| GamepadJoystickRight.png | 15x18 |
| GamepadJoystickRightPressed.png | 15x22 |
| GamepadSelect.png | 26x9 |
| GamepadStart.png | 26x9 |
| Key0.png | 13x13 |
| Key1.png | 13x13 |
| Key2.png | 13x13 |
| Key3.png | 13x13 |
| Key4.png | 13x13 |
| Key5.png | 13x13 |
| Key6.png | 13x13 |
| Key7.png | 13x13 |
| Key8.png | 13x13 |
| Key9.png | 13x13 |
| KeyA.png | 13x13 |
| KeyAlt.png | 20x13 |
| KeyB.png | 13x13 |
| KeyC.png | 13x13 |
| KeyCtrl.png | 26x13 |
| KeyD.png | 13x13 |
| KeyDelete.png | 20x13 |
| KeyDown.png | 13x13 |
| KeyE.png | 13x13 |
| KeyEnter.png | 17x17 |
| KeyEscape.png | 18x13 |
| KeyF.png | 13x13 |
| KeyF1.png | 14x13 |
| KeyF10.png | 14x13 |
| KeyF11.png | 14x13 |
| KeyF12.png | 14x13 |
| KeyF2.png | 14x13 |
| KeyF3.png | 14x13 |
| KeyF4.png | 14x13 |
| KeyF5.png | 14x13 |
| KeyF6.png | 14x13 |
| KeyF7.png | 14x13 |
| KeyF8.png | 14x13 |
| KeyF9.png | 14x13 |
| KeyG.png | 13x13 |
| KeyH.png | 13x13 |
| KeyI.png | 13x13 |
| KeyJ.png | 13x13 |
| KeyK.png | 13x13 |
| KeyL.png | 13x13 |
| KeyLeft.png | 13x13 |
| KeyM.png | 13x13 |
| KeyN.png | 13x13 |
| KeyO.png | 13x13 |
| KeyP.png | 13x13 |
| KeyQ.png | 13x13 |
| KeyR.png | 13x13 |
| KeyRight.png | 13x13 |
| KeyS.png | 13x13 |
| KeyShift.png | 30x13 |
| KeySpace.png | 33x13 |
| KeyT.png | 13x13 |
| KeyTab.png | 22x13 |
| KeyU.png | 13x13 |
| KeyUp.png | 13x13 |
| KeyV.png | 13x13 |
| KeyW.png | 13x13 |
| KeyX.png | 13x13 |
| KeyY.png | 13x13 |
| KeyZ.png | 13x13 |
| Mouse.png | 15x20 |
| MouseButtonLeft.png | 15x20 |
| MouseButtonMiddle.png | 15x20 |
| MouseButtonRight.png | 15x20 |
| MouseDisabled.png | 15x20 |
| MouseWheelDown.png | 15x20 |
| MouseWheelUp.png | 15x24 |
