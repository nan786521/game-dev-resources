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

## Kenney RPG Urban Pack

- 作者：Kenney
- 授權：CC0（公眾領域，可商用，不需署名）
- 原始出處：https://opengameart.org/content/rpg-urban-pack
- 風格與用法：俯視角像素風現代都市，每格 16x16：柏油路與標線、人行道、廣場地磚、水池、紅色與橘色屋頂、門窗、紅綠燈與路燈、長椅、垃圾桶、樹木、公車與汽車、六個四方向的路人。

### objects

有名字的單張。地面（16x16，可平鋪）：grass 草地、pavement 灰色人行道、plaza_tile 米色廣場地磚、water 水、asphalt 柏油路。樹（16x32）：tree_green_tall 綠樹、tree_autumn_tall 橘色的樹、tree_small 是 16x16 的小樹。街道物件：hydrant 消防栓、barrel_red 紅色桶子、trash_can 垃圾桶、mailbox 藍色郵筒、traffic_cone 三角錐、bench 長椅、bench_wood 木長椅、barrier 紅白路障、crate 木箱、crate_apples 裝蘋果的木箱、parking_sign 地上的停車標誌、bike_sign 地上的腳踏車標誌。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/kenney-rpg-urban-pack/objects/`（後面接檔名）

| 檔名 | 尺寸 |
|---|---|
| asphalt.png | 16x16 |
| barrel_red.png | 16x16 |
| barrier.png | 16x16 |
| bench.png | 16x16 |
| bench_wood.png | 16x16 |
| bike_sign.png | 16x16 |
| crate.png | 16x16 |
| crate_apples.png | 16x16 |
| grass.png | 16x16 |
| hydrant.png | 16x16 |
| mailbox.png | 16x16 |
| parking_sign.png | 16x16 |
| pavement.png | 16x16 |
| plaza_tile.png | 16x16 |
| traffic_cone.png | 16x16 |
| trash_can.png | 16x16 |
| tree_autumn_tall.png | 16x32 |
| tree_green_tall.png | 16x32 |
| tree_small.png | 16x16 |
| water.png | 16x16 |

### people

六個 16x16 的路人，每人四張，檔名結尾是方向（down 面向下、left 左、up 上、right 右）：boy_green 綠衣男孩、girl_red 紅衣女孩、man_blue 藍髮男子、worker_helmet 戴安全帽的工人、man_bald 光頭男子、woman_dark 深色頭髮的女子。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/kenney-rpg-urban-pack/people/`（後面接檔名）

共 24 個檔案，尺寸全部是 16x16。檔名：

boy_green_down.png、boy_green_left.png、boy_green_right.png、boy_green_up.png、girl_red_down.png、girl_red_left.png、girl_red_right.png、girl_red_up.png、man_bald_down.png、man_bald_left.png、man_bald_right.png、man_bald_up.png、man_blue_down.png、man_blue_left.png、man_blue_right.png、man_blue_up.png、woman_dark_down.png、woman_dark_left.png、woman_dark_right.png、woman_dark_up.png、worker_helmet_down.png、worker_helmet_left.png、worker_helmet_right.png、worker_helmet_up.png

### people_walk

