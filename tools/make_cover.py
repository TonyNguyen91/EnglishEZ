"""Vẽ ảnh bìa bài học kiểu module "1000 từ vựng cơ bản MochiMochi".

Ảnh 480x320: nền gradient theo màu chủ đề, 1 emoji lớn ở giữa, 4 emoji nhỏ
xung quanh, thẻ trắng phía dưới có ô số bài + tên tiếng Anh + tên tiếng Việt.

Dùng:
    from make_cover import cover_data_uri
    uri = cover_data_uri(1, "Places", "Địa điểm", "🏘️", ["🏛️","⛪","🏭","🌳"], "orange")
"""
import base64, io, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

EMOJI_FONT = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
MED = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"

# (màu sáng, màu đậm, màu ô số)
PALETTES = {
    "orange": ((255, 236, 222), (246, 160, 110), (240, 140, 70)),
    "blue":   ((225, 240, 255), (120, 175, 245), (70, 135, 230)),
    "pink":   ((255, 232, 242), (240, 140, 185), (225, 95, 150)),
    "green":  ((228, 248, 232), (120, 205, 145), (60, 170, 100)),
    "purple": ((240, 232, 255), (170, 140, 240), (130, 95, 220)),
    "yellow": ((255, 248, 220), (250, 205, 90), (235, 165, 30)),
    "teal":   ((222, 248, 246), (95, 200, 195), (30, 160, 155)),
    "red":    ((255, 230, 228), (240, 125, 120), (220, 80, 75)),
}

W, H = 480, 320


def _emoji(ch, size):
    f = ImageFont.truetype(EMOJI_FONT, 109)
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((80, 80), ch, font=f, embedded_color=True, anchor="mm")
    bb = im.getbbox() or (0, 0, 160, 160)
    im = im.crop(bb)
    s = size / max(im.size)
    return im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)


def _paste(base, im, cx, cy, angle=0, shadow=True):
    if angle:
        im = im.rotate(angle, resample=Image.BICUBIC, expand=True)
    x, y = int(cx - im.width / 2), int(cy - im.height / 2)
    if shadow:
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        sh.putalpha(im.split()[3].point(lambda a: a * 0.18))
        sh = sh.filter(ImageFilter.GaussianBlur(6))
        base.alpha_composite(sh, (x + 3, y + 6))
    base.alpha_composite(im, (x, y))


def make_cover(num, title_en, title_vi, main, side, palette="orange"):
    light, dark, badge = PALETTES.get(palette, PALETTES["orange"])
    img = Image.new("RGBA", (W, H))
    # gradient chéo
    px = img.load()
    for y in range(H):
        for x in range(W):
            t = min(1, max(0, (x / W) * 0.65 + (y / H) * 0.35))
            px[x, y] = tuple(int(light[i] + (dark[i] - light[i]) * t) for i in range(3)) + (255,)
    # vòng tròn mờ trang trí (vẽ trên lớp riêng rồi trộn để giữ độ trong)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    od.ellipse((380, -60, 540, 100), fill=(255, 255, 255, 60))
    od.ellipse((-50, 150, 110, 310), fill=(255, 255, 255, 55))
    img.alpha_composite(ov)
    # emoji nhỏ xung quanh
    spots = [(70, 60, -12), (395, 52, 10), (75, 200, 8), (405, 190, -10)]
    for ch, (cx, cy, a) in zip(side[:4], spots):
        _paste(img, _emoji(ch, 62), cx, cy, a)
    # emoji chính
    _paste(img, _emoji(main, 150), W / 2, 140)
    # thẻ trắng
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle((16, 240, W - 16, H - 14), radius=18, fill=(255, 255, 255, 245))
    d.rounded_rectangle((32, 251, 76, 295), radius=10, fill=badge)
    fb = ImageFont.truetype(BOLD, 22)
    d.text((54, 273), str(num), font=fb, fill="white", anchor="mm")
    en = title_en
    size = 22
    while ImageFont.truetype(BOLD, size).getlength(en) > W - 130 and size > 14:
        size -= 1
    d.text((90, 262), en, font=ImageFont.truetype(BOLD, size), fill=(35, 35, 45), anchor="lm")
    vi = title_vi
    vsize = 16
    while ImageFont.truetype(MED, vsize).getlength(vi) > W - 130 and vsize > 11:
        vsize -= 1
    d.text((90, 286), vi, font=ImageFont.truetype(MED, vsize), fill=(110, 110, 120), anchor="lm")
    return img.convert("RGB")


def cover_data_uri(*a, **k):
    buf = io.BytesIO()
    make_cover(*a, **k).save(buf, "JPEG", quality=85, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


if __name__ == "__main__":
    make_cover(1, "Places", "Địa điểm trong khu phố", "🏘️", ["🏛️", "⛪", "🏭", "🌳"], "orange").save("/tmp/test_cover.jpg")
