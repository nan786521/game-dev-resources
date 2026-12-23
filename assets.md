# 可直接載入的素材對照表

這份清單裡的每個檔案都放在公開網址，可以在網頁遊戲中直接用網址載入，不需要另外下載。
全部是允許再散布的授權（各包授權寫在該段開頭）。網址規則：
`https://nan786521.github.io/game-dev-resources/assets/<素材包>/<路徑>`

使用方式：依每一組的說明挑檔案，完整網址＝該組的「網址開頭」＋檔名。跨網域載入已允許。
例如：`https://nan786521.github.io/game-dev-resources/assets/kenney-pixel-ui-pack/9-slice/colored/blue.png`

## Free Pixel Effects Pack

- 作者：CodeManu（與 Davit Masia），用 Pixel FX Designer 製作
- 授權：CC0（公眾領域，可商用，不需署名）
- 原始出處：https://opengameart.org/content/free-pixel-effects-pack
- 風格與用法：20 組像素風魔法與火焰特效動畫，透明底。每格固定 100x100，由左到右、由上到下依序播放；最後一列可能沒排滿，所以要照下面寫的「共幾格」播放，不要播到空白格。建議每秒 20 到 30 格。

### sheets

各檔內容（「循環」表示適合重複播放，其餘適合播一次）：01_magicspell.png＝紫白色魔法彈命中，每列 9 格、共 75 格；02_magic8.png＝粉紫色 8 字形魔法環（循環），每列 8 格、共 61 格；03_bluefire.png＝藍色火焰斜向噴射（循環），每列 8 格、共 61 格；04_casting.png＝藍白色施法聚氣，每列 9 格、共 73 格；05_magickahit.png＝青白色魔法命中後上升消散，每列 7 格、共 41 格；06_flamelash.png＝橘色火焰環繞後散開，每列 7 格、共 46 格；07_firespin.png＝橘色火環旋轉（循環），每列 8 格、共 61 格；08_protectioncircle.png＝白綠粉色防護圈（循環），每列 8 格、共 61 格；09_brightfire.png＝小型明亮火把火焰（循環），每列 8 格、共 61 格；10_weaponhit.png＝白色圓形衝擊波擴散，適合武器命中，每列 6 格、共 31 格；11_fire.png＝橘色火焰（循環），每列 8 格、共 61 格；12_nebula.png＝藍白色冰晶星雲爆發（循環），每列 8 格、共 61 格；13_vortex.png＝紅色漩渦（循環），每列 8 格、共 61 格；14_phantom.png＝白色四芒旋轉幽影（循環），每列 8 格、共 61 格；15_loading.png＝綠色讀取圈（循環），每列 11 格、共 121 格；16_sunburn.png＝橘黃色太陽火球（循環），每列 8 格、共 61 格；17_felspell.png＝黃綠色邪能魔法陣（循環），每列 10 格、共 91 格；18_midnight.png＝藍紫色幽火（循環），每列 8 格、共 61 格；19_freezing.png＝青白色雪花冰凍漩渦（循環），每列 10 格、共 86 格；20_magicbubbles.png＝彩色魔法泡泡飄散，每列 8 格、共 61 格。標示循環與否、以及特效的中文描述是看圖判斷的。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/codemanu-pixel-effects/sheets/`（後面接檔名）

| 檔名 | 尺寸 |
|---|---|
| 01_magicspell.png | 900x900 |
| 02_magic8.png | 800x800 |
| 03_bluefire.png | 800x800 |
| 04_casting.png | 900x900 |
| 05_magickahit.png | 700x700 |
| 06_flamelash.png | 700x700 |
| 07_firespin.png | 800x800 |
| 08_protectioncircle.png | 800x800 |
| 09_brightfire.png | 800x800 |
| 10_weaponhit.png | 600x600 |
| 11_fire.png | 800x800 |
| 12_nebula.png | 800x800 |
| 13_vortex.png | 800x800 |
| 14_phantom.png | 800x800 |
| 15_loading.png | 1100x1100 |
| 16_sunburn.png | 800x800 |
| 17_felspell.png | 1000x1000 |
| 18_midnight.png | 800x800 |
| 19_freezing.png | 1000x1000 |
| 20_magicbubbles.png | 800x800 |

## Kenney Particle Pack

- 作者：Kenney（www.kenney.nl）
- 授權：CC0（公眾領域，可商用，不需署名）
- 原始出處：https://opengameart.org/content/particle-pack-80-sprites
- 風格與用法：80 張 512x512 的白色粒子貼圖，非像素風，給粒子系統當貼圖用。圖是黑底白圖（不透明），必須用加亮混合才不會看到黑底；用程式染色（tint）就能變成任何顏色，疊加時建議用加亮混合（additive，canvas 的 globalCompositeOperation = 'lighter'）。每張約 20 到 100 KB，只載入要用的。

### png

依檔名開頭分類：circle 圓環與光點、dirt 碎屑、fire 與 flame 火焰、flare 鏡頭光暈、light 柔光圓斑、magic 魔法陣與符文圈、muzzle 槍口火光、scorch 爆炸焦痕、scratch 與 slash 刀光爪痕、smoke 煙霧、spark 電光閃電、star 星芒閃光、symbol 愛心與星星圖案、trace 直線光軌、twirl 旋渦、window 窗格光影。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/kenney-particle-pack/png/`（後面接檔名）