同樣六個人、四個方向，每個方向兩張走路的姿勢，檔名是「人物_方向_walk1」與「人物_方向_walk2」。和站立圖輪流顯示就是走路動畫。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/kenney-rpg-urban-pack/people_walk/`（後面接檔名）

共 48 個檔案，尺寸全部是 16x16。檔名：

boy_green_down_walk1.png、boy_green_down_walk2.png、boy_green_left_walk1.png、boy_green_left_walk2.png、boy_green_right_walk1.png、boy_green_right_walk2.png、boy_green_up_walk1.png、boy_green_up_walk2.png、girl_red_down_walk1.png、girl_red_down_walk2.png、girl_red_left_walk1.png、girl_red_left_walk2.png、girl_red_right_walk1.png、girl_red_right_walk2.png、girl_red_up_walk1.png、girl_red_up_walk2.png、man_bald_down_walk1.png、man_bald_down_walk2.png、man_bald_left_walk1.png、man_bald_left_walk2.png、man_bald_right_walk1.png、man_bald_right_walk2.png、man_bald_up_walk1.png、man_bald_up_walk2.png、man_blue_down_walk1.png、man_blue_down_walk2.png、man_blue_left_walk1.png、man_blue_left_walk2.png、man_blue_right_walk1.png、man_blue_right_walk2.png、man_blue_up_walk1.png、man_blue_up_walk2.png、woman_dark_down_walk1.png、woman_dark_down_walk2.png、woman_dark_left_walk1.png、woman_dark_left_walk2.png、woman_dark_right_walk1.png、woman_dark_right_walk2.png、woman_dark_up_walk1.png、woman_dark_up_walk2.png、worker_helmet_down_walk1.png、worker_helmet_down_walk2.png、worker_helmet_left_walk1.png、worker_helmet_left_walk2.png、worker_helmet_right_walk1.png、worker_helmet_right_walk2.png、worker_helmet_up_walk1.png、worker_helmet_up_walk2.png

### tiles

合圖切出來的全部 486 格，編號由左到右、由上到下，每列 27 格、共 18 列。大致位置：左上是草地與水池的邊緣接法；中間上方是人行道與廣場地磚；右上是紅色與橘色的屋頂和牆面；最右邊四欄是路人（每人佔 3 列，其中第 2、3 列是走路的姿勢）；左邊中段是路燈、紅綠燈、路障、長椅、攤位；中間是門、窗戶、樹；左下是柏油路與標線；右下是公車與汽車（多格拼成）。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/kenney-rpg-urban-pack/tiles/`（後面接檔名）

共 486 個檔案，尺寸全部是 16x16。檔名：

