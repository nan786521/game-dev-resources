"""由 data/resources.json 產生 index.html 與 resources.md。只用標準函式庫。"""
import html
import json
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "nan786521/game-dev-resources"
SITE = "https://nan786521.github.io/game-dev-resources"

# 分類代碼 → 顯示名稱（順序即頁面順序）
CATEGORIES = {
    "vfx": "特效",
    "character": "角色人物",
    "ui": "介面",
    "map": "場景地圖",
    "battle-bg": "戰鬥背景與遠景",
    "tool": "工具",
    "other": "其他",
}

INTRO = (
    "這是一份遊戲開發可用的免費資源清單，依分類列出名稱、網址、內容、授權與適用引擎。"
    "授權以各資源原站最新說明為準，使用前請回原站確認。"
    "「已試用」欄為「否」的項目只是候選，尚未實際驗證。"
    "「來源」欄為「自動」的項目由程式自動整理，內容未經人工確認。"
)


def load():
    items = json.loads((ROOT / "data" / "resources.json").read_text(encoding="utf-8"))
    return [i for i in items if i.get("category") in CATEGORIES]


def grouped(items):
    for code, label in CATEGORIES.items():
        rows = sorted((i for i in items if i["category"] == code), key=lambda i: i["name"].lower())
        if rows:
            yield code, label, rows


def build_md(items):
    out = ["# 遊戲開發資源清單", "", INTRO, "", f"共 {len(items)} 筆。", ""]
    for _, label, rows in grouped(items):
        out += [f"## {label}", "", "| 名稱 | 網址 | 內容 | 授權 | 適用引擎 | 查證日期 | 已試用 | 來源 |", "|---|---|---|---|---|---|---|---|"]
        for i in rows:
            cells = [i["name"], i["url"], i["summary"], i["license"], i["engine"], i["checked"],
                     "是" if i.get("tried") else "否", "自動" if i.get("source") == "auto" else "人工"]
            out.append("| " + " | ".join(str(c).replace("|", "／").replace("\n", " ") for c in cells) + " |")
        out.append("")
    return "\n".join(out)


def build_html(items):
    e = html.escape
    parts = []
    for code, label, rows in grouped(items):
        trs = []
        for i in rows:
            trs.append(
                "<tr>"
                f'<td><a href="{e(i["url"], quote=True)}" rel="noopener">{e(i["name"])}</a><br><small>{e(i["url"])}</small></td>'
                f'<td>{e(i["summary"])}</td><td>{e(i["license"])}</td><td>{e(i["engine"])}</td>'
                f'<td>{e(i["checked"])}</td><td>{"是" if i.get("tried") else "否"}</td>'
                f'<td>{"自動" if i.get("source") == "auto" else "人工"}</td>'
                "</tr>"
            )
        parts.append(
            f'<section id="{code}"><h2>{e(label)}（{len(rows)}）</h2>'
            "<table><thead><tr><th>名稱與網址</th><th>內容</th><th>授權</th><th>適用引擎</th>"
            "<th>查證日期</th><th>已試用</th><th>來源</th></tr></thead><tbody>"
            + "".join(trs) + "</tbody></table></section>"
        )
    nav = " · ".join(f'<a href="#{c}">{e(l)}</a>' for c, l, _ in grouped(items))
    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>遊戲開發資源清單</title>
<meta name="description" content="遊戲開發可用的免費特效、角色、介面、地圖資源與工具清單，含授權與適用引擎。">
<style>
:root {{ color-scheme: light dark; }}
body {{ font-family: system-ui, "Noto Sans TC", "Microsoft JhengHei", sans-serif; line-height: 1.6; max-width: 1100px; margin: 0 auto; padding: 1rem; }}
h1 {{ margin-bottom: .2rem; }}
table {{ border-collapse: collapse; width: 100%; font-size: .92rem; }}
th, td {{ border: 1px solid #8884; padding: .4rem .5rem; text-align: left; vertical-align: top; }}
th {{ background: #8882; white-space: nowrap; }}
small {{ opacity: .7; word-break: break-all; }}
.actions a {{ display: inline-block; margin: .3rem .5rem .3rem 0; padding: .45rem .9rem; border: 1px solid #888; border-radius: .4rem; text-decoration: none; }}
section {{ overflow-x: auto; }}
</style>
</head>
<body>
<h1>遊戲開發資源清單</h1>
<p>{e(INTRO)}</p>
<p>共 {len(items)} 筆。分類：{nav}</p>
<p class="actions">
<a href="https://github.com/{REPO}/issues/new?template=add-resource.yml">新增資源</a>
<a href="https://github.com/{REPO}/actions/workflows/check-links.yml">檢查全部連結</a>
<a href="resources.md">純文字版</a>
<a href="assets.md">可直接載入的素材對照表</a>
</p>
{"".join(parts)}
</body>
</html>
"""


def png_size(path):
    """讀 PNG 檔頭取得寬高。"""
    with open(path, "rb") as f:
        head = f.read(24)
    return struct.unpack(">II", head[16:24]) if head[:8] == b"\x89PNG\r\n\x1a\n" else (0, 0)


def build_assets_md():
    """掃 assets/*/pack.json，產生可直接用網址載入的素材對照表。"""
    out = [
        "# 可直接載入的素材對照表", "",
        "這份清單裡的每個檔案都放在公開網址，可以在網頁遊戲中直接用網址載入，不需要另外下載。",
        "全部是允許再散布的授權（各包授權寫在該段開頭）。網址規則：",
        f"`{SITE}/assets/<素材包>/<路徑>`", "",
        "使用方式：依每一組的說明挑檔案，完整網址＝該組的「網址開頭」＋檔名。跨網域載入已允許。",
        f"例如：`{SITE}/assets/kenney-pixel-ui-pack/9-slice/colored/blue.png`", "",
    ]
    total = 0
    for meta_path in sorted((ROOT / "assets").glob("*/pack.json")):
        pack = json.loads(meta_path.read_text(encoding="utf-8"))
        base = meta_path.parent
        out += [f"## {pack['name']}", "", f"- 作者：{pack['author']}", f"- 授權：{pack['license']}",
                f"- 原始出處：{pack['source']}", f"- 風格與用法：{pack['style']}", ""]
        for g in pack["groups"]:
            folder = base / g["dir"] if g["dir"] else base
            files = sorted(p for p in folder.glob("*.png"))
            if not files:
                continue
            base_url = f"{SITE}/{folder.relative_to(ROOT).as_posix()}/"
            out += [f"### {g['dir'] or '（根目錄）'}", "", g["about"], "",
                    f"網址開頭：`{base_url}`（後面接檔名）", "", "| 檔名 | 尺寸 |", "|---|---|"]
            for p in files:
                w, h = png_size(p)
                out.append(f"| {p.name} | {w}x{h} |")
                total += 1
            out.append("")
    return "\n".join(out), total


def main():
    items = load()
    (ROOT / "resources.md").write_text(build_md(items), encoding="utf-8", newline="\n")
    (ROOT / "index.html").write_text(build_html(items), encoding="utf-8", newline="\n")
    assets_md, n = build_assets_md()
    (ROOT / "assets.md").write_text(assets_md, encoding="utf-8", newline="\n")
    print(f"已產生 index.html 與 resources.md，共 {len(items)} 筆；assets.md 共 {n} 個檔案")


if __name__ == "__main__":
    main()
