import base64, pathlib, io
from PIL import Image
import numpy as np
from collections import deque

BASE     = pathlib.Path("C:/Users/penna/Desktop/Claude Code")
OUT_DIR  = BASE / "特典/診断ツール"
LOGO     = BASE / "ロゴ/会社ロゴ(文字修正).png"
CHAR_DIR = BASE / "会社イラストキャラクター"
PREFIX   = "ChatGPT Image 2025年12月20日 "

def remove_white_bg(path, threshold=250):
    """純白に近いピクセルをアルファ0にする（高速numpy版）"""
    img  = Image.open(path).convert("RGBA")
    data = np.array(img, dtype=np.uint16)
    mask = (data[:,:,0] >= threshold) & \
           (data[:,:,1] >= threshold) & \
           (data[:,:,2] >= threshold)
    result = np.array(img)
    result[mask, 3] = 0
    buf = io.BytesIO()
    Image.fromarray(result).save(buf, format="PNG")
    return buf.getvalue()

def b64(path, transparent=False):
    raw = remove_white_bg(path) if transparent else path.read_bytes()
    return "data:image/png;base64," + base64.b64encode(raw).decode()

logo_uri = b64(LOGO)
CHAR_FILES = [
    "04_55_57.png", "04_57_14.png", "04_56_20.png",
    "04_56_28.png", "04_57_42.png", "04_57_26.png", "04_56_38.png",
    "05_00_30.png", "04_58_15.png", "17_44_14.png", "17_54_10.png",
    "18_53_38.png"
]
# ファイルごとに正しいプレフィックスを使用
PREFIX2 = "ChatGPT Image 2026年4月29日 "

def char_path(f):
    p = CHAR_DIR / (PREFIX + f)
    if p.exists():
        return p
    return CHAR_DIR / (PREFIX2 + f)

print("白背景を削除中...")
C = {}
for f in CHAR_FILES:
    C[f] = b64(char_path(f), transparent=True)
    print(f"  {f} 完了")

