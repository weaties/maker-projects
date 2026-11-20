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

# World coordinates: +X east, +Y north.
# ---- end view: from the north (man door) looking south, target (x=0, z=1400), distance 4900; screen right = -X (west)
s = 1000 / (0.8 * 4900)
X = lambda x_in: 800 - x_in * IN * s
Z = lambda z_in: 500 - (z_in * IN - 1400) * s
im = Image.open("out/view-end.png").convert("RGB"); d = ImageDraw.Draw(im)
vdim(d, X(19), Z(0), Z(79), "6′ 7″ clear (stowed)")
vdim(d, X(80), Z(79), Z(105), "2′ 2″", left=True)
hdim(d, Z(112) - 14, X(75.25), X(23.25), "52″ rack (3 joists)")
hdim(d, Z(0) + 24, X(119.25), X(49.25), "70″ east wall to door centre", above=False)
note(d, (X(-20), Z(96)), "looking south through the man door (north wall see-through)")
note(d, (X(-20), Z(0) - 120), "rack centred on the man door so bags slide\nstraight in from outside", RED)
im.save("out/elev-end.png")

# ---- side view: from the west, target (y=0, z=1400), distance 7400; screen right = -Y (south)
s = 1000 / (0.8 * 7400)
Y = lambda y_in: 800 - y_in * IN * s
Z = lambda z_in: 500 - (z_in * IN - 1400) * s
im = Image.open("out/view-side.png").convert("RGB"); d = ImageDraw.Draw(im)
hdim(d, Z(112) - 30, Y(92.7), Y(-123.3), "18′ rack")
vdim(d, Y(86), Z(0), Z(45.8), "3′ 10″ lowered", RED)
vdim(d, Y(100), Z(0), Z(79), "6′ 7″ stowed", left=True)
hdim(d, Z(0) - 30, Y(129.3), Y(90.3), "3′ 3″", above=True)
note(d, (Y(-20), Z(105) + 50), "hinge 6″ off the south wall:\nits bottom swings ~3½″ back when lowered")
note(d, (Y(10), Z(30)), "lowered 9° for loading (solid)\nstowed against the joists (blue ghost)")
note(d, (Y(-100), Z(0) + 20), "SOUTH WALL", f=FS); note(d, (Y(128), Z(0) + 20), "MAN DOOR (north)", f=FS)
im.save("out/elev-side.png")
print("ok")