| 檔名 | 尺寸 |
|---|---|
| circle_01.png | 512x512 |
| circle_02.png | 512x512 |
| circle_03.png | 512x512 |
| circle_04.png | 512x512 |
| circle_05.png | 512x512 |
| dirt_01.png | 512x512 |
| dirt_02.png | 512x512 |
| dirt_03.png | 512x512 |
| fire_01.png | 512x512 |
| fire_02.png | 512x512 |
| flame_01.png | 512x512 |
| flame_02.png | 512x512 |
| flame_03.png | 512x512 |
| flame_04.png | 512x512 |
| flame_05.png | 512x512 |
| flame_06.png | 512x512 |
| flare_01.png | 512x512 |
| light_01.png | 512x512 |
| light_02.png | 512x512 |
| light_03.png | 512x512 |
| magic_01.png | 512x512 |
| magic_02.png | 512x512 |
| magic_03.png | 512x512 |
| magic_04.png | 512x512 |
| magic_05.png | 512x512 |
| muzzle_01.png | 512x512 |
| muzzle_02.png | 512x512 |
| muzzle_03.png | 512x512 |
| muzzle_04.png | 512x512 |
| muzzle_05.png | 512x512 |
| scorch_01.png | 512x512 |
| scorch_02.png | 512x512 |
| scorch_03.png | 512x512 |
| scratch_01.png | 512x512 |
| slash_01.png | 512x512 |
| slash_02.png | 512x512 |
| slash_03.png | 512x512 |
| slash_04.png | 512x512 |
| smoke_01.png | 512x512 |
| smoke_02.png | 512x512 |
| smoke_03.png | 512x512 |
| smoke_04.png | 512x512 |
| smoke_05.png | 512x512 |
| smoke_06.png | 512x512 |
| smoke_07.png | 512x512 |
| smoke_08.png | 512x512 |
| smoke_09.png | 512x512 |
| smoke_10.png | 512x512 |
| spark_01.png | 512x512 |
| spark_02.png | 512x512 |
| spark_03.png | 512x512 |
| spark_04.png | 512x512 |
| spark_05.png | 512x512 |
| spark_06.png | 512x512 |
| spark_07.png | 512x512 |
| star_01.png | 512x512 |
| star_02.png | 512x512 |
| star_03.png | 512x512 |
| star_04.png | 512x512 |
| star_05.png | 512x512 |
| star_06.png | 512x512 |
| star_07.png | 512x512 |
| star_08.png | 512x512 |
| star_09.png | 512x512 |
| symbol_01.png | 512x512 |
| symbol_02.png | 512x512 |
| trace_01.png | 512x512 |
| trace_02.png | 512x512 |
| trace_03.png | 512x512 |
| trace_04.png | 512x512 |
| trace_05.png | 512x512 |
| trace_06.png | 512x512 |
| trace_07.png | 512x512 |
| twirl_01.png | 512x512 |
| twirl_02.png | 512x512 |
| twirl_03.png | 512x512 |
| window_01.png | 512x512 |
| window_02.png | 512x512 |
| window_03.png | 512x512 |
| window_04.png | 512x512 |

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

