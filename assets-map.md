# 可直接載入的素材對照表：場景地圖

這份清單裡的每個檔案都放在公開網址，可以在網頁遊戲中直接用網址載入，不需要另外下載。
全部是允許再散布的授權（各包授權寫在該段開頭）。網址規則：
`https://nan786521.github.io/game-dev-resources/assets/<素材包>/<路徑>`

使用方式：依每一組的說明挑檔案，完整網址＝該組的「網址開頭」＋檔名。跨網域載入已允許。
例如：`https://nan786521.github.io/game-dev-resources/assets/kenney-pixel-ui-pack/9-slice/colored/blue.png`

其他分類見索引：https://nan786521.github.io/game-dev-resources/assets.md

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

共 1 個檔案，尺寸全部是 968x526。檔名：

roguelike_sheet_transparent.png