tile_0000.png、tile_0001.png、tile_0002.png、tile_0003.png、tile_0004.png、tile_0005.png、tile_0006.png、tile_0007.png、tile_0008.png、tile_0009.png、tile_0010.png、tile_0011.png、tile_0012.png、tile_0013.png、tile_0014.png、tile_0015.png、tile_0016.png、tile_0017.png、tile_0018.png、tile_0019.png、tile_0020.png、tile_0021.png、tile_0022.png、tile_0023.png、tile_0024.png、tile_0025.png、tile_0026.png、tile_0027.png、tile_0028.png、tile_0029.png、tile_0030.png、tile_0031.png、tile_0032.png、tile_0033.png、tile_0034.png、tile_0035.png、tile_0036.png、tile_0037.png、tile_0038.png、tile_0039.png、tile_0040.png、tile_0041.png、tile_0042.png、tile_0043.png、tile_0044.png、tile_0045.png、tile_0046.png、tile_0047.png、tile_0048.png、tile_0049.png、tile_0050.png、tile_0051.png、tile_0052.png、tile_0053.png、tile_0054.png、tile_0055.png、tile_0056.png、tile_0057.png、tile_0058.png、tile_0059.png、tile_0060.png、tile_0061.png、tile_0062.png、tile_0063.png、tile_0064.png、tile_0065.png、tile_0066.png、tile_0067.png、tile_0068.png、tile_0069.png、tile_0070.png、tile_0071.png、tile_0072.png、tile_0073.png、tile_0074.png、tile_0075.png、tile_0076.png、tile_0077.png、tile_0078.png、tile_0079.png、tile_0080.png、tile_0081.png、tile_0082.png、tile_0083.png、tile_0084.png、tile_0085.png、tile_0086.png、tile_0087.png、tile_0088.png、tile_0089.png、tile_0090.png、tile_0091.png、tile_0092.png、tile_0093.png、tile_0094.png、tile_0095.png、tile_0096.png、tile_0097.png、tile_0098.png、tile_0099.png、tile_0100.png、tile_0101.png、tile_0102.png、tile_0103.png、tile_0104.png、tile_0105.png、tile_0106.png、tile_0107.png、tile_0108.png、tile_0109.png、tile_0110.png、tile_0111.png、tile_0112.png、tile_0113.png、tile_0114.png、tile_0115.png、tile_0116.png、tile_0117.png、tile_0118.png、tile_0119.png、tile_0120.png、tile_0121.png、tile_0122.png、tile_0123.png、tile_0124.png、tile_0125.png、tile_0126.png、tile_0127.png、tile_0128.png、tile_0129.png、tile_0130.png、tile_0131.png、tile_0132.png、tile_0133.png、tile_0134.png、tile_0135.png、tile_0136.png、tile_0137.png、tile_0138.png、tile_0139.png、tile_0140.png、tile_0141.png、tile_0142.png、tile_0143.png、tile_0144.png、tile_0145.png、tile_0146.png、tile_0147.png、tile_0148.png、tile_0149.png、tile_0150.png、tile_0151.png、tile_0152.png、tile_0153.png、tile_0154.png、tile_0155.png、tile_0156.png、tile_0157.png、tile_0158.png、tile_0159.png、tile_0160.png、tile_0161.png、tile_0162.png、tile_0163.png、tile_0164.png、tile_0165.png、tile_0166.png、tile_0167.png、tile_0168.png、tile_0169.png、tile_0170.png、tile_0171.png、tile_0172.png、tile_0173.png、tile_0174.png、tile_0175.png、tile_0176.png、tile_0177.png、tile_0178.png、tile_0179.png、tile_0180.png、tile_0181.png、tile_0182.png、tile_0183.png、tile_0184.png、tile_0185.png、tile_0186.png、tile_0187.png、tile_0188.png、tile_0189.png、tile_0190.png、tile_0191.png、tile_0192.png、tile_0193.png、tile_0194.png、tile_0195.png、tile_0196.png、tile_0197.png、tile_0198.png、tile_0199.png、tile_0200.png、tile_0201.png、tile_0202.png、tile_0203.png、tile_0204.png、tile_0205.png、tile_0206.png、tile_0207.png、tile_0208.png、tile_0209.png、tile_0210.png、tile_0211.png、tile_0212.png、tile_0213.png、tile_0214.png、tile_0215.png、tile_0216.png、tile_0217.png、tile_0218.png、tile_0219.png、tile_0220.png、tile_0221.png、tile_0222.png、tile_0223.png、tile_0224.png、tile_0225.png、tile_0226.png、tile_0227.png、tile_0228.png、tile_0229.png、tile_0230.png、tile_0231.png、tile_0232.png、tile_0233.png、tile_0234.png、tile_0235.png、tile_0236.png、tile_0237.png、tile_0238.png、tile_0239.png、tile_0240.png、tile_0241.png、tile_0242.png、tile_0243.png、tile_0244.png、tile_0245.png、tile_0246.png、tile_0247.png、tile_0248.png、tile_0249.png、tile_0250.png、tile_0251.png、tile_0252.png、tile_0253.png、tile_0254.png、tile_0255.png、tile_0256.png、tile_0257.png、tile_0258.png、tile_0259.png、tile_0260.png、tile_0261.png、tile_0262.png、tile_0263.png、tile_0264.png、tile_0265.png、tile_0266.png、tile_0267.png、tile_0268.png、tile_0269.png、tile_0270.png、tile_0271.png、tile_0272.png、tile_0273.png、tile_0274.png、tile_0275.png、tile_0276.png、tile_0277.png、tile_0278.png、tile_0279.png、tile_0280.png、tile_0281.png、tile_0282.png、tile_0283.png、tile_0284.png、tile_0285.png、tile_0286.png、tile_0287.png、tile_0288.png、tile_0289.png、tile_0290.png、tile_0291.png、tile_0292.png、tile_0293.png、tile_0294.png、tile_0295.png、tile_0296.png、tile_0297.png、tile_0298.png、tile_0299.png、tile_0300.png、tile_0301.png、tile_0302.png、tile_0303.png、tile_0304.png、tile_0305.png、tile_0306.png、tile_0307.png、tile_0308.png、tile_0309.png、tile_0310.png、tile_0311.png、tile_0312.png、tile_0313.png、tile_0314.png、tile_0315.png、tile_0316.png、tile_0317.png、tile_0318.png、tile_0319.png、tile_0320.png、tile_0321.png、tile_0322.png、tile_0323.png、tile_0324.png、tile_0325.png、tile_0326.png、tile_0327.png、tile_0328.png、tile_0329.png、tile_0330.png、tile_0331.png、tile_0332.png、tile_0333.png、tile_0334.png、tile_0335.png、tile_0336.png、tile_0337.png、tile_0338.png、tile_0339.png、tile_0340.png、tile_0341.png、tile_0342.png、tile_0343.png、tile_0344.png、tile_0345.png、tile_0346.png、tile_0347.png、tile_0348.png、tile_0349.png、tile_0350.png、tile_0351.png、tile_0352.png、tile_0353.png、tile_0354.png、tile_0355.png、tile_0356.png、tile_0357.png、tile_0358.png、tile_0359.png、tile_0360.png、tile_0361.png、tile_0362.png、tile_0363.png、tile_0364.png、tile_0365.png、tile_0366.png、tile_0367.png、tile_0368.png、tile_0369.png、tile_0370.png、tile_0371.png、tile_0372.png、tile_0373.png、tile_0374.png、tile_0375.png、tile_0376.png、tile_0377.png、tile_0378.png、tile_0379.png、tile_0380.png、tile_0381.png、tile_0382.png、tile_0383.png、tile_0384.png、tile_0385.png、tile_0386.png、tile_0387.png、tile_0388.png、tile_0389.png、tile_0390.png、tile_0391.png、tile_0392.png、tile_0393.png、tile_0394.png、tile_0395.png、tile_0396.png、tile_0397.png、tile_0398.png、tile_0399.png、tile_0400.png、tile_0401.png、tile_0402.png、tile_0403.png、tile_0404.png、tile_0405.png、tile_0406.png、tile_0407.png、tile_0408.png、tile_0409.png、tile_0410.png、tile_0411.png、tile_0412.png、tile_0413.png、tile_0414.png、tile_0415.png、tile_0416.png、tile_0417.png、tile_0418.png、tile_0419.png、tile_0420.png、tile_0421.png、tile_0422.png、tile_0423.png、tile_0424.png、tile_0425.png、tile_0426.png、tile_0427.png、tile_0428.png、tile_0429.png、tile_0430.png、tile_0431.png、tile_0432.png、tile_0433.png、tile_0434.png、tile_0435.png、tile_0436.png、tile_0437.png、tile_0438.png、tile_0439.png、tile_0440.png、tile_0441.png、tile_0442.png、tile_0443.png、tile_0444.png、tile_0445.png、tile_0446.png、tile_0447.png、tile_0448.png、tile_0449.png、tile_0450.png、tile_0451.png、tile_0452.png、tile_0453.png、tile_0454.png、tile_0455.png、tile_0456.png、tile_0457.png、tile_0458.png、tile_0459.png、tile_0460.png、tile_0461.png、tile_0462.png、tile_0463.png、tile_0464.png、tile_0465.png、tile_0466.png、tile_0467.png、tile_0468.png、tile_0469.png、tile_0470.png、tile_0471.png、tile_0472.png、tile_0473.png、tile_0474.png、tile_0475.png、tile_0476.png、tile_0477.png、tile_0478.png、tile_0479.png、tile_0480.png、tile_0481.png、tile_0482.png、tile_0483.png、tile_0484.png、tile_0485.png

