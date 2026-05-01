import base64, pathlib, re

BASE     = pathlib.Path("C:/Users/penna/Desktop/Claude Code")
HTML_IN  = BASE / "特典/診断ツール/index.html"
HTML_OUT = BASE / "特典/診断ツール/index_embed.html"
LOGO     = BASE / "ロゴ/会社ロゴ(文字修正).png"
CHAR_DIR = BASE / "会社イラストキャラクター"
PREFIX   = "ChatGPT Image 2025年12月20日 "

CHARS = [
    "04_55_57.png",
    "04_57_14.png",
    "04_56_28.png",
    "04_57_42.png",
    "04_56_38.png",
    "04_57_26.png",
]

def b64(path):
    return "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode()

logo_uri  = b64(LOGO)
char_uris = {f: b64(CHAR_DIR / (PREFIX + f)) for f in CHARS}
print(f"logo: {len(logo_uri)//1024}KB")
for f, u in char_uris.items():
    print(f"  {f}: {len(u)//1024}KB")

html = HTML_IN.read_text(encoding="utf-8")

# ロゴのパスを全て置換
html = html.replace("../../ロゴ/会社ロゴ(文字修正).png", logo_uri)

# charSrc関数をdata URI辞書に差し替え
old_fn = """  const CHAR_DIR    = "../../会社イラストキャラクター/";
  const CHAR_PREFIX = "ChatGPT Image 2025年12月20日 ";

  function charSrc(file) {
    return CHAR_DIR + encodeURIComponent("ChatGPT Image 2025年12月20日 " + file);
  }"""

lines = ["  const CHARS = {"]
for f, u in char_uris.items():
    lines.append(f'    "{f}": "{u}",')
lines.append("  };")
lines.append("  function charSrc(file) { return CHARS[file] || ''; }")
new_fn = "\n".join(lines)

html = html.replace(old_fn, new_fn)

HTML_OUT.write_text(html, encoding="utf-8")
print(f"\n出力完了: {HTML_OUT}")
print(f"ファイルサイズ: {HTML_OUT.stat().st_size // 1024}KB")
