"""由 data/resources.json 產生 index.html 與 resources.md，並由 assets/ 產生素材對照表。只用標準函式庫。"""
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
    "audio": "音效",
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
<a href="pick.html">素材挑選頁（看圖挑、一鍵複製給 AI Studio）</a>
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


# 素材分類代碼 → 顯示名稱（順序即索引頁順序）
ASSET_CATEGORIES = {
    "ui": "介面",
    "icon": "圖示",
    "character": "角色人物",
    "monster": "怪物與地城",
    "map": "場景地圖",
    "battle-bg": "戰鬥背景與遠景",
    "vfx": "特效",
    "card": "撲克牌與桌遊",
    "audio": "音效",
}
ASSET_EXTS = (".png", ".mp3")

ASSET_HOWTO = [
    "這份清單裡的每個檔案都放在公開網址，可以在網頁遊戲中直接用網址載入，不需要另外下載。",
    "全部是允許再散布的授權（各包授權寫在該段開頭）。網址規則：",
    f"`{SITE}/assets/<素材包>/<路徑>`", "",
    "使用方式：依每一組的說明挑檔案，完整網址＝該組的「網址開頭」＋檔名。跨網域載入已允許。",
    f"例如：`{SITE}/assets/kenney-pixel-ui-pack/9-slice/colored/blue.png`", "",
]


def pack_section(meta_path):
    """單一素材包的段落；回傳（文字行, 檔案數）。"""
    pack = json.loads(meta_path.read_text(encoding="utf-8"))
    base = meta_path.parent
    out = [f"## {pack['name']}", "", f"- 作者：{pack['author']}", f"- 授權：{pack['license']}",
           f"- 原始出處：{pack['source']}", f"- 風格與用法：{pack['style']}", ""]
    count = 0
    for g in pack["groups"]:
        folder = base / g["dir"] if g["dir"] else base
        files = sorted(p for p in folder.iterdir() if p.suffix.lower() in ASSET_EXTS)
        if not files:
            continue
        base_url = f"{SITE}/{folder.relative_to(ROOT).as_posix()}/"
        out += [f"### {g['dir'] or '（根目錄）'}", "", g["about"], "",
                f"網址開頭：`{base_url}`（後面接檔名）", ""]
        sizes = {p: png_size(p) for p in files if p.suffix.lower() == ".png"}
        if len(sizes) == len(files) and len(set(sizes.values())) > 1:
            # 尺寸不一：逐檔列出尺寸
            out += ["| 檔名 | 尺寸 |", "|---|---|"]
            out += [f"| {p.name} | {w}x{h} |" for p, (w, h) in sizes.items()]
        else:
            # 尺寸相同或是音效：只列檔名，省篇幅
            if sizes:
                w, h = next(iter(sizes.values()))
                out.append(f"共 {len(files)} 個檔案，尺寸全部是 {w}x{h}。檔名：")
            else:
                out.append(f"共 {len(files)} 個檔案。檔名：")
            out += ["", "、".join(p.name for p in files)]
        out.append("")
        count += len(files)
    return pack, out, count


def build_assets():
    """掃 assets/*/pack.json，產生索引 assets.md 與各分類的 assets-<分類>.md。"""
    by_cat = {c: [] for c in ASSET_CATEGORIES}
    for meta_path in sorted((ROOT / "assets").glob("*/pack.json")):
        pack, lines, count = pack_section(meta_path)
        by_cat[pack["category"]].append((pack, lines, count))
    index = ["# 可直接載入的素材對照表（索引）", ""] + ASSET_HOWTO + [
        f"想看圖挑選、只複製需要的幾個檔案，請用素材挑選頁：{SITE}/pick.html", "",
        "素材依分類拆成多份對照表，每份都可以單獨使用。需要哪一類，就讀那一份：", "",
        "| 分類 | 對照表網址 | 檔案數 | 收錄的素材包 |", "|---|---|---|---|"]
    pages, total = {}, 0
    for cat, label in ASSET_CATEGORIES.items():
        packs = by_cat[cat]
        if not packs:
            continue
        n = sum(c for _, _, c in packs)
        total += n
        name = f"assets-{cat}.md"
        index.append(f"| {label} | {SITE}/{name} | {n} | {'、'.join(p['name'] for p, _, _ in packs)} |")
        page = [f"# 可直接載入的素材對照表：{label}", ""] + ASSET_HOWTO + [f"其他分類見索引：{SITE}/assets.md", ""]
        for _, lines, _ in packs:
            page += lines
        pages[name] = "\n".join(page)
    index.append("")
    return "\n".join(index), pages, total


def build_manifest():
    """產生給素材挑選頁（pick.html）讀的 assets.json。"""
    packs = []
    for meta_path in sorted((ROOT / "assets").glob("*/pack.json")):
        pack = json.loads(meta_path.read_text(encoding="utf-8"))
        base = meta_path.parent
        groups = []
        for g in pack["groups"]:
            folder = base / g["dir"] if g["dir"] else base
            files = sorted(p for p in folder.iterdir() if p.suffix.lower() in ASSET_EXTS)
            if not files or g.get("pick") is False:
                continue
            sizes = [png_size(p) if p.suffix.lower() == ".png" else None for p in files]
            same = len(set(sizes)) == 1
            groups.append({
                "dir": g["dir"], "label": g.get("label", g["dir"]), "about": g["about"],
                "base": f"{SITE}/{folder.relative_to(ROOT).as_posix()}/",
                # 尺寸全部相同時只記一次，省檔案大小
                "size": list(sizes[0]) if same and sizes[0] else None,
                "files": [p.name for p in files] if same else [[p.name, *s] for p, s in zip(files, sizes)],
                "anim": g.get("anim", {}),
                # 合圖類的縮圖只顯示左上角一格（寬、高）
                "crop": g.get("crop"),
            })
        packs.append({k: pack[k] for k in ("name", "title", "category", "author", "source", "license", "student", "hint")}
                     | {"id": base.name, "groups": groups})
    order = list(ASSET_CATEGORIES)
    packs.sort(key=lambda p: order.index(p["category"]))
    data = {"site": SITE, "categories": [{"id": c, "label": l} for c, l in ASSET_CATEGORIES.items()], "packs": packs}
    return json.dumps(data, ensure_ascii=False, separators=(",", ":"))


def main():
    items = load()
    (ROOT / "resources.md").write_text(build_md(items), encoding="utf-8", newline="\n")
    (ROOT / "index.html").write_text(build_html(items), encoding="utf-8", newline="\n")
    index, pages, n = build_assets()
    for old in ROOT.glob("assets-*.md"):
        old.unlink()
    (ROOT / "assets.md").write_text(index, encoding="utf-8", newline="\n")
    for name, text in pages.items():
        (ROOT / name).write_text(text, encoding="utf-8", newline="\n")
    (ROOT / "assets.json").write_text(build_manifest(), encoding="utf-8", newline="\n")
    print(f"已產生 index.html 與 resources.md，共 {len(items)} 筆；素材對照表 {len(pages)} 份，共 {n} 個檔案")


if __name__ == "__main__":
    main()