### sheet

432x288 的完整合圖，27 欄 x 18 列，每格 16x16、沒有間距。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/kenney-rpg-urban-pack/sheet/`（後面接檔名）

共 1 個檔案，尺寸全部是 432x288。檔名：

tilemap_packed.png

## Kenney Tiny Town

- 作者：Kenney
- 授權：CC0（公眾領域，可商用，不需署名）
- 原始出處：https://opengameart.org/content/tiny-town
- 風格與用法：俯視角像素風小鎮，每格 16x16，深色粗外框：草地、泥土路、樹、房屋屋頂與牆面、城牆、柵欄、水井、工具。和「迷你地城」是同一位作者同一套畫風。

### objects

有名字的單張。地面（16x16，可平鋪）：grass 草地、grass_detail 有小草的草地、grass_flowers 有花的草地、dirt 泥土地、stone_path 石頭路。植物：bush 灌木、sprout 幼苗、mushrooms 蘑菇、tree_small_green 與 tree_small_autumn 小樹，tree_green 與 tree_autumn 是 16x32 的高樹。建築：house_wood_grey_roof 灰屋頂木屋、house_stone_red_roof 紅屋頂石屋（都是 48x64），well 水井、sign 告示牌、beehive 蜂窩、target 箭靶。道具：key 鑰匙、bow 弓、arrow 箭、axe 斧頭、pickaxe 十字鎬、pitchfork 草叉、scythe 鐮刀、bomb 炸彈、log 木頭、bucket 空水桶、bucket_water 裝水的水桶。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/kenney-tiny-town/objects/`（後面接檔名）