| 檔名 | 尺寸 |
|---|---|
| blue.png | 48x48 |
| blue_pressed.png | 48x48 |
| green.png | 48x48 |
| green_pressed.png | 48x48 |
| grey.png | 48x48 |
| grey_pressed.png | 48x48 |
| red.png | 48x48 |
| red_pressed.png | 48x48 |
| yellow.png | 48x48 |
| yellow_pressed.png | 48x48 |

### 9-slice/outline

淺灰底加彩色外框的面板或按鈕。顏色為 blue（藍）、green（綠）、red（實際偏橘紅）、yellow（黃）。無後綴＝一般狀態，_pressed＝按下狀態。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/kenney-pixel-ui-pack/9-slice/outline/`（後面接檔名）

| 檔名 | 尺寸 |
|---|---|
| blue.png | 48x48 |
| blue_pressed.png | 48x48 |
| green.png | 48x48 |
| green_pressed.png | 48x48 |
| red.png | 48x48 |
| red_pressed.png | 48x48 |
| yellow.png | 48x48 |
| yellow_pressed.png | 48x48 |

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

| 檔名 | 尺寸 |
|---|---|
| uipack_sheet_transparent.png | 538x592 |

### （根目錄）

preview＝整包預覽圖，只供人看，遊戲中不要使用。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/kenney-pixel-ui-pack/`（後面接檔名）

| 檔名 | 尺寸 |
|---|---|
| preview.png | 918x515 |

## Kenney Roguelike/RPG Pack

- 作者：Kenney Vleugels（www.kenney.nl），協力 Lynn Evers
- 授權：CC0（公眾領域，可商用，不需署名）
- 原始出處：https://opengameart.org/content/roguelikerpg-pack-1700-tiles
- 風格與用法：俯視角像素風地圖磚塊，每格 16x16。適合 RPG 城鎮、野外、室內地圖。放大顯示時請關閉平滑化（最近鄰縮放）以保持像素銳利。

### tiles

已從合圖切好的常用單張磚塊，可直接使用。floor_＊＝可無縫平鋪的純色地板（brown 泥土、grey 石板、beige 沙地、green 草地、orange 紅土、teal 水面或青色地板）。tree_small_＊＝一格高的小樹（green 綠、autumn 秋天橘、dark 深綠、pine 松樹）。tree_tall_＊＝兩格高的大樹（16x32）。bush＝灌木，cactus＝仙人掌，dead_tree＝枯樹，flower_＊＝花。樹與植物為透明底，要疊在地板上。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/kenney-roguelike-rpg-pack/tiles/`（後面接檔名）

| 檔名 | 尺寸 |
|---|---|
| bush.png | 16x16 |
| cactus.png | 16x16 |
| dead_tree.png | 16x16 |
| floor_beige.png | 16x16 |
| floor_brown.png | 16x16 |
| floor_green.png | 16x16 |
| floor_grey.png | 16x16 |
| floor_orange.png | 16x16 |
| floor_teal.png | 16x16 |
| flower_blue.png | 16x16 |
| flower_purple.png | 16x16 |
| flower_red.png | 16x16 |
| tree_small_autumn.png | 16x16 |
| tree_small_dark.png | 16x16 |
| tree_small_green.png | 16x16 |
| tree_small_pine.png | 16x16 |
| tree_tall_autumn.png | 16x32 |
| tree_tall_dark.png | 16x32 |
| tree_tall_green.png | 16x32 |
| tree_tall_pine.png | 16x32 |

### spritesheet

整包 1700 多個磚塊的合圖（透明底，968x526，57 欄 x 31 列）。每格 16x16，格間間隔 1px，所以第 c 欄第 r 列（從 0 算）的左上角座標是 x = c*17、y = r*17。大致分區：左上是水域與地形邊緣，左側是草地泥土沙地的地形接邊，中間偏下是房屋牆面與屋頂，上方是家具、門、窗、旗幟，左下（第 25 到 30 列、第 0 到 17 欄）是六種顏色的地板，第 9 到 11 列、第 13 到 30 欄是樹木與植物。分區為目視整理，使用前請實際裁切確認。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/kenney-roguelike-rpg-pack/spritesheet/`（後面接檔名）

