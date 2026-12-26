#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""统一产品图 / banner 生成：抠图透明主体 + 统一工业背景 + 场景banner"""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

BASE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(BASE, "_assets_raw")
CUT = os.path.join(BASE, "cut")
OUT = os.path.join(BASE, "assets", "img")
os.makedirs(OUT, exist_ok=True)

ORANGE = (255, 90, 31)
DARK = (16, 22, 30)


def vgrad(size, top, bottom):
    w, h = size
    img = Image.new("RGB", (1, h))
    px = img.load()
    for y in range(h):
        t = y / max(1, h - 1)
        px[0, y] = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
    return img.resize((w, h), Image.BILINEAR)


def radial(size, inner, outer, cx=0.5, cy=0.45):
    w, h = size
    small = (w // 8, h // 8)
    img = Image.new("RGB", small)
    d = ImageDraw.Draw(img)
    sw, sh = small
    maxr = ((sw) ** 2 + (sh) ** 2) ** 0.5
    steps = 60
    for i in range(steps, 0, -1):
        t = i / steps
        col = tuple(int(inner[k] + (outer[k] - inner[k]) * t) for k in range(3))
        r = maxr * t
        d.ellipse([cx * sw - r, cy * sh - r * 0.75, cx * sw + r, cy * sh + r * 0.75], fill=col)
    return img.resize(size, Image.LANCZOS).filter(ImageFilter.GaussianBlur(6))


def add_floor_shadow(bg, box, strength=90):
    """box: 主体在画布上的包围盒"""
    x0, y0, x1, y1 = box
    sh = Image.new("L", bg.size, 0)
    d = ImageDraw.Draw(sh)
    w = (x1 - x0)
    h = max(10, int(w * 0.09))
    d.ellipse([x0 + int(w * 0.02), y1 - int(h * 0.5), x1 - int(w * 0.02), y1 + int(h * 0.55)], fill=strength)
    sh = sh.filter(ImageFilter.GaussianBlur(max(6, int(w * 0.02))))
    dark = Image.new("RGB", bg.size, (0, 0, 0))
    bg = Image.composite(Image.blend(bg, dark, 0.55), bg, sh.point(lambda v: int(v * 0.9)))
    return bg


def product_card(subject_path, bg_kind, size=(900, 900), pad=0.10):
    sub = Image.open(subject_path).convert("RGBA")
    if bg_kind == "studio":
        bg = radial(size, (246, 248, 250), (206, 214, 222))
    elif bg_kind == "dark":
        bg = radial(size, (44, 54, 66), (14, 18, 24))
    elif bg_kind == "blueprint":
        bg = vgrad(size, (18, 40, 62), (10, 22, 36))
        d = ImageDraw.Draw(bg)
        for x in range(0, size[0], 36):
            d.line([(x, 0), (x, size[1])], fill=(28, 58, 86))
        for y in range(0, size[1], 36):
            d.line([(0, y), (size[0], y)], fill=(28, 58, 86))
        bg = bg.filter(ImageFilter.GaussianBlur(0.6))
    else:  # warm
        bg = radial(size, (252, 244, 236), (216, 202, 190))

    maxw = int(size[0] * (1 - 2 * pad))
    maxh = int(size[1] * (1 - 2 * pad) * 0.92)
    r = min(maxw / sub.width, maxh / sub.height)
    sub = sub.resize((max(1, int(sub.width * r)), max(1, int(sub.height * r))), Image.LANCZOS)
    x = (size[0] - sub.width) // 2
    y = int(size[1] * 0.94) - sub.height
    bg = add_floor_shadow(bg, (x, y, x + sub.width, y + sub.height))
    bg.paste(sub, (x, y), sub)
    return bg


def scene_banner(photo, size=(1920, 620), darken=0.55, product=None, product_side="right", scale=0.78):
    ph = Image.open(photo).convert("RGB")
    tw, th = size
    r = max(tw / ph.width, th / ph.height)
    ph = ph.resize((int(ph.width * r + 1), int(ph.height * r + 1)), Image.LANCZOS)
    left = (ph.width - tw) // 2
    top = (ph.height - th) // 2
    ph = ph.crop((left, top, left + tw, top + th))
    ph = ImageEnhance.Color(ph).enhance(0.75)
    ph = ImageEnhance.Brightness(ph).enhance(darken)
    # 左侧深色渐变遮罩，保证文字可读
    ov = Image.new("L", size, 0)
    d = ImageDraw.Draw(ov)
    for x in range(tw):
        v = int(215 * max(0.0, 1 - x / (tw * 0.68)) + 60 * max(0.0, 1 - x / (tw * 0.9)))
        d.line([(x, 0), (x, th)], fill=min(225, v))
    dark = Image.new("RGB", size, (8, 12, 18))
    ph = Image.composite(dark, ph, ov)
    if product:
        sub = Image.open(product).convert("RGBA")
        mh = int(th * scale)
        r2 = mh / sub.height
        sub = sub.resize((int(sub.width * r2), mh), Image.LANCZOS)
        # 与实景光线统一：压暗、降饱和、底部渐暗
        rgb = sub.convert("RGB")
        rgb = ImageEnhance.Color(rgb).enhance(0.82)
        rgb = ImageEnhance.Brightness(rgb).enhance(0.78)
        rgb = ImageEnhance.Contrast(rgb).enhance(1.04)
        g = Image.new("L", sub.size, 0)
        dg = ImageDraw.Draw(g)
        gh = sub.height
        for yy in range(gh):
            t = yy / max(1, gh - 1)
            dg.line([(0, yy), (sub.width, yy)], fill=int(120 * max(0.0, (t - 0.55) / 0.45)))
        rgb = Image.composite(Image.new("RGB", sub.size, (10, 12, 14)), rgb, g)
        sub = Image.merge("RGBA", (*rgb.split(), sub.split()[3]))
        x = tw - sub.width - int(tw * 0.04) if product_side == "right" else int(tw * 0.04)
        y = th - sub.height + int(th * 0.05)
        ph = add_floor_shadow(ph, (x, y, x + sub.width, y + sub.height), strength=120)
        ph.paste(sub, (x, y), sub)
    return ph


def main():
    p5, p19 = os.path.join(CUT, "image5.png"), os.path.join(CUT, "image19.png")
    p18 = os.path.join(CUT, "image18.png")
    ba, bb = os.path.join(CUT, "brand_a_cut.png"), os.path.join(CUT, "brand_b_cut.png")
    subjects = {"cab_a": ba, "cab_b": bb, "skid": p5, "cab_red": p19, "rack": p18}

    # 产品卡片图（统一背景，5主体 x 3背景）
    idx = 0
    for name in ["cab_a", "skid", "cab_red", "rack", "cab_b"]:
        for bgk in ["studio", "dark", "blueprint"]:
            idx += 1
            im = product_card(subjects[name], bgk)
            im.save(os.path.join(OUT, f"product-{idx:02d}.webp"), quality=84, method=6)
    print("product cards:", idx)

    # 场景实拍图（统一裁切压缩，用于内容页插图/图集）
    scenes = ["image15", "image16", "image17", "image10", "image11", "image7", "image9", "image6", "image8", "image20", "image12", "image13"]
    for i, s in enumerate(scenes, 1):
        im = Image.open(os.path.join(RAW, s + ".jpeg")).convert("RGB")
        im.thumbnail((1280, 1280), Image.LANCZOS)
        im.save(os.path.join(OUT, f"scene-{i:02d}.webp"), quality=82, method=6)

    # banner
    banners = {
        "banner-home": ("image15", "cab_a", "right", 0.50),
        "banner-product": ("image17", "skid", "right", 0.55),
        "banner-case": ("image11", "cab_red", "right", 0.52),
        "banner-news": ("image10", "cab_b", "right", 0.55),
        "banner-about": ("image16", "skid", "right", 0.55),
        "banner-contact": ("image15", "cab_red", "right", 0.55),
        "banner-tech": ("image9", "cab_a", "right", 0.60),
        "banner-en": ("image16", "cab_b", "right", 0.52),
    }
    for name, (photo, prod, side, sc) in banners.items():
        im = scene_banner(os.path.join(RAW, photo + ".jpeg"), product=subjects[prod], product_side=side, scale=sc)
        im.save(os.path.join(OUT, name + ".jpg"), quality=84, optimize=True, progressive=True)

    # 微信二维码 & 微信分享图
    qr = Image.open(os.path.join(RAW, "image1.jpeg")).convert("RGB")
    qr = qr.resize((420, 420), Image.LANCZOS)
    qr.save(os.path.join(OUT, "wechat-qr.png"))
    # og 图
    og = Image.open(os.path.join(OUT, "banner-home.jpg")).resize((1200, 630), Image.LANCZOS)
    og.save(os.path.join(OUT, "og-cover.jpg"), quality=85, optimize=True)
    # logo
    make_logo(os.path.join(OUT, "logo.svg"), os.path.join(OUT, "favicon.svg"))
    print("banners/scenes done")


def make_logo(svg_path, fav_path):
    svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 330 52" width="330" height="52">
  <rect x="0" y="6" width="40" height="40" rx="10" fill="#ff5a1f"/>
  <path d="M20 15 L32 37 H8 Z" fill="#fff"/>
  <path d="M20 24 L24.5 32 H15.5 Z" fill="#ff5a1f"/>
  <text x="52" y="26" font-family="'PingFang SC','Microsoft YaHei',sans-serif" font-size="21" font-weight="700" fill="#0f1c29">济南能华机电</text>
  <text x="53" y="43" font-family="Arial,Helvetica,sans-serif" font-size="11" letter-spacing="2.2" fill="#ff5a1f">NH POWER</text>
  <text x="196" y="43" font-family="Arial,Helvetica,sans-serif" font-size="9.5" letter-spacing="1.1" fill="#8b9aa8">PIPE PREHEATING</text>
</svg>'''
    open(svg_path, "w", encoding="utf-8").write(svg)
    fav = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="11" fill="#ff5a1f"/><path d="M24 11 L38 38 H10 Z" fill="#fff"/><path d="M24 23 L29 33 H19 Z" fill="#ff5a1f"/></svg>'''
    open(fav_path, "w", encoding="utf-8").write(fav)


if __name__ == "__main__":
    main()