| 檔名 | 尺寸 |
|---|---|
| arrow.png | 16x16 |
| axe.png | 16x16 |
| beehive.png | 16x16 |
| bomb.png | 16x16 |
| bow.png | 16x16 |
| bucket.png | 16x16 |
| bucket_water.png | 16x16 |
| bush.png | 16x16 |
| dirt.png | 16x16 |
| grass.png | 16x16 |
| grass_detail.png | 16x16 |
| grass_flowers.png | 16x16 |
| house_stone_red_roof.png | 48x64 |
| house_wood_grey_roof.png | 48x64 |
| key.png | 16x16 |
| log.png | 16x16 |
| mushrooms.png | 16x16 |
| pickaxe.png | 16x16 |
| pitchfork.png | 16x16 |
| scythe.png | 16x16 |
| sign.png | 16x16 |
| sprout.png | 16x16 |
| stone_path.png | 16x16 |
| target.png | 16x16 |
| tree_autumn.png | 16x32 |
| tree_green.png | 16x32 |
| tree_small_autumn.png | 16x16 |
| tree_small_green.png | 16x16 |
| well.png | 16x16 |

### tiles

合圖切出來的全部 132 格，編號由左到右、由上到下，每列 12 格。大致範圍：0 到 2 草地；3 到 11、15 到 23、27 到 35 各種樹木與樹叢（多格拼成）；12 到 14、24 到 26、36 到 38 是 3x3 的泥土地（周圍接草地）；39 到 42 泥土地的轉角；44 到 47、56 到 59、68 到 71、80 到 82 木柵欄；48 到 50、60 到 62 灰色屋頂；52 到 54、64 到 66 紅色屋頂；72 到 75、84 到 87 木屋牆面與門窗；76 到 79、88 到 91 石屋牆面與門窗；96 到 102、108 到 114、120 到 126 城牆與城門；其餘是工具與小物。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/kenney-tiny-town/tiles/`（後面接檔名）

共 132 個檔案，尺寸全部是 16x16。檔名：

tile_0000.png、tile_0001.png、tile_0002.png、tile_0003.png、tile_0004.png、tile_0005.png、tile_0006.png、tile_0007.png、tile_0008.png、tile_0009.png、tile_0010.png、tile_0011.png、tile_0012.png、tile_0013.png、tile_0014.png、tile_0015.png、tile_0016.png、tile_0017.png、tile_0018.png、tile_0019.png、tile_0020.png、tile_0021.png、tile_0022.png、tile_0023.png、tile_0024.png、tile_0025.png、tile_0026.png、tile_0027.png、tile_0028.png、tile_0029.png、tile_0030.png、tile_0031.png、tile_0032.png、tile_0033.png、tile_0034.png、tile_0035.png、tile_0036.png、tile_0037.png、tile_0038.png、tile_0039.png、tile_0040.png、tile_0041.png、tile_0042.png、tile_0043.png、tile_0044.png、tile_0045.png、tile_0046.png、tile_0047.png、tile_0048.png、tile_0049.png、tile_0050.png、tile_0051.png、tile_0052.png、tile_0053.png、tile_0054.png、tile_0055.png、tile_0056.png、tile_0057.png、tile_0058.png、tile_0059.png、tile_0060.png、tile_0061.png、tile_0062.png、tile_0063.png、tile_0064.png、tile_0065.png、tile_0066.png、tile_0067.png、tile_0068.png、tile_0069.png、tile_0070.png、tile_0071.png、tile_0072.png、tile_0073.png、tile_0074.png、tile_0075.png、tile_0076.png、tile_0077.png、tile_0078.png、tile_0079.png、tile_0080.png、tile_0081.png、tile_0082.png、tile_0083.png、tile_0084.png、tile_0085.png、tile_0086.png、tile_0087.png、tile_0088.png、tile_0089.png、tile_0090.png、tile_0091.png、tile_0092.png、tile_0093.png、tile_0094.png、tile_0095.png、tile_0096.png、tile_0097.png、tile_0098.png、tile_0099.png、tile_0100.png、tile_0101.png、tile_0102.png、tile_0103.png、tile_0104.png、tile_0105.png、tile_0106.png、tile_0107.png、tile_0108.png、tile_0109.png、tile_0110.png、tile_0111.png、tile_0112.png、tile_0113.png、tile_0114.png、tile_0115.png、tile_0116.png、tile_0117.png、tile_0118.png、tile_0119.png、tile_0120.png、tile_0121.png、tile_0122.png、tile_0123.png、tile_0124.png、tile_0125.png、tile_0126.png、tile_0127.png、tile_0128.png、tile_0129.png、tile_0130.png、tile_0131.png

### sheet

192x176 的完整合圖，12 欄 x 11 列，每格 16x16、沒有間距。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/kenney-tiny-town/sheet/`（後面接檔名）

