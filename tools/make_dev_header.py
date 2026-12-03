"""Play 개발자 페이지 헤더(4096x2304) v2: 로고 + 한 줄 소개 + 세 앱 아이콘 + 원칙 3개.

python3 tools/make_dev_header.py  →  brand/developer_header_4096x2304.jpg
"""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APPS = os.path.dirname(ROOT)
FONT = os.path.join(APPS, "Sleep/store/fonts/NotoSans.ttf")
W, H = 4096, 2304
BG = (30, 33, 52)


def font(size, weight=700):
    f = ImageFont.truetype(FONT, size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f


def rounded(im, r):
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, *im.size), r, fill=255)
    out = Image.new("RGBA", im.size)
    out.paste(im, (0, 0), m)
    return out


img = Image.new("RGB", (W, H), BG)
glow = Image.new("RGB", (W, H), BG)
ImageDraw.Draw(glow).ellipse((300, 250, 1900, 1850), fill=(58, 52, 96))
img = Image.blend(img, glow.filter(ImageFilter.GaussianBlur(380)), 1.0)
d = ImageDraw.Draw(img)

# 로고 (원형 배경 없이 가운데만 쓴다)
logo = Image.open(os.path.join(ROOT, "brand/developer_icon_512.png")).convert("RGBA")
logo = logo.crop((110, 110, 402, 402)).resize((640, 640), Image.LANCZOS)
m = Image.new("L", logo.size, 0)
ImageDraw.Draw(m).ellipse((60, 60, logo.size[0] - 60, logo.size[1] - 60), fill=255)
img.paste(logo, (640, 470), m.filter(ImageFilter.GaussianBlur(50)))

x0 = 1440
d.text((x0, 560), "Mudol Labs", font=font(280, 800), fill=(245, 246, 250))
d.text((x0, 900), "Small apps that fix one everyday problem well.", font=font(100, 500), fill=(176, 182, 206))

# 원칙 3개 (칩)
cx = x0
for label in ("No ads", "No sign-up", "No tracking", "On-device"):
    f = font(80, 700)
    tw = d.textlength(label, font=f)
    d.rounded_rectangle((cx, 1110, cx + tw + 110, 1250), 80, fill=(48, 52, 80), outline=(92, 98, 140), width=4)
    d.text((cx + 55, 1132), label, font=f, fill=(226, 230, 245))
    cx += tw + 150

# 세 앱
apps = [("Sleep", "SleepSonar", "Sleep & snore"),
        ("FrontSnap", "CamRescue", "Broken camera"),
        ("Hypeboard", "Hypeboard", "Concert LED sign")]
ax = 640
for repo, name, sub in apps:
    ic = Image.open(os.path.join(APPS, repo, "store/final/icon_512.png")).convert("RGBA").resize((280, 280), Image.LANCZOS)
    img.paste(rounded(ic, 66), (ax, 1600), rounded(ic, 66))
    d.text((ax + 330, 1620), name, font=font(110, 800), fill=(245, 246, 250))
    d.text((ax + 330, 1765), sub, font=font(78, 500), fill=(176, 182, 206))
    ax += 1020

img.save(os.path.join(ROOT, "brand/developer_header_4096x2304.jpg"), quality=92)
print("ok")
