#!/usr/bin/env python3
"""Draw the entry picture for make.fun bounty #625, Cutest Cat Photo Contest.

One adorable ginger kitten, big in frame, sitting upright on a cozy blanket
in a warm sunbeam, head tilted, big amber eyes on the viewer, one front paw
lifted playfully, a small ball of yarn beside it.

Technique: flat-color vector art with soft shading, drawn at 2x scale
(2048x2048) and downscaled to 1024x1024 with LANCZOS so every edge is
smooth. No photos, no external images, no network. Pure Pillow.
"""

from PIL import Image, ImageDraw, ImageFilter, ImageFont

S = 2                      # supersample factor
W = 1024 * S               # working canvas size (2048)
CX = W // 2                # horizontal centre (1024)

GINGER = (232, 148, 74)        # main coat
GINGER_DARK = (198, 110, 45)   # stripes / shading
GINGER_LIGHT = (245, 183, 120) # highlights
CREAM = (252, 235, 205)        # muzzle / chest / belly
PINK = (244, 150, 150)         # nose / inner ear / beans
PINK_SOFT = (250, 190, 180)    # blush
AMBER = (232, 164, 61)         # iris
AMBER_DARK = (176, 110, 24)    # iris rim
BROWN = (94, 58, 32)           # outlines / mouth / whiskers
CORAL = (224, 92, 80)          # yarn ball


def vgrad(top, bottom):
    """Vertical gradient image, top colour -> bottom colour."""
    strip = Image.new("RGB", (1, 256))
    px = strip.load()
    for y in range(256):
        t = y / 255.0
        px[0, y] = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
    return strip.resize((W, W))


def soft_ellipse(layer, box, fill, blur):
    """Draw an ellipse on its own layer, blur it, composite back."""
    tmp = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    d = ImageDraw.Draw(tmp)
    d.ellipse(box, fill=fill)
    tmp = tmp.filter(ImageFilter.GaussianBlur(blur))
    layer.alpha_composite(tmp)


def whiskers(d, side, base_x, base_y):
    """Three thin whiskers fanning out from one side of the muzzle."""
    for i, (dx, dy) in enumerate([(150, -38), (165, 4), (150, 46)]):
        x2 = base_x + side * dx
        y2 = base_y + dy + (i - 1) * 6
        d.line([(base_x + side * 30, base_y + (i - 1) * 18),
                (x2, y2)], fill=BROWN + (170,), width=5)