# ── 共通CSS ──────────────────────────────────────────────────────────────
COMMON_CSS = """
  @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;700;900&display=swap');
  @page { size: A4 portrait; margin: 0; }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    font-family: 'Noto Sans JP', 'Hiragino Kaku Gothic ProN', sans-serif;
    background: #fff;
    color: #3a3a3a;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }
  .page {
    width: 210mm;
    min-height: 297mm;
    margin: 0 auto;
    background: #fff;
    position: relative;
    overflow: hidden;
  }

  /* ── ヘッダー ── */
  .ph {
    background: linear-gradient(135deg, #F4A8B8 0%, #FFD6E0 50%, #FFF0F5 100%);
    padding: 0 24px 0;
    position: relative;
    overflow: hidden;
  }
  .ph::before {
    content: '';
    position: absolute;
    top: -30px; right: -30px;
    width: 160px; height: 160px;
    background: rgba(255,255,255,.18);
    border-radius: 50%;
  }
  .ph::after {
    content: '';
    position: absolute;
    bottom: -20px; left: 40px;
    width: 90px; height: 90px;
    background: rgba(255,255,255,.12);
    border-radius: 50%;
  }
  .ph-top {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    padding: 0px 24px 6px 0px;
    margin-bottom: 0;
  }
  .ph-logo {
    width: 220px;
    margin-top: 30px;
    margin-left: -40px;
    filter: drop-shadow(0 2px 10px rgba(255,255,255,.8))
            drop-shadow(0 0px 4px rgba(255,255,255,.9));
  }
  .ph-badge {
    background: rgba(255,255,255,.90);
    border: 2px solid rgba(255,255,255,.95);
    border-radius: 30px;
    padding: 9px 22px;
    font-size: 14px;
    font-weight: 900;
    color: #D05070;
    letter-spacing: .1em;
    margin-top: 80px;
    box-shadow: 0 3px 12px rgba(200,80,110,.2);
    white-space: nowrap;
  }
  /* ── ヘッダー 横並びレイアウト ── */
  /* ── ヘッダー 横並びレイアウト ── */
  .ph-layout {
    display: flex;
    align-items: flex-end;
    position: relative;
    z-index: 1;
    min-height: 170px;
  }
  .ph-left {
    flex: 1;
    padding: 0 12px 26px 26px;
    display: flex;
    flex-direction: column;
    justify-content: flex-end;
  }
  .ph-right {
    width: 158px;
    flex-shrink: 0;
    display: flex;
    align-items: flex-end;
    justify-content: center;
    overflow: visible;
  }
  .ph-char {
    width: 158px;
    display: block;
    mix-blend-mode: multiply;
    margin-bottom: -2px;
  }
  .ph-pretitle {
    font-size: 13px;
    font-weight: 800;
    color: #fff;
    letter-spacing: .1em;
    margin-bottom: 6px;
    text-shadow: 1px 1px 2px rgba(100,20,40,.9),
                 0 0 4px rgba(100,20,40,.6);
  }
  .ph-title {
    font-size: 27px;
    font-weight: 900;
    color: #fff;
    line-height: 1.2;
    text-shadow: 1px 2px 3px rgba(100,20,40,.9),
                 0 0 6px rgba(100,20,40,.5);
    margin-bottom: 13px;
    letter-spacing: .02em;
  }
  .ph-sub {
    display: inline-block;
    background: rgba(255,255,255,.92);
    border-radius: 30px;
    padding: 7px 18px;
    font-size: 12.5px;
    font-weight: 700;
    color: #D05070;
    line-height: 1.5;
    white-space: nowrap;
    box-shadow: 0 2px 10px rgba(200,80,110,.2);
  }

  /* ── 金ライン ── */
  .gold-line {
    height: 3px;
    background: linear-gradient(90deg, #C9A84C, #EDD078, #C9A84C);
    margin: 0;
  }

  /* ── 本文エリア ── */
  .body { padding: 18px 24px 20px; }

  /* ── イントロ ── */
  .intro {
    background: linear-gradient(135deg, #FFF0F5, #FFF8F5);
    border-left: 4px solid #F4A8B8;
    border-radius: 0 10px 10px 0;
    padding: 12px 16px;
    font-size: 12px;
    line-height: 1.8;
    color: #555;
    margin-bottom: 18px;
  }
  .intro .note {
    font-size: 11px;
    color: #E0728E;
    font-weight: 700;
    margin-top: 8px;
  }

  /* ── セクションタイトル ── */
  .sec-title {
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 13px;
    font-weight: 900;
    color: #fff;
    background: linear-gradient(135deg, #E0728E, #F4A8B8);
    padding: 8px 16px;
    border-radius: 8px;
    margin: 16px 0 12px;
    letter-spacing: .05em;
  }

  /* ── チェックリスト ── */
  .checklist { list-style: none; }
  .checklist li {
    display: flex;
    align-items: flex-start;
    gap: 10px;
    padding: 9px 12px;
    border-bottom: 1px dashed #F5DDE5;
    font-size: 12.5px;
    line-height: 1.6;
    color: #3a3a3a;
  }
  .checklist li:last-child { border-bottom: none; }
  .checklist li { cursor: pointer; user-select: none; }
  .checklist li.checked-row { background: rgba(244,168,184,.12); }
  .cb {
    width: 20px; height: 20px;
    border: 2px solid #F4A8B8;
    border-radius: 5px;
    flex-shrink: 0;
    margin-top: 1px;
    background: #fff;
    position: relative;
  }
  .cb.checked {
    background: #D05070;
    border-color: #D05070;
  }
  .cb.checked::after {
    content: '✓';
    position: absolute;
    top: 50%; left: 50%;
    transform: translate(-50%, -50%);
    color: #fff;
    font-size: 13px;
    font-weight: 900;
    line-height: 1;
  }
  .check-counter {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
    padding: 10px 16px;
    margin: 8px 0 4px;
    background: linear-gradient(135deg, #FFF0F5, #FFE0EA);
    border-radius: 12px;
    border: 1px solid rgba(244,168,184,.5);
    font-size: 13px;
    font-weight: 700;
    color: #D05070;
  }
  .check-counter .count-num {
    font-size: 32px;
    font-weight: 900;
    color: #D05070;
    line-height: 1;
  }
  .judge-table tr.active-row td {
    background: rgba(244,168,184,.2);
    font-weight: 900;
  }

  /* ── 判定テーブル ── */
  .judge-table { width: 100%; border-collapse: collapse; margin: 4px 0 12px; }
  .judge-table td {
    padding: 10px 14px;
    font-size: 12px;
    border-bottom: 1px solid #F5DDE5;
    line-height: 1.5;
  }
  .judge-table tr:last-child td { border-bottom: none; }
  .judge-num {
    font-weight: 900;
    font-size: 13px;
    white-space: nowrap;
    width: 80px;
  }
  .j-safe  { color: #4CAF50; }
  .j-warn  { color: #FF8800; }
  .j-danger{ color: #E0728E; }
  .judge-bg {
    background: linear-gradient(135deg, #FFF0F5, #FFF8F5);
    border-radius: 10px;
    padding: 4px;
    margin-bottom: 14px;
    border: 1px solid #F5DDE5;
  }

  /* ── 記入欄（Q&A型） ── */
  .qa-list { list-style: none; }
  .qa-item { margin-bottom: 14px; }
  .qa-q {
    display: flex;
    align-items: flex-start;
    gap: 8px;
    font-size: 12.5px;
    font-weight: 700;
    color: #3a3a3a;
    margin-bottom: 6px;
    line-height: 1.5;
  }
  .qa-num {
    background: linear-gradient(135deg, #E0728E, #F4A8B8);
    color: #fff;
    font-size: 11px;
    font-weight: 900;
    min-width: 22px; height: 22px;
    border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    flex-shrink: 0;
    margin-top: 1px;
  }
  .write-line {
    border-bottom: 1.5px solid #F4A8B8;
    height: 26px;
    margin: 3px 0;
    border-radius: 0;
  }
  .write-lines { padding: 0 4px; }

  /* ── 記入欄（フォーム型） ── */
  .form-item { margin-bottom: 16px; }
  .form-label {
    font-size: 12.5px;
    font-weight: 700;
    color: #E0728E;
    margin-bottom: 4px;
    display: flex;
    align-items: center;
    gap: 6px;
  }
  .form-label .num {
    background: linear-gradient(135deg, #C9A84C, #EDD078);
    color: #fff;
    font-size: 11px;
    font-weight: 900;
    width: 20px; height: 20px;
    border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    flex-shrink: 0;
  }
  .form-box {
    border: 1.5px solid #F4A8B8;
    border-radius: 8px;
    background: #FFF8FA;
    min-height: 48px;
    padding: 6px 10px;
  }
  .send-btn {
    display: block;
    width: 100%;
    padding: 14px;
    background: linear-gradient(135deg, #E0728E, #F4A8B8);
    color: #fff;
    border: none;
    border-radius: 30px;
    font-size: 15px;
    font-weight: 900;
    font-family: inherit;
    cursor: pointer;
    margin: 16px 0 6px;
    letter-spacing: .05em;
    box-shadow: 0 4px 15px rgba(224,114,142,.3);
  }
  .send-btn:disabled {{ opacity: .7; cursor: not-allowed; }}
  textarea.input-area {
    width: 100%;
    box-sizing: border-box;
    border: 1.5px solid #F4A8B8;
    border-radius: 8px;
    background: #FFF8FA;
    padding: 8px 10px;
    font-size: 12.5px;
    font-family: inherit;
    color: #3a3a3a;
    line-height: 1.6;
    resize: vertical;
    outline: none;
    display: block;
  }
  textarea.input-area:focus {
    border-color: #E0728E;
    background: #FFF0F5;
    box-shadow: 0 0 0 2px rgba(224,114,142,.15);
  }
  .yn-group {
    display: flex;
    gap: 16px;
    padding: 8px 4px;
  }
  .yn-btn {
    padding: 8px 28px;
    border: 2px solid #F4A8B8;
    border-radius: 30px;
    background: #fff;
    color: #D05070;
    font-size: 13px;
    font-weight: 800;
    cursor: pointer;
    font-family: inherit;
    transition: background .15s, color .15s;
  }
  .yn-btn.selected {
    background: #E0728E;
    border-color: #E0728E;
    color: #fff;
  }
  .form-hint {
    font-size: 10.5px;
    color: #aaa;
    font-style: italic;
  }

  /* ── クロージングボックス ── */
  .closing {
    background: linear-gradient(135deg, #FFF0F5 0%, #FFFBEC 100%);
    border: 2px solid #C9A84C;
    border-radius: 12px;
    padding: 14px 18px;
    margin-top: 18px;
    text-align: center;
  }
  .closing-head {
    font-size: 14px;
    font-weight: 900;
    color: #C9A84C;
    margin-bottom: 8px;
    letter-spacing: .05em;
  }
  .closing p { font-size: 12px; color: #555; line-height: 1.8; }

  /* ── キャラアクセント（本文内） ── */
  .char-accent {
    text-align: center;
    margin: 10px 0 4px;
  }
  .char-accent img {
    height: 130px;
    mix-blend-mode: multiply;
    isolation: auto;
  }

  /* ── フッター ── */
  .footer {
    border-top: 2px solid #F4A8B8;
    padding: 10px 24px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: #FFF8F5;
  }
  .footer img { width: 70px; }
  .footer p { font-size: 10px; color: #aaa; }

  @media print {
    body { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
    .page { width: 210mm; }
  }
  @media screen {
    body { background: #ddd; padding: 20px 0; }
    .page { box-shadow: 0 4px 30px rgba(0,0,0,.15); }
  }
"""

