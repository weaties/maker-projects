# /// script
# dependencies = ["pillow"]
# ///
"""Dimension callouts on the orthographic views (out/view-end.png, out/view-side.png) -> out/elev-*.png.
Scales come from the cameras in build.sh: ortho height = 0.8 x distance over 1000 px."""
from PIL import Image, ImageDraw, ImageFont
IN = 25.4
def font(sz):
    for f in ("/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/System/Library/Fonts/Helvetica.ttc"):
        try: return ImageFont.truetype(f, sz)
        except OSError: pass
    return ImageFont.load_default()
F, FS = font(26), font(20)
INK, RED = (25, 40, 70), (190, 50, 40)

def ftin(mm):
    i = round(mm / IN * 2) / 2; ft, r = divmod(i, 12)
    r = f"{r:g}"
    return f"{int(ft)}′ {r}″" if ft else f"{r}″"

def vdim(d, x, y1, y2, text, col=INK, left=False):
    d.line([(x, y1), (x, y2)], fill=col, width=3)
    for y in (y1, y2): d.line([(x - 12, y), (x + 12, y)], fill=col, width=3)
    w = d.textlength(text, font=F); ym = (y1 + y2) / 2 - 15
    xt = x - w - 16 if left else x + 16
    d.rectangle([xt - 6, ym - 4, xt + w + 6, ym + 34], fill=(255, 255, 255))
    d.text((xt, ym), text, font=F, fill=col)

def hdim(d, y, x1, x2, text, col=INK, above=True):
    d.line([(x1, y), (x2, y)], fill=col, width=3)
    for x in (x1, x2): d.line([(x, y - 12), (x, y + 12)], fill=col, width=3)
    w = d.textlength(text, font=F); xt = (x1 + x2) / 2 - w / 2; yt = y - 42 if above else y + 10
    d.rectangle([xt - 6, yt - 2, xt + w + 6, yt + 34], fill=(255, 255, 255))
    d.text((xt, yt), text, font=F, fill=col)

def note(d, xy, text, col=INK, f=FS):
    x, y = xy
    lines = text.split("\n"); w = max(d.textlength(l, font=f) for l in lines)
    d.rectangle([x - 6, y - 4, x + w + 6, y + 26 * len(lines) + 2], fill=(255, 255, 255))
    for k, l in enumerate(lines): d.text((x, y + 26 * k), l, font=f, fill=col)

# ---- end view: from the door, camera target (x=1200, z=1400), distance 5200
s = 1000 / (0.8 * 5200)
X = lambda x_in: 800 + (x_in * IN - 1200) * s
Z = lambda z_in: 500 - (z_in * IN - 1400) * s
im = Image.open("out/view-end.png").convert("RGB"); d = ImageDraw.Draw(im)
vdim(d, X(136), Z(0), Z(78), "6′ 6″ clear (stowed)", left=True)
vdim(d, X(150), Z(78), Z(108), "2′ 6″")
hdim(d, Z(112) - 14, X(102), X(142), "40″ rack")
note(d, (X(30), Z(78) + 10), "door track: ~3½″ from the rack\nASSUMES 16′ door centred in a 24′ garage\nneed ≥ 46″ from side wall to track", RED)
note(d, (X(-40), Z(0) - 150), "looking in from the driveway (front wall hidden)")
im.save("out/elev-end.png")

# ---- side view: from the left (-X), target (y=0, z=1400), distance 8200; screen right = -Y (door)
s = 1000 / (0.8 * 8200)
Y = lambda y_in: 800 - y_in * IN * s
Z = lambda z_in: 500 - (z_in * IN - 1400) * s
im = Image.open("out/view-side.png").convert("RGB"); d = ImageDraw.Draw(im)
hdim(d, Z(108) - 50, Y(138), Y(-84), "18′ 6″ rack")
vdim(d, Y(-96), Z(0), Z(43.9), "3′ 8″ lowered", RED, left=True)
vdim(d, Y(-130), Z(0), Z(78), "6′ 6″ stowed")
note(d, (Y(136), Z(108) + 70), "hinge at the back wall end")
note(d, (Y(40), Z(40)), "lowered 9° for loading (solid)\nstowed against the ceiling (blue ghost)")
note(d, (Y(-60), Z(108) + 40), "lift blocks +\nline to wall tackle", f=FS)
note(d, (Y(140), Z(0) + 20), "BACK WALL", f=FS); note(d, (Y(-120), Z(0) + 20), "DOOR", f=FS)
im.save("out/elev-side.png")
print("ok")