def main():
    # ---- warm background: cream top fading to soft peach -------------------
    img = vgrad((253, 238, 214), (246, 196, 152)).convert("RGBA")

    # ---- soft diagonal sunbeam ---------------------------------------------
    beam = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    bd = ImageDraw.Draw(beam)
    bd.polygon([(300, 0), (1050, 0), (1750, W), (1000, W)],
               fill=(255, 250, 230, 70))
    beam = beam.filter(ImageFilter.GaussianBlur(90))
    img.alpha_composite(beam)

    # ---- cozy blanket across the bottom ------------------------------------
    bl = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    bld = ImageDraw.Draw(bl)
    bld.rounded_rectangle([(60, 1700), (W - 60, W + 40)], radius=90,
                          fill=(233, 168, 124, 255))
    bld.rounded_rectangle([(60, 1700), (W - 60, 1790)], radius=45,
                          fill=(244, 196, 152, 255))
    for x in range(200, W - 140, 220):  # small woven dashes
        bld.rounded_rectangle([(x, 1880), (x + 70, 1940)], radius=30,
                              fill=(252, 226, 190, 255))
    img.alpha_composite(bl)

    # ---- soft shadow under the cat -----------------------------------------
    soft_ellipse(img, (CX - 560, 1820, CX + 560, 1960), (90, 50, 25, 70), 40)

    # ---- tail: curls out to the left, tip resting on the blanket -----------
    # Drawn as one smooth tapered curve: a thick line for the tail, then two
    # short cross-bands for tabby striping, and a rounded lighter tip.
    tail = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    td = ImageDraw.Draw(tail)
    td.line([(760, 1500), (560, 1660), (420, 1800), (360, 1900)],
            fill=GINGER + (255,), width=95, joint="curve")
    td.line([(600, 1620), (545, 1690)], fill=GINGER_DARK + (255,), width=92)
    td.line([(460, 1760), (415, 1830)], fill=GINGER_DARK + (255,), width=90)
    td.ellipse([(315, 1855), (405, 1945)], fill=GINGER_LIGHT + (255,))
    img.alpha_composite(tail)

    # ---- body: sitting torso ------------------------------------------------
    body = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    d = ImageDraw.Draw(body)
    d.ellipse([(CX - 390, 1020), (CX + 390, 1860)], fill=GINGER + (255,))
    # side shading so the torso reads round, not flat
    d.ellipse([(CX + 180, 1060), (CX + 390, 1840)], fill=GINGER_DARK + (60,))
    d.ellipse([(CX - 390, 1060), (CX - 180, 1840)], fill=GINGER_LIGHT + (70,))
    # fluffy cream chest with a scalloped lower edge
    d.ellipse([(CX - 250, 1180), (CX + 250, 1760)], fill=CREAM + (255,))
    for i, sx in enumerate(range(CX - 240, CX + 241, 80)):
        d.ellipse([(sx - 45, 1640), (sx + 45, 1760)], fill=CREAM + (255,))
    # tabby stripes hugging the shoulders, kept inside the torso silhouette
    for y in (1150, 1270, 1390):
        d.arc([(CX - 330, y), (CX - 60, y + 200)], start=250, end=320,
              fill=GINGER_DARK + (255,), width=24)
        d.arc([(CX + 60, y), (CX + 330, y + 200)], start=220, end=290,
              fill=GINGER_DARK + (255,), width=24)
    # back feet tucked at the base
    d.ellipse([(CX - 400, 1760), (CX - 130, 1900)], fill=GINGER + (255,))
    d.ellipse([(CX + 130, 1760), (CX + 400, 1900)], fill=GINGER + (255,))
    d.ellipse([(CX - 360, 1800), (CX - 170, 1890)], fill=CREAM + (255,))
    d.ellipse([(CX + 170, 1800), (CX + 360, 1890)], fill=CREAM + (255,))
    img.alpha_composite(body)

    # ---- front legs: left paw planted, right paw lifted playfully ----------
    legs = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    ld = ImageDraw.Draw(legs)
    # planted left paw
    ld.ellipse([(CX - 330, 1560), (CX - 90, 1900)], fill=GINGER + (255,))
    ld.ellipse([(CX - 300, 1760), (CX - 120, 1900)], fill=CREAM + (255,))
    # raised right arm: a short stroke, then a round paw clearly wider than
    # the arm so it reads as a paw, not a slab
    ld.line([(CX + 150, 1330), (CX + 290, 1490)], fill=GINGER + (255,),
            width=125)
    ld.ellipse([(CX + 195, 1430), (CX + 425, 1660)], fill=GINGER + (255,))
    # pink toe beans on the lifted paw
    for bx, by in [(CX + 280, 1490), (CX + 330, 1480), (CX + 378, 1500)]:
        ld.ellipse([(bx - 20, by - 24), (bx + 20, by + 24)],
                   fill=PINK + (255,))
    ld.ellipse([(CX + 282, 1522), (CX + 376, 1598)], fill=PINK_SOFT + (255,))
    img.alpha_composite(legs)

    # ---- head, drawn on its own layer so it can tilt -----------------------
    head = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    hd = ImageDraw.Draw(head)
    hx, hy = CX, 760          # head centre
    # ears
    hd.polygon([(hx - 380, 560), (hx - 300, 260), (hx - 60, 520)],
               fill=GINGER + (255,))
    hd.polygon([(hx + 380, 560), (hx + 300, 260), (hx + 60, 520)],
               fill=GINGER + (255,))
    hd.polygon([(hx - 315, 500), (hx - 275, 330), (hx - 140, 480)],
               fill=PINK + (255,))
    hd.polygon([(hx + 315, 500), (hx + 275, 330), (hx + 140, 480)],
               fill=PINK + (255,))
    # skull
    hd.ellipse([(hx - 430, hy - 380), (hx + 430, hy + 380)],
               fill=GINGER + (255,))
    # cheek fluff: two soft tufts tucked into the jawline, not sticking out
    for sx in (-1, 1):
        hd.ellipse([(hx + sx * 395 - 30, hy + 130),
                    (hx + sx * 395 + 30, hy + 210)], fill=GINGER + (255,))
    # forehead tabby stripes
    for i, ox in enumerate((-150, -50, 50, 150)):
        hd.line([(hx + ox, hy - 330), (hx + ox - 12, hy - 230)],
                fill=GINGER_DARK + (255,), width=26)
    # cream muzzle
    hd.ellipse([(hx - 215, hy + 130), (hx + 215, hy + 330)],
               fill=CREAM + (255,))
    # blush
    soft_ellipse(head, (hx - 360, hy + 150, hx - 180, hy + 260),
                 PINK_SOFT + (120,), 18)
    soft_ellipse(head, (hx + 180, hy + 150, hx + 360, hy + 260),
                 PINK_SOFT + (120,), 18)
    # big amber eyes
    for ex in (hx - 175, hx + 175):
        hd.ellipse([(ex - 92, hy - 110), (ex + 92, hy + 110)],
                   fill=(255, 255, 255, 255))
        hd.ellipse([(ex - 82, hy - 100), (ex + 82, hy + 100)],
                   fill=AMBER + (255,))
        hd.ellipse([(ex - 82, hy - 100), (ex + 82, hy + 100)],
                   outline=AMBER_DARK + (255,), width=8)
        hd.ellipse([(ex - 24, hy - 62), (ex + 24, hy + 62)],
                   fill=(30, 20, 12, 255))
        hd.ellipse([(ex - 48, hy - 88), (ex - 2, hy - 42)],
                   fill=(255, 255, 255, 255))
        hd.ellipse([(ex + 34, hy + 42), (ex + 58, hy + 66)],
                   fill=(255, 255, 255, 220))
    # pink nose + tiny mouth
    hd.polygon([(hx - 52, hy + 185), (hx + 52, hy + 185), (hx, hy + 245)],
               fill=PINK + (255,))
    hd.arc([(hx - 70, hy + 235), (hx, hy + 315)], start=10, end=170,
           fill=BROWN + (255,), width=9)
    hd.arc([(hx, hy + 235), (hx + 70, hy + 315)], start=10, end=170,
           fill=BROWN + (255,), width=9)
    # whiskers
    whiskers(hd, -1, hx - 190, hy + 215)
    whiskers(hd, 1, hx + 190, hy + 215)
    # gentle head tilt: the curious look
    head = head.rotate(-7, center=(hx, hy), resample=Image.BICUBIC)
    img.alpha_composite(head)

    # ---- yarn ball beside the lifted paw ------------------------------------
    yarn = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    yd = ImageDraw.Draw(yarn)
    yx, yy, yr = 1560, 1740, 105
    yd.ellipse([(yx - yr, yy - yr), (yx + yr, yy + yr)], fill=CORAL + (255,))
    for a in range(-70, 71, 35):
        yd.arc([(yx - yr, yy - yr), (yx + yr, yy + yr)], start=a, end=a + 130,
               fill=(176, 52, 44, 255), width=14)
    yd.arc([(yx - yr, yy - yr), (yx + yr, yy + yr)], start=200, end=330,
           fill=(240, 140, 125, 255), width=12)
    # loose strand curling from the ball toward the lifted paw
    yd.line([(yx - 70, yy - 60), (1450, 1620), (1330, 1560), (1300, 1520)],
            fill=CORAL + (255,), width=16, joint="curve")
    img.alpha_composite(yarn)

    # ---- gentle vignette so the cat stays the clear subject -----------------
    vig = Image.radial_gradient("L").resize((W, W))
    dark = Image.new("RGBA", (W, W), (60, 30, 10, 255))
    img.paste(dark, (0, 0), vig.point(lambda p: int((255 - p) * 0.22)))

    # ---- tiny caption, bottom centre, never competing with the cat ----------
    img = img.convert("RGB")
    d = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", 44)
    except OSError:
        font = ImageFont.load_default()
    caption = "Milo \u2014 professional sunbeam thief"
    bbox = d.textbbox((0, 0), caption, font=font)
    tw = bbox[2] - bbox[0]
    d.text((CX - tw // 2, W - 72), caption, font=font, fill=(122, 74, 44))

    # ---- downscale to the 1024x1024 entry -----------------------------------
    img = img.resize((1024, 1024), Image.LANCZOS)
    img.save("entry.png", optimize=True)
    print("saved entry.png 1024x1024")


if __name__ == "__main__":
    main()