共 1 個檔案，尺寸全部是 192x176。檔名：

tilemap_packed.png

## Ninja Adventure：地圖

- 作者：Pixel-boy 與 AAA
- 授權：CC0（公眾領域，可商用，不需署名）
- 原始出處：https://pixel-boy.itch.io/ninja-adventure-asset-pack
- 風格與用法：俯視角像素風地圖，每格 16x16：草地、沙漠、雪地、火山、水域的地形，日式村莊房屋、神殿、地城、室內地板，以及樹木岩石等自然物。多數是多格拼成的大型合圖。

### floor

五張 16x16 可無縫平鋪的地板：floor_grass 淺綠草地、floor_grass_dark 深綠草地、floor_sand 橘色沙地、floor_pink 粉紅色地面、floor_snow 雪地。從 TilesetField 切出來的。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/ninja-adventure-tilesets/floor/`（後面接檔名）

共 5 個檔案，尺寸全部是 16x16。檔名：

floor_grass.png、floor_grass_dark.png、floor_pink.png、floor_sand.png、floor_snow.png

### animated

單列橫排的動畫合圖：Flag_ 各色旗子、Waterfall_ 瀑布（Top 上、Middle 中、Bottom 下三段疊起來）、WaterRipples 水波、WaterMill 水車、MillPropeller 風車葉片、QuickSand 流沙、Plant 搖動的植物、ConveyorBelt 輸送帶（左中右三段）。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/ninja-adventure-tilesets/animated/`（後面接檔名）