# ── HTML テンプレート ──────────────────────────────────────────────────────
def html(badge, pretitle, title, sub, char_key, body_html):
    return f"""<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>{title} | eight infinity love</title>
  <style>{COMMON_CSS}</style>
</head>
<body>
<div class="page">

  <div class="ph">
    <div class="ph-top">
      <img class="ph-logo" src="{logo_uri}" alt="eight infinity love">
      <div class="ph-badge">✦ {badge} ✦</div>
    </div>
    <div class="ph-layout">
      <div class="ph-left">
        <div class="ph-pretitle">{pretitle}</div>
        <div class="ph-title">{title}</div>
        <div class="ph-sub">{sub}</div>
      </div>
      <div class="ph-right">
        <img class="ph-char" src="{C[char_key]}" alt="">
      </div>
    </div>
  </div>
  <div class="gold-line"></div>

  <div class="body">
{body_html}
  </div>

  <div class="footer">
    <img src="{logo_uri}" alt="eight infinity love">
    <p>eight infinity love｜IBJ正規加盟結婚相談所</p>
  </div>

</div>
</body>
</html>"""

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 特典①  婚活 無駄チェック診断シート
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
body1 = f"""
    <div class="intro">
      婚活を頑張っているのに結果が出ない人の多くは、「間違った努力」をしています。<br>
      気づかないうちに、時間を無駄にしているケースは非常に多いです。<br>
      <div class="note">※ 読むだけでは意味がありません。必ず一度、実際にチェックしてください。</div>
    </div>

    <div class="sec-title">■ チェック項目（当てはまるものにチェックを入れてください）</div>

    <ul class="checklist" id="checklist1">
      <li onclick="toggleCB(this)"><div class="cb"></div>なんとなく付き合っている人がいる</li>
      <li onclick="toggleCB(this)"><div class="cb"></div>「違う気がする」と思いながら関係を続けている</li>
      <li onclick="toggleCB(this)"><div class="cb"></div>条件を明確に言語化できていない</li>
      <li onclick="toggleCB(this)"><div class="cb"></div>「もっといい人がいるかも」と思って選び続けている</li>
      <li onclick="toggleCB(this)"><div class="cb"></div>決断を先延ばしにしたことがある</li>
      <li onclick="toggleCB(this)"><div class="cb"></div>感情で相手を選んでいる</li>
      <li onclick="toggleCB(this)"><div class="cb"></div>婚活に期限を決めていない</li>
      <li onclick="toggleCB(this)"><div class="cb"></div>受け身で待っていることが多い</li>
      <li onclick="toggleCB(this)"><div class="cb"></div>行動量にムラがある</li>
      <li onclick="toggleCB(this)"><div class="cb"></div>今のまま続けて本当に結婚できるか不安がある</li>
    </ul>

    <div class="check-counter">
      チェックした数：<span class="count-num" id="check-count">0</span>個 / 10個
    </div>

    <div class="sec-title">■ 判定</div>
    <div class="judge-bg">
      <table class="judge-table" id="judge-table1">
        <tr>
          <td class="judge-num j-safe">0〜2個</td>
          <td>問題なし（ただし油断は禁物）</td>
        </tr>
        <tr>
          <td class="judge-num j-warn">3〜5個</td>
          <td>無駄が発生しています</td>
        </tr>
        <tr>
          <td class="judge-num j-danger">6個以上</td>
          <td>このままだと婚活は長期化します</td>
        </tr>
      </table>
    </div>

    <script>
    function toggleCB(li) {{
      li.classList.toggle('checked-row');
      li.querySelector('.cb').classList.toggle('checked');
      var n = document.querySelectorAll('#checklist1 li.checked-row').length;
      document.getElementById('check-count').textContent = n;
      var rows = document.querySelectorAll('#judge-table1 tr');
      rows[0].classList.remove('active-row');
      rows[1].classList.remove('active-row');
      rows[2].classList.remove('active-row');
      if (n <= 2) rows[0].classList.add('active-row');
      else if (n <= 5) rows[1].classList.add('active-row');
      else rows[2].classList.add('active-row');
    }}
    </script>

    <div class="char-accent">
      <img src="{C['18_53_38.png']}" alt="">
    </div>

    <div class="closing">
      <div class="closing-head">また1年無駄にしますか？</div>
      <p>
        婚活は「続けること」が目的ではありません。終わらせることが目的です。<br>
        今この瞬間も、時間は進んでいます。<br>
        何も変えなければ、同じ1年を繰り返します。
      </p>
    </div>
"""

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 特典②  結婚するべき相手の見極めシート
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
body2 = f"""
    <div class="intro">
      「いい人だけど決めきれない」「何か違う気がする」——その状態が、一番時間を無駄にします。<br>
      感情ではなく、基準で判断してください。
    </div>

    <div class="form-item" style="margin-bottom:16px;">
      <div class="form-label" style="color:#E0728E; font-weight:700; margin-bottom:4px;">LINEのお名前</div>
      <input type="text" id="line-name2" class="input-area" style="height:42px; padding:8px 10px; font-size:13px;" placeholder="LINEに表示されているお名前を入力してください">
    </div>

    <div class="sec-title">■ 以下の質問に正直に記入してください</div>

    <ul class="qa-list" id="form2-list">
      <li class="qa-item">
        <div class="qa-q"><div class="qa-num">1</div>この人と結婚して1年後、どんな生活をしていますか？</div>
        <textarea class="input-area" rows="3" placeholder="ここに記入してください..."></textarea>
      </li>
      <li class="qa-item">
        <div class="qa-q"><div class="qa-num">2</div>無理をしている感覚はありますか？</div>
        <textarea class="input-area" rows="2" placeholder="ここに記入してください..."></textarea>
      </li>
      <li class="qa-item">
        <div class="qa-q"><div class="qa-num">3</div>相手はあなたを尊重していますか？</div>
        <textarea class="input-area" rows="2" placeholder="ここに記入してください..."></textarea>
      </li>
      <li class="qa-item">
        <div class="qa-q"><div class="qa-num">4</div>あなたは相手を尊重できていますか？</div>
        <textarea class="input-area" rows="2" placeholder="ここに記入してください..."></textarea>
      </li>
      <li class="qa-item">
        <div class="qa-q"><div class="qa-num">5</div>条件面で明確なズレはありますか？</div>
        <textarea class="input-area" rows="2" placeholder="ここに記入してください..."></textarea>
      </li>
      <li class="qa-item">
        <div class="qa-q"><div class="qa-num">6</div>不安の正体は何ですか？（感情 or 事実）</div>
        <textarea class="input-area" rows="2" placeholder="ここに記入してください..."></textarea>
      </li>
      <li class="qa-item">
        <div class="qa-q"><div class="qa-num">7</div>その不安は解消できますか？</div>
        <textarea class="input-area" rows="2" placeholder="ここに記入してください..."></textarea>
      </li>
      <li class="qa-item">
        <div class="qa-q"><div class="qa-num">8</div>結婚しない理由は何ですか？</div>
        <textarea class="input-area" rows="2" placeholder="ここに記入してください..."></textarea>
      </li>
      <li class="qa-item">
        <div class="qa-q"><div class="qa-num">9</div>結婚する覚悟はありますか？</div>
        <textarea class="input-area" rows="2" placeholder="ここに記入してください..."></textarea>
      </li>
      <li class="qa-item">
        <div class="qa-q"><div class="qa-num">10</div>3年後もこの人と一緒にいたいですか？</div>
        <textarea class="input-area" rows="2" placeholder="ここに記入してください..."></textarea>
      </li>
      <li class="qa-item">
        <div class="qa-q"><div class="qa-num">11</div>誰かに背中を押してもらいたいと感じていますか？</div>
        <textarea class="input-area" rows="2" placeholder="ここに記入してください..."></textarea>
      </li>
      <li class="qa-item">
        <div class="qa-q"><div class="qa-num">12</div>今の気持ちを一言で表すと何ですか？</div>
        <textarea class="input-area" rows="2" placeholder="ここに記入してください..."></textarea>
      </li>
    </ul>

    <button class="send-btn" id="send-btn2" onclick="sendToSheet2()">今の自分の状態をチェックする（結果を見る）</button>
    <div id="send-msg2" style="background:linear-gradient(135deg,#FFF0F5,#FFE0EA); border:1px solid rgba(244,168,184,.5); border-radius:12px; padding:16px 18px; margin:8px 0; font-size:13px; color:#3a3a3a; line-height:1.9; font-weight:600; display:none;"></div>

    <script>
    var GAS_URL2 = 'https://script.google.com/macros/s/AKfycbx8IfIVD0J4EmSmuD3crJuSAXcbUsMl2t4XMo7d0QfTvcmPXByb_UH-w5u0cxpjNKc/exec';
    function sendToSheet2() {{
      var btn = document.getElementById('send-btn2');
      var msg = document.getElementById('send-msg2');
      var areas = document.querySelectorAll('#form2-list textarea');
      var data = {{}};
      data['line_name'] = document.getElementById('line-name2').value;
      for (var i = 0; i < areas.length; i++) {{
        data['q' + (i+1)] = areas[i].value;
      }}
      btn.disabled = true;
      btn.textContent = '送信中...';
      msg.textContent = '';
      fetch(GAS_URL2, {{
        method: 'POST',
        mode: 'no-cors',
        body: JSON.stringify(data),
        headers: {{'Content-Type': 'application/json'}}
      }})
      .then(function() {{
        btn.style.display = 'none';
        msg.style.display = 'block';
        var msgs2 = [
          '「まだ大丈夫」と思った、その瞬間に婚活は止まります。<br>うまくいかない理由は、努力不足ではありません。自分では気づけない「判断のズレ」が積み重なっているのに、それが見えていない状態です。一人で考え続ける限り、同じ思考パターンから同じ結論しか生まれません。<br><br><strong style="color:#D05070;">今すぐ決断しなくていいです。一度、婚活の専門家に相談してください。<br>自分では見えていなかった、婚活の突破口が必ず見つかります。</strong>',
          '婚活で失った1年は、何があっても戻りません。<br>「もう少し様子を見よう」という判断を繰り返すうちに、気づけば2年・3年と経っています。その間も、年齢という事実だけは静かに、確実に積み重なっていきます。今すぐ結論を出す必要はありません。ただ、「あの時の若さはもう戻りません」という事実だけは変わりません。<br><br><strong style="color:#D05070;">一度だけ、専門家に現状を話してみてください。<br>動き出すのは、それからでも遅くありません。</strong>',
          '自分の問題は、自分では見えません。<br>これは能力の問題ではなく、構造の問題です。どんなに真剣に考えても、自分の思考パターンの外には出られません。婚活がうまくいかない理由は「わからない」のではなく、「見えない場所にある」のです。専門家のもとに来た方の多くが、最初に言う言葉があります。「なぜもっと早く来なかったのだろう」という言葉です。<br><br><strong style="color:#D05070;">一人で抱え込むまえに答え見つけに専門家に相談を。<br>あなたが気づいていない、婚活の突破口が必ずあります。</strong>',
          '1年後のあなたを、想像してみてください。<br>また同じ悩みを抱えながら、同じ場所に立っているでしょうか。それとも、パートナーとの生活を始めているでしょうか。その差を生むのは、才能でも運でもありません。「今日、何を選ぶか」だけです。婚活がうまくいく人とそうでない人の違いはひとつです。適切なタイミングで、助けを求められたかどうかです。<br><br><strong style="color:#D05070;">婚活の専門家があなたの悩みと迷いを解決します。</strong>',
          '婚活を卒業した方が、口を揃えて言うことがあります。<br>「もっと早く相談すればよかった」という言葉です。一人で考える時間が長くなるほど、思考は同じところをぐるぐると回り、自信だけが少しずつ失われていきます。そして気づいたとき、「婚活自体が嫌になった」という状態になっています。<br><br><strong style="color:#D05070;">そうなる前に、話を聞かせてください。後悔してからでは遅いです。<br>今あなたが感じている迷いや不安は、一人で抱えなくていいものです。<br>一度、婚活のプロに相談してください。</strong>'
        ];
        msg.innerHTML = msgs2[Math.floor(Math.random() * msgs2.length)];
      }})
      .catch(function() {{
        btn.textContent = '✦ スプレッドシートに保存する ✦';
        btn.disabled = false;
        msg.textContent = '通信エラーが発生しました。もう一度お試しください。';
      }});
    }}
    </script>

    <div class="char-accent">
      <img src="{C['04_58_15.png']}" alt="">
    </div>

    <div class="closing">
      <div class="closing-head">迷っている時点で、判断基準が曖昧です。</div>
      <p>
        書いても決められない場合、それは「相手の問題」ではなく、<br>
        「判断できる状態にない」ということです。
      </p>
    </div>
"""

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 特典③  婚活を終わらせるための期限設計シート
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
body3 = f"""
    <div class="intro">
      婚活が長引く人の共通点はひとつです。<br>
      <strong style="color:#E0728E;">期限を決めていないこと。</strong><br>
      期限を決めない婚活は、終わりません。
    </div>

    <div class="form-item" style="margin-bottom:16px;">
      <div class="form-label" style="color:#E0728E; font-weight:700; margin-bottom:4px;">LINEのお名前</div>
      <input type="text" id="line-name3" class="input-area" style="height:42px; padding:8px 10px; font-size:13px;" placeholder="LINEに表示されているお名前を入力してください">
    </div>

    <div class="sec-title">■ 以下を記入してください</div>

    <div id="form3-areas">
    <div class="form-item">
      <div class="form-label"><div class="num">①</div>結婚する期限</div>
      <div class="form-hint" style="margin-bottom:4px;">例：6ヶ月 / 1年</div>
      <textarea class="input-area" rows="2" placeholder="例：2026年12月まで"></textarea>
    </div>

    <div class="form-item">
      <div class="form-label"><div class="num">②</div>なぜその期限にしましたか？</div>
      <textarea class="input-area" rows="3" placeholder="ここに記入してください..."></textarea>
    </div>

    <div class="form-item">
      <div class="form-label"><div class="num">③</div>その期限を守らなかった場合どうなりますか？</div>
      <div class="form-hint" style="margin-bottom:4px;">1年後の自分を具体的に書いてください</div>
      <textarea class="input-area" rows="4" placeholder="ここに記入してください..."></textarea>
    </div>
    </div>

    <div class="form-item">
      <div class="form-label"><div class="num">④</div>今の行動で間に合いますか？</div>
      <div class="yn-group" id="form3-yn">
        <button class="yn-btn" onclick="this.classList.toggle('selected'); this.nextElementSibling.classList.remove('selected')">YES</button>
        <button class="yn-btn" onclick="this.classList.toggle('selected'); this.previousElementSibling.classList.remove('selected')">NO</button>
      </div>
    </div>

    <div id="form3-areas2">
    <div class="form-item">
      <div class="form-label"><div class="num">⑤</div>今日からやる行動を3つ書いてください</div>
      <textarea class="input-area" rows="4" placeholder="1. &#10;2. &#10;3. "></textarea>
    </div>
    </div>

    <button class="send-btn" id="send-btn3" onclick="sendToSheet3()">今の自分の状態をチェックする（結果を見る）</button>
    <div id="send-msg3" style="background:linear-gradient(135deg,#FFF0F5,#FFE0EA); border:1px solid rgba(244,168,184,.5); border-radius:12px; padding:16px 18px; margin:8px 0; font-size:13px; color:#3a3a3a; line-height:1.9; font-weight:600; display:none;"></div>

    <script>
    var GAS_URL3 = 'https://script.google.com/macros/s/AKfycbx8IfIVD0J4EmSmuD3crJuSAXcbUsMl2t4XMo7d0QfTvcmPXByb_UH-w5u0cxpjNKc/exec';
    function sendToSheet3() {{
      var btn = document.getElementById('send-btn3');
      var msg = document.getElementById('send-msg3');
      var yn = document.querySelector('#form3-yn .yn-btn.selected');
      var areas = document.querySelectorAll('#form3-areas textarea');
      var data = {{
        sheet_type: 'tokuten3',
        line_name: document.getElementById('line-name3').value,
        q1: areas[0] ? areas[0].value : '',
        q2: areas[1] ? areas[1].value : '',
        q3: areas[2] ? areas[2].value : '',
        q4: yn ? yn.textContent : '',
        q5: document.querySelector('#form3-areas2 textarea') ? document.querySelector('#form3-areas2 textarea').value : ''
      }};
      btn.disabled = true;
      btn.textContent = '送信中...';
      fetch(GAS_URL3, {{
        method: 'POST',
        mode: 'no-cors',
        body: JSON.stringify(data),
        headers: {{'Content-Type': 'application/json'}}
      }})
      .then(function() {{
        btn.style.display = 'none';
        msg.style.display = 'block';
        var msgs3 = [
          '「まだ大丈夫」と思った、その瞬間に婚活は止まります。<br>うまくいかない理由は、努力不足ではありません。自分では気づけない「判断のズレ」が積み重なっているのに、それが見えていない状態です。一人で考え続ける限り、同じ思考パターンから同じ結論しか生まれません。<br><br><strong style="color:#D05070;">今すぐ決断しなくていいです。一度、婚活の専門家に相談してください。<br>自分では見えていなかった、婚活の突破口が必ず見つかります。</strong>',
          '婚活で失った1年は、何があっても戻りません。<br>「もう少し様子を見よう」という判断を繰り返すうちに、気づけば2年・3年と経っています。その間も、年齢という事実だけは静かに、確実に積み重なっていきます。今すぐ結論を出す必要はありません。ただ、「あの時の若さはもう戻りません」という事実だけは変わりません。<br><br><strong style="color:#D05070;">一度だけ、専門家に現状を話してみてください。<br>動き出すのは、それからでも遅くありません。</strong>',
          '自分の問題は、自分では見えません。<br>これは能力の問題ではなく、構造の問題です。どんなに真剣に考えても、自分の思考パターンの外には出られません。婚活がうまくいかない理由は「わからない」のではなく、「見えない場所にある」のです。専門家のもとに来た方の多くが、最初に言う言葉があります。「なぜもっと早く来なかったのだろう」という言葉です。<br><br><strong style="color:#D05070;">一人で抱え込むまえに答え見つけに専門家に相談を。<br>あなたが気づいていない、婚活の突破口が必ずあります。</strong>',
          '1年後のあなたを、想像してみてください。<br>また同じ悩みを抱えながら、同じ場所に立っているでしょうか。それとも、パートナーとの生活を始めているでしょうか。その差を生むのは、才能でも運でもありません。「今日、何を選ぶか」だけです。婚活がうまくいく人とそうでない人の違いはひとつです。適切なタイミングで、助けを求められたかどうかです。<br><br><strong style="color:#D05070;">婚活の専門家があなたの悩みと迷いを解決します。</strong>',
          '婚活を卒業した方が、口を揃えて言うことがあります。<br>「もっと早く相談すればよかった」という言葉です。一人で考える時間が長くなるほど、思考は同じところをぐるぐると回り、自信だけが少しずつ失われていきます。そして気づいたとき、「婚活自体が嫌になった」という状態になっています。<br><br><strong style="color:#D05070;">そうなる前に、話を聞かせてください。後悔してからでは遅いです。<br>今あなたが感じている迷いや不安は、一人で抱えなくていいものです。<br>一度、婚活のプロに相談してください。</strong>'
        ];
        msg.innerHTML = msgs3[Math.floor(Math.random() * msgs3.length)];
      }})
      .catch(function() {{
        btn.textContent = '今の自分の状態をチェックする（結果を見る）';
        btn.disabled = false;
        msg.textContent = '通信エラーが発生しました。もう一度お試しください。';
      }});
    }}
    </script>

    <div class="char-accent">
      <img src="{C['04_56_20.png']}" alt="">
    </div>

    <div class="closing">
      <div class="closing-head">期限を決めない婚活は、終わりません。</div>
      <p>
        動かない場合、それは「変わらない選択」をしている状態です。<br>
        変わらない選択が、変わらない未来をつくります。<br>
        そして時間は返ってきません。
      </p>
    </div>
"""

# ── 出力 ─────────────────────────────────────────────────────────────────
files = [
    ("tokuten1.html", "無料特典①", "また1年無駄にしますか？", "婚活 無駄チェック診断シート",
     "婚活を頑張っているのに結果が出ない理由が\nここにあります", "17_44_14.png", body1),
    ("tokuten2.html", "無料特典②", "迷ったらこれで判断", "結婚するべき相手の見極めシート",
     "感情ではなく、基準で決断するための\nワークシートです", "17_54_10.png", body2),
    ("tokuten3.html", "無料特典③", "婚活を終わらせるための", "期限設計シート",
     "期限と行動を決めるだけで、\n婚活は前に進みます", "04_56_20.png", body3),
]

for fname, badge, pretitle, title, sub, char_key, body in files:
    out = OUT_DIR / fname
    out.write_text(html(badge, pretitle, title, sub, char_key, body), encoding="utf-8")
    print(f"OK {fname}  ({out.stat().st_size // 1024}KB)")

print("\n3ファイル生成完了")
