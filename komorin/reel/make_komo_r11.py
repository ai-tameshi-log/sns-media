"""こもりん Instagram リール11本目「みんなも頑張ってるよ」（2026-12-18 作成、型は r10）。
もとの声：TikTok ひゅーまん藤木「【共感注意】軽度うつや適応障害の人が言われて傷つく言葉5選」のコメント
「いつ治るの？って言われる事」（いいね10、12/10 17:20 に Claude が確認）。2〜7場面の文は、その声を受けた Claude の言葉。
12/15 の分析の改善：0秒目から一言を大きく出し、2.6秒で次の場面へ切り替える（0〜3秒に画面が変わる）。
絵：ChatGPT（Go）で作った8コマ img/grid.png（4×2）。曲：OpenTracks「ながれぼし」（本人が12/7に選んだ入手先）。
使い方：python3 make_komo_r10.py OUT.mp4 [--still t1,t2,...]
"""
import sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
FY = "/tmp/Yusei.ttf"; FB = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
PAPER = (247, 240, 228); INK = (78, 64, 56); SUB = (140, 120, 104); NAVY = (47, 53, 82)
BAND = "休んでるとき、しんどかった一言"
# (コマ番号, 秒, 文)
SC = [(1, 2.6, None), (2, 7.4, "しんどいって、\nやっと言えたのに。"), (3, 8.5, "返ってきたのは、\n「みんな」の話。"),
      (4, 8.5, "みんながしんどいなら、\n私のしんどいも、\nふつうになるの？"), (5, 8.5, "ほんとうは、まず\n「大丈夫？」って\n聞いてほしかった。"),
      (6, 8.5, "あなたのしんどいは、\nだれかと比べなくていい。"), (7, 9.0, "しんどいって言えた日は、\nそれだけで十分。"),
      (8, 13.0, "同じこと、\n言われたことある？")]
g = Image.open("img/grid.png").convert("RGB"); gw, gh = g.size
KO = {}
for k in range(8):
    x0 = (k % 4) * gw // 4; y0 = (k // 4) * gh // 2
    c = g.crop((x0 + 12, y0 + 12, x0 + gw // 4 - 12, y0 + gh // 2 - 12))
    KO[k + 1] = c.resize((c.width * 3, c.height * 3), Image.LANCZOS)
def F(p, s): return ImageFont.truetype(p, s, index=0) if p.endswith(".ttc") else ImageFont.truetype(p, s)
def lines(d, y, t, p, s, fill, gap=18):
    for ln in t.split("\n"):
        f = F(p, s)
        while d.textlength(ln, font=f) > 860: s -= 4; f = F(p, s)
        d.text(((W - d.textlength(ln, font=f)) / 2, y), ln, font=f, fill=fill); y += s + gap
    return y
STARTS = np.cumsum([0] + [s[1] for s in SC]); DUR = float(STARTS[-1])
def frame(t):
    i = int(np.searchsorted(STARTS, t, side="right") - 1); i = min(i, len(SC) - 1)
    k, d_, txt = SC[i]; lt = t - STARTS[i]
    bg = Image.new("RGB", (W, H), PAPER)
    im = KO[k]; z = 1.0 + 0.06 * lt / d_; hh = int(760 * z)
    im = im.resize((int(im.width * hh / im.height), hh), Image.BILINEAR)
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rectangle((40, 36, im.width - 40, im.height - 36), fill=255)
    bg.paste(im, (int(540 - im.width / 2), int(360 + 380 - hh / 2)), m.filter(ImageFilter.GaussianBlur(22)))
    d = ImageDraw.Draw(bg)
    f = F(FB, 46); d.rounded_rectangle((150, 220, 930, 310), 26, fill=NAVY)
    d.text(((W - d.textlength(BAND, font=f)) / 2, 236), BAND, font=f, fill=(255, 255, 255))
    a = min(1.0, lt / 0.5)
    if txt is None:  # 0秒目から一言を大きく
        d.rounded_rectangle((110, 1130, 970, 1500), 34, fill=(255, 255, 255))
        lines(d, 1170, "「みんなも\n頑張ってるよ」", FB, 104, INK)
    else:
        tl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dt = ImageDraw.Draw(tl)
        y = lines(dt, 1160, txt, FY, 80, INK + (int(255 * a),))
        if i == len(SC) - 1:
            lines(dt, y + 30, "※休んでいる人からよく聞く声をもとにしています", FY, 34, SUB + (int(255 * a),))
        bg = Image.alpha_composite(bg.convert("RGBA"), tl).convert("RGB")
    if 0 <= lt < 0.08: bg = Image.blend(bg, Image.new("RGB", (W, H), (255, 255, 255)), 0.3 * (1 - lt / 0.08))
    return bg
if __name__ == "__main__":
    OUT = sys.argv[1]
    if "--still" in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index("--still") + 1].split(",")]
        Image.fromarray(np.hstack([np.asarray(frame(x).resize((270, 480))) for x in ts])).save(OUT); print(DUR); sys.exit()
    tmp = OUT.replace(".mp4", "_raw.mp4")
    pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for n in range(int(DUR * FPS)): pr.stdin.write(np.asarray(frame(n / FPS)).tobytes())
    pr.stdin.close(); pr.wait()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-i", "/mnt/user-data/uploads/Downloads/ながれぼし.mp3",
                    "-filter_complex", f"[1:a]atrim=0:{DUR},afade=t=in:d=0.3,afade=t=out:st={DUR-2.5}:d=2.5,loudnorm=I=-16:TP=-1.5[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", OUT]); print("done", DUR)
