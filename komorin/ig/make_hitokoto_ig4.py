"""こもりん「しんどかった一言」2〜5本目の Instagram 用（1080×1350）を作る（2026-12-04 19:05、Claude）
もとは「こもりん_制作コード_しんどかった一言シリーズ_見える範囲に合わせた版_make_hitokoto.py」。
TikTok 用 1080×1920 と同じ絵を作り、y=285〜1635 を切り出して Instagram 用にする（もとのコードと同じ）。
4本目・5本目の文は「記録_こもりん_しんどかった一言_2本を予約（12月7日・8日）_次の2本を作成_未予約_2026-12-04」2章のとおり。
絵：Mac ダウンロードの komorin_hitokoto_8koma_20261204.png（k1〜k7, suya）と komorin_hitokoto2_8koma_20261204.png（m1〜m7, suya2）を4×2に切り、3倍に拡大（LANCZOS）。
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
def last(text, suya="suya"):
    bg = Image.new("RGB", (W, H), PAPER); im = Image.open(f"koma/{suya}.png").convert("RGB")
    hh = 470; im = im.resize((int(im.width * hh / im.height), hh), Image.LANCZOS)
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rectangle((36, 30, im.width - 36, im.height - 30), fill=255)
    bg.paste(im, (int(520 - im.width / 2), 490), m.filter(ImageFilter.GaussianBlur(20)))
    d = ImageDraw.Draw(bg); y = lines(d, 990, text, FY, 84, INK)
    y = lines(d, y + 14, "今日はここまで。おやすみ…", FY, 48, SUB)
    lines(d, y + 26, NOTE, FY, 40, SUB, gap=10)
    return bg
POSTS = {
 "ichigon02_yotei": [first("k1", "「休んでるのに、\n予定は入れるんだ？」", "調子のいい日に、言われたひと言。"),
                     word("k2", "予定を入れたのは、\n調子がよかった\nその日だけ。"),
                     word("k3", "言われてから、\nしばらく\n外に出られなかった。"),
                     word("k4", "楽しんでいいのかな、\nって考えてしまう。"),
                     last("同じこと、\n言われたことある？")],
 "ichigon03_taichou": [first("k5", "「体調どう？」", "職場から届いた、ひと言。"),
                       word("k6", "返事ひとつに、\nすごく力を使う。"),
                       word("k7", "その一通で、\n追いこまれる\n日もある。"),
                       last("同じ連絡、\n来たことある？")],
 "ichigon04_nayamu": [first("m1", "「なんでそんなことで\n悩むの？」", "相談したときに、言われたひと言。"),
                      word("m2", "「何かあったら言ってね」\nって、言われてたのに。"),
                      word("m3", "それから、\n相談できなくなった。"),
                      word("m4", "「無理なら言ってね」も、\n言えないから、つらい。"),
                      last("同じこと、\n言われたことある？", "suya2")],
 "ichigon05_yokukoreta": [first("m5", "「よく来れたね」", "買い物に出た日に、言われたひと言。"),
                          word("m6", "寝たきりじゃなければ、\n買い物には行く。"),
                          word("m7", "外に出るだけで、\n申し訳なくなるのに。"),
                          last("同じこと、\n言われたことある？", "suya2")],
}
for pid, S in POSTS.items():
    sh = Image.new("RGB", (len(S) * 280 + 10, 360), (200, 200, 200))
    for i, im in enumerate(S, 1):
        ig = im.crop((0, 285, W, 1635)); ig.save(f"out/{pid}_ig_{i}.jpg", quality=90)
        sh.paste(ig.resize((270, 338), Image.LANCZOS), (10 + (i - 1) * 280, 11))
    sh.save(f"out/{pid}_igsheet.jpg", quality=85); print(pid, len(S))