| 檔名 | 尺寸 |
|---|---|
| ConveyorBelt_Left.png | 32x16 |
| ConveyorBelt_Middle.png | 32x16 |
| ConveyorBelt_Right.png | 32x16 |
| Flag_FlagBlack.png | 64x16 |
| Flag_FlagBlue.png | 64x16 |
| Flag_FlagBrown.png | 64x16 |
| Flag_FlagGray.png | 64x16 |
| Flag_FlagGreen.png | 64x16 |
| Flag_FlagRed.png | 64x16 |
| Flag_FlagWhite.png | 64x16 |
| Flag_FlagYellow.png | 64x16 |
| MillPropeller_MillPropeller_A.png | 256x64 |
| MillPropeller_MillPropeller_B.png | 256x64 |
| Plant.png | 64x16 |
| QuickSand.png | 256x32 |
| Waterfall_Bottom.png | 48x16 |
| Waterfall_Middle.png | 80x16 |
| Waterfall_Top.png | 80x16 |
| WaterMill_Watermill_A.png | 102x36 |
| WaterMill_Watermill_B.png | 102x36 |
| WaterRipples.png | 64x16 |
| WaterRipples_Purple.png | 64x16 |

### vehicles

Boat 小船 80x32、Sail 船帆、Crane 吊臂、FishNet 與 FishNetFull 漁網。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/ninja-adventure-tilesets/vehicles/`（後面接檔名）

| 檔名 | 尺寸 |
|---|---|
| Boat.png | 80x32 |
| Crane.png | 33x36 |
| FishNet.png | 33x25 |
| FishNetFull.png | 33x25 |
| Sail.png | 30x43 |

### tilesets

每張是多格拼成的大圖，每格 16x16：TilesetField 五種顏色的地面與邊緣、TilesetFloor 與 TilesetFloorB 各種地板與邊緣接法、TilesetNature 樹木岩石花草、TilesetHouse 日式房屋與攤位、TilesetWater 水域與橋、TilesetDesert 沙漠建築與棕櫚樹、TilesetTemple 神殿、TilesetDungeon 地城機關、TilesetVolcano 與 TilesetVolcan 火山、TilesetRelief 與 TilesetReliefDetail 懸崖高低差與梯子、TilesetVillageAbandoned 荒廢村莊、TilesetTowers 塔、TilesetWorldMap 世界地圖用的小圖示、TilesetElement 家具與雜物、TilesetBed 床、TilesetCamp 營地與帳篷、TilesetHole 坑洞、TilesetLogic 機關符號、Pipes 水管、Interior 開頭是室內地板、牆面與擺設。

網址開頭：`https://nan786521.github.io/game-dev-resources/assets/ninja-adventure-tilesets/tilesets/`（後面接檔名）

| 檔名 | 尺寸 |
|---|---|
| InteriorElements.png | 144x48 |
| InteriorInteriorFloor.png | 352x272 |
| InteriorWallSimple.png | 160x176 |
| Pipes.png | 240x48 |
| TilesetBed.png | 224x192 |
| TilesetCamp.png | 368x144 |
| TilesetDesert.png | 320x192 |
| TilesetDungeon.png | 192x64 |
| TilesetElement.png | 256x240 |
| TilesetField.png | 80x240 |
| TilesetFloor.png | 352x417 |
| TilesetFloorB.png | 176x112 |
| TilesetFloorDetail.png | 256x80 |
| TilesetHole.png | 176x80 |
| TilesetHouse.png | 528x368 |
| TilesetLogic.png | 128x160 |
| TilesetNature.png | 384x336 |
| TilesetRelief.png | 320x192 |
| TilesetReliefDetail.png | 192x192 |
| TilesetTemple.png | 320x240 |
| TilesetTowers.png | 384x96 |
| TilesetVillageAbandoned.png | 320x192 |
| TilesetVolcan.png | 192x80 |
| TilesetVolcano.png | 512x272 |
| TilesetWater.png | 448x272 |
| TilesetWorldMap.png | 480x384 |
