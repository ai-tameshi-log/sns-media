"""こもりん「休んでるとき、しんどかった一言」8本目・9本目（2026-12-12、Claude）。絵は komorin_hitokoto4_8koma_20261212.png（ChatGPT Go）。\n以下は6・7本目のときの説明
型と置き方は「こもりん_制作コード_しんどかった一言シリーズ_見える範囲に合わせた版_make_hitokoto.py」と
GitHub komorin/ig/make_hitokoto_ig4.py と同じ。12/7 の決まりで、問いの前に「最後の一言」（認める型）を1枚入れた。
絵：Mac ダウンロードの komorin_hitokoto3_8koma_20261210.png（ChatGPT Go、12/10 作成）を4×2に切り、3倍に拡大（LANCZOS）。
  p1 机で困る／p2 しょんぼり座る／p3 ランタンのそばでほっとする／p4 クッションですやすや
  p5 ソファできょとん／p6 毛布にもぐる／p7 窓辺で目を閉じる／p8 小鳥とすやすや
もとの声（12/10 17:20、TikTok ひゅーまん藤木「【共感注意】軽度うつや適応障害の人が言われて傷つく言葉5選」のコメント欄で確認）：
  6本目：「それ出来て当たり前だからね。っていう言葉グサッときます」（いいね15）、
         「甘えでしょ？みんなができてることがなんで出来ないの？」（いいね0）
  7本目：「お前何もしないの？！と言われた時は動けないと答えたら言い訳だ！！そんなの。と言われて」（いいね5）
出力：out/<id>_tt_n.jpg（TikTok 1080×1920）、out/<id>_ig_n.jpg（Instagram 1080×1350 = y285〜1635）、out/<id>_sheet.jpg
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1080, 1920
FY = "/root/.fonts/YuseiMagic-Regular.ttf"
FB = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
NAVY = (47, 53, 82); INK = (78, 64, 56); PAPER = (247, 240, 228); SUB = (140, 120, 104)
X0, X1, CX = 110, 900, 505
BAND = "休んでるとき、しんどかった一言"
NOTE = "※休んでいる人からよく聞く声を\nもとにしています"
os.makedirs("out", exist_ok=True)
def F(path, size): return ImageFont.truetype(path, size, index=0) if path.endswith(".ttc") else ImageFont.truetype(path, size)
def fit(d, s, path, size, maxw):
    f = F(path, size)
    while d.textlength(s, font=f) > maxw: size -= 2; f = F(path, size)
    return f
def lines(d, y, text, path, size, fill, gap=22, maxw=X1 - X0):
    for s in text.split("\n"):
        f = fit(d, s, path, size, maxw); d.text((CX - d.textlength(s, font=f) / 2, y), s, font=f, fill=fill); y += size + gap
    return y
def art(bg, name, top, height, cx=520):
    im = Image.open(f"koma/{name}.png").convert("RGB")
    im = im.resize((int(im.width * height / im.height), height), Image.LANCZOS)
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rectangle((40, 36, im.width - 40, im.height - 36), fill=255)
    bg.paste(im, (int(cx - im.width / 2), top), m.filter(ImageFilter.GaussianBlur(22)))
def first(name, quote, small):
    bg = Image.new("RGB", (W, H), PAPER); art(bg, name, 330, 640); d = ImageDraw.Draw(bg)
    y0 = 990
    d.rounded_rectangle((X0, y0, X1, y0 + 110), 30, fill=NAVY); d.rectangle((X0, y0 + 70, X1, y0 + 110), fill=NAVY)
    f = fit(d, BAND, FB, 48, X1 - X0 - 50); d.text((CX - d.textlength(BAND, font=f) / 2, y0 + 24), BAND, font=f, fill=(255, 255, 255))
    d.rounded_rectangle((X0, y0 + 110, X1, 1476), 30, fill=(255, 255, 255)); d.rectangle((X0, y0 + 110, X1, y0 + 150), fill=(255, 255, 255))
    n = quote.count("\n") + 1; qs = 84 if n > 1 else 116
    qh = n * qs + (n - 1) * 14; sh = (small.count("\n") + 1) * 54
    y = y0 + 110 + (366 - qh - 24 - sh) // 2
    y = lines(d, y, quote, FB, qs, INK, gap=14, maxw=X1 - X0 - 40)
    lines(d, y + 12, small, FB, 42, SUB, gap=12, maxw=X1 - X0 - 40)
    return bg
def word(name, text):
    bg = Image.new("RGB", (W, H), PAPER); art(bg, name, 330, 690); d = ImageDraw.Draw(bg)
    n = text.count("\n") + 1; lines(d, 1056 + (3 - n) * 46, text, FY, 84, INK)
    return bg
def last(text, suya):
    bg = Image.new("RGB", (W, H), PAPER); im = Image.open(f"koma/{suya}.png").convert("RGB")
    hh = 470; im = im.resize((int(im.width * hh / im.height), hh), Image.LANCZOS)
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rectangle((36, 30, im.width - 36, im.height - 30), fill=255)
    bg.paste(im, (int(520 - im.width / 2), 490), m.filter(ImageFilter.GaussianBlur(20)))
    d = ImageDraw.Draw(bg); y = lines(d, 990, text, FY, 84, INK)
    y = lines(d, y + 14, "今日はここまで。おやすみ…", FY, 48, SUB)
    lines(d, y + 26, NOTE, FY, 40, SUB, gap=10)
    return bg
POSTS = {
 "ichigon08_kangaesugi": [first("p1", "「考えすぎだよ」", "言われると、しんどくなるひと言。"),
                          word("p2", "考えないように\nしたくても、\n止まらない日がある。"),
                          word("p7", "考えてしまう日も、\nそれでいい。"),
                          last("同じこと、\n言われたことある？", "p4")],
 "ichigon09_kubi": [first("p5", "「よくそれで、\nクビにならないね」", "そう言われた、ひと言。"),
                    word("p6", "できない自分を\nいちばん責めているのは、\n自分なのに。"),
                    word("p3", "自分を、\n責めすぎなくていい。"),
                    last("同じこと、\n言われたことある？", "p8")],
}
def phone(im):  # TikTok の写真投稿でスマホに見える範囲（y=239〜1681）と、重なる所を赤で示す
    v = im.crop((0, 239, W, 1681)).convert("RGBA"); o = Image.new("RGBA", v.size, (0, 0, 0, 0)); d = ImageDraw.Draw(o); R = (230, 60, 60, 90)
    d.rectangle((0, 0, W, 351 - 239), fill=R); d.rectangle((930, 0, W, 447 - 239), fill=R)
    d.rectangle((916, 951 - 239, W, 1442), fill=R); d.rectangle((0, 1500 - 239, W, 1442), fill=R)
    return Image.alpha_composite(v, o).convert("RGB")
for pid, S in POSTS.items():
    sh = Image.new("RGB", (len(S) * 2 * 290 + 10, 400), (200, 200, 200))
    for i, im in enumerate(S, 1):
        im.save(f"out/{pid}_tt_{i}.jpg", quality=92)
        ig = im.crop((0, 285, W, 1635)); ig.save(f"out/{pid}_ig_{i}.jpg", quality=92)
        sh.paste(phone(im).resize((280, 374), Image.LANCZOS), (10 + (i - 1) * 290, 13))
        sh.paste(ig.resize((280, 350), Image.LANCZOS), (10 + (len(S) + i - 1) * 290, 25))
    sh.save(f"out/{pid}_sheet.jpg", quality=88); print(pid, len(S))
