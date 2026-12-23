"""檢查 data/resources.json 每個網址是否還連得上。只用標準函式庫。

結果寫到 RESULT_FILE；有確定失效的連結時以 1 結束。
擋機器人的站（403／429 等）列為「無法確認」，不算失效。
"""
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESULT_FILE = Path(os.environ.get("RESULT_FILE", ROOT / "result.txt"))
UA = "game-dev-resources-bot/0.1"
BROKEN = {404, 410}


def status(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        return str(e)


def main() -> int:
    items = json.loads((ROOT / "data" / "resources.json").read_text(encoding="utf-8"))
    broken, unsure = [], []
    for i in items:
        s = status(i["url"])
        if s in BROKEN or isinstance(s, str):
            broken.append(f"- {i['name']}：{i['url']}（{s}）")
        elif s != 200:
            unsure.append(f"- {i['name']}：{i['url']}（HTTP {s}）")
    lines = [f"共檢查 {len(items)} 筆，失效 {len(broken)} 筆，無法確認 {len(unsure)} 筆。"]
    if broken:
        lines += ["", "失效或連不上：", *broken]
    if unsure:
        lines += ["", "無法確認（網站可能擋自動檢查，請手動點開看）：", *unsure]
    text = "\n".join(lines)
    RESULT_FILE.write_text(text, encoding="utf-8")
    print(text)
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