| 檔名 | 尺寸 |
|---|---|
| roguelike_sheet_transparent.png | 968x526 |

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

## Nidhoggn Backgrounds（RPG 戰鬥背景）

- 作者：Nidhoggn
- 授權：CC0（公眾領域，可商用，不需署名）
- 原始出處：https://opengameart.org/content/backgrounds-3
- 風格與用法：手繪風格的 RPG 戰鬥背景，每張 1104x621（約 16:9），前景留有大片空地可擺放角色與敵人。

### （根目錄）

檔名即場景：forest 森林、snow 雪地、desert 沙漠、desert_market 沙漠市集、cave 洞穴、autumn_yellow 黃色秋林、autumn_red 紅色秋林、dungeon 石磚地城（牆上有火把）、arena 競技場、meadow 草原。每張約 400 到 730 KB，建議只載入當下要用的那張。檔名為方便辨識重新命名過，原始檔名是 battleback1 到 battleback10。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/nidhoggn-backgrounds/`（後面接檔名）

| 檔名 | 尺寸 |
|---|---|
| battleback01_forest.png | 1104x621 |
| battleback02_snow.png | 1104x621 |
| battleback03_desert.png | 1104x621 |
| battleback04_desert_market.png | 1104x621 |
| battleback05_cave.png | 1104x621 |
| battleback06_autumn_yellow.png | 1104x621 |
| battleback07_autumn_red.png | 1104x621 |
| battleback08_dungeon.png | 1104x621 |
| battleback09_arena.png | 1104x621 |
| battleback10_meadow.png | 1104x621 |

## Puny Characters

- 作者：Shade
- 授權：CC0（公眾領域，可商用，不需署名）
- 原始出處：https://opengameart.org/content/puny-characters
- 風格與用法：復古 RPG 像素小人，八方向動畫。角色畫在 32x32 的格子裡，實際身體約佔 16x16。放大顯示時請用最近鄰縮放。

### characters

每個角色一張 768x256 的動畫合圖，24 欄 x 8 列，每格 32x32。每一列是一個面向（共八方向，第 1 列為面向正面），同一列由左到右依序是：待機、行走、揮劍、射箭、法杖攻擊、投擲、受傷（全白閃爍）、死亡（倒地）。各動畫佔幾格原作者沒有寫明，使用前請實際裁切確認；最保險的做法是先用每列最左邊一格當站立圖。職業與配色見檔名：Warrior 戰士、Soldier 士兵、Archer 弓箭手、Mage 法師，Character-Base 是沒穿裝備的基本體型。Slime.png 是史萊姆敵人，480x32，15 格橫排，每格 32x32，由左到右為待機彈跳、受傷、死亡碎裂。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/puny-characters/characters/`（後面接檔名）

| 檔名 | 尺寸 |
|---|---|
| Archer-Green.png | 768x256 |
| Archer-Purple.png | 768x256 |
| Character-Base.png | 768x256 |
| Mage-Cyan.png | 768x256 |
| Mage-Red.png | 768x256 |
| Slime.png | 480x32 |
| Soldier-Blue.png | 768x256 |
| Soldier-Red.png | 768x256 |
| Soldier-Yellow.png | 768x256 |
| Warrior-Blue.png | 768x256 |
| Warrior-Red.png | 768x256 |

### environment

四張 16x16 的俯視角地面磚塊：Grass1、Grass2 草地，Dirt 泥土，Tree 樹。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/puny-characters/environment/`（後面接檔名）

| 檔名 | 尺寸 |
|---|---|
| Dirt.png | 16x16 |
| Grass1.png | 16x16 |
| Grass2.png | 16x16 |
| Tree.png | 16x16 |
