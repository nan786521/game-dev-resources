# 可直接載入的素材對照表：特效

這份清單裡的每個檔案都放在公開網址，可以在網頁遊戲中直接用網址載入，不需要另外下載。
全部是允許再散布的授權（各包授權寫在該段開頭）。網址規則：
`https://nan786521.github.io/game-dev-resources/assets/<素材包>/<路徑>`

使用方式：依每一組的說明挑檔案，完整網址＝該組的「網址開頭」＋檔名。跨網域載入已允許。
例如：`https://nan786521.github.io/game-dev-resources/assets/kenney-pixel-ui-pack/9-slice/colored/blue.png`

其他分類見索引：https://nan786521.github.io/game-dev-resources/assets.md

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

共 80 個檔案，尺寸全部是 512x512。檔名：

circle_01.png、circle_02.png、circle_03.png、circle_04.png、circle_05.png、dirt_01.png、dirt_02.png、dirt_03.png、fire_01.png、fire_02.png、flame_01.png、flame_02.png、flame_03.png、flame_04.png、flame_05.png、flame_06.png、flare_01.png、light_01.png、light_02.png、light_03.png、magic_01.png、magic_02.png、magic_03.png、magic_04.png、magic_05.png、muzzle_01.png、muzzle_02.png、muzzle_03.png、muzzle_04.png、muzzle_05.png、scorch_01.png、scorch_02.png、scorch_03.png、scratch_01.png、slash_01.png、slash_02.png、slash_03.png、slash_04.png、smoke_01.png、smoke_02.png、smoke_03.png、smoke_04.png、smoke_05.png、smoke_06.png、smoke_07.png、smoke_08.png、smoke_09.png、smoke_10.png、spark_01.png、spark_02.png、spark_03.png、spark_04.png、spark_05.png、spark_06.png、spark_07.png、star_01.png、star_02.png、star_03.png、star_04.png、star_05.png、star_06.png、star_07.png、star_08.png、star_09.png、symbol_01.png、symbol_02.png、trace_01.png、trace_02.png、trace_03.png、trace_04.png、trace_05.png、trace_06.png、trace_07.png、twirl_01.png、twirl_02.png、twirl_03.png、window_01.png、window_02.png、window_03.png、window_04.png
