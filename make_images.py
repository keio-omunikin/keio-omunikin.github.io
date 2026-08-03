# -*- coding: utf-8 -*-
"""サイト用の画像を生成する。

- favicon.png / favicon.ico / apple-touch-icon.png
- ogp.png（1200x630、LINE・X・Google 用のカード画像）

配色は pptx_omusa スキルのブランドに合わせる。
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent

# --- ブランドカラー（pptx_omusa と同一） ---------------------------------
WHITE = (0xFF, 0xFF, 0xFF)
TEXT = (0x2E, 0x2A, 0x28)
SUB = (0x7A, 0x73, 0x70)
ACCENT = (0xE0, 0x5C, 0x52)
GRAD_L = (0xE8, 0x75, 0x6B)   # サーモンピンク（左）
GRAD_R = (0x8F, 0xBF, 0xC4)   # くすみ水色（右）

FONT = "/System/Library/Fonts/ヒラギノ角ゴシック W6.ttc"
FONT_LIGHT = "/System/Library/Fonts/ヒラギノ角ゴシック W3.ttc"


def lerp(a, b, t):
    return tuple(round(x + (y - x) * t) for x, y in zip(a, b))


def hgradient(w, h):
    """左→右の横グラデーション画像。"""
    img = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(img)
    for x in range(w):
        d.line([(x, 0), (x, h)], fill=lerp(GRAD_L, GRAD_R, x / max(w - 1, 1)))
    return img


# ---------------------------------------------------------------- favicon
def build_favicons():
    src = Image.open(HERE / "omusa_icon.png").convert("RGBA")

    # 透過のまま、余白を少し詰めた PNG ファビコン
    bbox = src.getbbox()
    trimmed = src.crop(bbox)
    side = max(trimmed.size)
    pad = round(side * 0.08)
    canvas = Image.new("RGBA", (side + pad * 2, side + pad * 2), (0, 0, 0, 0))
    canvas.paste(trimmed, ((canvas.width - trimmed.width) // 2,
                           (canvas.height - trimmed.height) // 2), trimmed)

    canvas.resize((512, 512), Image.LANCZOS).save(HERE / "favicon.png")
    canvas.save(HERE / "favicon.ico",
                sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])

    # iOS のホーム画面用は透過が黒くつぶれるので白背景を敷く
    touch = Image.new("RGB", (180, 180), WHITE)
    fit = canvas.resize((150, 150), Image.LANCZOS)
    touch.paste(fit, (15, 15), fit)
    touch.save(HERE / "apple-touch-icon.png")
    print("[ok] favicon.png / favicon.ico / apple-touch-icon.png")


# -------------------------------------------------------------------- OGP
def build_ogp():
    W, H = 1200, 630
    BORDER = 9          # スライドの 7pt 枠に相当

    img = hgradient(W, H)
    ImageDraw.Draw(img).rectangle(
        [BORDER, BORDER, W - BORDER - 1, H - BORDER - 1], fill=WHITE)
    d = ImageDraw.Draw(img)

    # 右側にキンボールアイコン
    icon = Image.open(HERE / "omusa_icon.png").convert("RGBA")
    icon = icon.crop(icon.getbbox())
    iw = 380
    ih = round(icon.height * iw / icon.width)
    icon = icon.resize((iw, ih), Image.LANCZOS)
    img.paste(icon, (W - iw - 80, (H - ih) // 2), icon)

    x = 88
    f_title = ImageFont.truetype(FONT, 58)
    f_lead = ImageFont.truetype(FONT, 30)
    f_sub = ImageFont.truetype(FONT_LIGHT, 25)

    # 理念をそのままカードの主役にする
    d.text((x, 168), "でっかいボール、", font=f_title, fill=TEXT)
    d.text((x, 242), "でっかい笑顔。", font=f_title, fill=TEXT)
    d.text((x, 316), "ここでつながる、僕らの輪。", font=f_title, fill=ACCENT)

    # タイトル下のグラデ下線（スライドの Bullets レイアウトと同じ意匠）
    uy, uw, uh = 418, 300, 7
    img.paste(hgradient(uw, uh), (x, uy))

    d.text((x, uy + 32), "慶應オムニキンサークル", font=f_lead, fill=TEXT)
    d.text((x, uy + 80), "キンボールをやっています。全員、初心者から。", font=f_sub, fill=SUB)

    img.save(HERE / "ogp.png")
    print("[ok] ogp.png")


if __name__ == "__main__":
    build_favicons()
    build_ogp()
