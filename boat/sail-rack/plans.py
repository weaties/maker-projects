"""Construction plans for the sail rack: cut list, dimensioned SVG diagrams and the shopping list.

Reads the parameters from sail-rack.json, so the plans follow the model.
  python3 plans.py  ->  out/plan-*.svg, out/cut-list.md, out/shopping-list.md, out/plans.json
All dimensions in inches.
"""
import json, math, re
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE / "out"

# ---------------- parameters from the model ----------------
def load_params():
    P = {}
    for c in json.loads((HERE / "sail-rack.json").read_text())["commands"]:
        if c["command"] != "parameters.add": continue
        e = c["params"]["expression"]
        e = re.sub(r"(?<![A-Za-z_])ft\b", "*12", e)
        e = re.sub(r"(?<![A-Za-z_])in\b", "*1", e)
        e = re.sub(r"(?<![A-Za-z_])deg\b", "*pi/180", e)
        e = e.replace("^", "**")
        P[c["params"]["name"]] = eval(e, {"atan": math.atan, "sqrt": math.sqrt, "cos": math.cos, "sin": math.sin, "pi": math.pi}, P)
    return P
P = load_params()
W, L, H, lt, lw, st = P["rack_W"], P["rack_L"], P["rack_H"], P["lt"], P["lw"], P["st"]
pp, joc = P["pp"], P["joist_oc"]
post_h = H - 2 * lw
inner = W - 2 * lt
dlen = P["dlen"]; dang = math.degrees(P["dang"])
east_gap = P["GW"] / 2 - P["xo"]            # east wall to the rack's east side
joist_y = [lw / 2 + i * pp for i in range(6)]  # floor joist / post centres from the north end

def fmt(x):
    """inches -> 18' 0"  or  42 1/2" (nearest 1/16)."""
    neg = x < 0; x = abs(x)
    f = Fraction(round(x * 16), 16)
    ft, rem = divmod(f, 12)
    whole = int(rem); frac = rem - whole
    s = (f"{whole}" if whole or not frac else "") + (f" {frac.numerator}/{frac.denominator}" if frac else "")
    s = s.strip() or "0"
    if x < 60: ft = 0; s = (f"{int(f)}" if int(f) or not frac else "") + (f" {frac.numerator}/{frac.denominator}" if frac else ""); s = s.strip() or "0"
    out = (f"{int(ft)}′ {s}″" if ft else f"{s}″")
    return ("-" if neg else "") + out

# ---------------- cut list ----------------
slat_breaks = [0, joist_y[2], joist_y[4], L]
slat_pieces = [slat_breaks[i + 1] - slat_breaks[i] for i in range(3)]
CUTS = [
    ("A", "Top rail", "2x4", 2, L, "full length; 9/16″ hole for the pin 2″ from the south end, 1 3/4″ down"),
    ("B", "Bottom rail", "2x4", 2, L, "full length"),
    ("C", "Post", "2x4", 12, post_h, f"6 per side at {fmt(pp)} centres"),
    ("D", "Floor joist", "2x4", 6, inner, "on edge, in LUS24 hangers, under each post pair"),
    ("E", "Hinge cross", "2x4", 2, inner, "two 2x4s face-screwed, between the top rails 4″ in from the south end (clear of the pin)"),
    ("F", "Diagonal brace", "1x4", 9, dlen, f"cut ends to fit at about {dang:.0f}°; 5 east, 4 west (none in the west side's south bay)"),
    ("G", "Floor slat", "1x4", 15, None, "5 rows; each row = " + " + ".join(fmt(x) for x in slat_pieces) + ", joints over floor joists 3 and 5"),
    ("H", "End gate", "1x6", 1, inner, "loose; drops between the north posts"),
    ("J", "Corner gusset", "½″ ply", 2, 12, "12″ × 12″ triangles, west side, south bay (top and bottom corners)"),
    ("K", "Ceiling blocking", "2x4", 6, joc - lt, "between joists: 2 for the pin hooks, 2 north blocks, 2 south blocks"),
]

# ---------------- shopping list (Home Depot) ----------------
HD = "https://www.homedepot.com/p/"
SHOP = [
    ("Lumber", [
        ("2 in. x 4 in. x 18 ft. SPF #2", "Model 0133170", 4, "rails A, B (pick straight ones)", HD + "324867853"),
        ("2 in. x 4 in. x 8 ft. #2 stud", "Model 1020 (SYP)", 10, "posts, floor joists, hinge cross, blocking", HD + "305625813"),
        ("1 in. x 4 in. x 8 ft. whitewood common board", "Model 914681", 18, "slats (13) and braces (5)", HD + "318370631"),
        ("1 in. x 6 in. x 8 ft. whitewood common board", "Model 914770", 1, "end gate", HD + "100028725"),
        ("1/2 in. x 2 ft. x 4 ft. sanded plywood project panel", "Model 00087", 1, "corner gussets", HD + "205748517"),
    ]),
    ("Framing hardware", [
        ("Simpson Strong-Tie LUS24 face-mount hanger, 2x4", "LUS24", 12, "floor joists to bottom rails", HD + "100375343"),
        ("Joist hanger nails 10d x 1-1/2 in. (or Simpson SD9112 screws)", "any, 1 lb", 1, "for the hangers", None),
        ("SPAX #10 x 3 in. construction screws, 5 lb", "4191670500757", 1, "frame, blocking", HD + "206680915"),
        ("SPAX #8 x 1-1/4 in. flat head screws, 1 lb", "4101010400326", 2, "slats, braces, gussets", HD + "202040997"),
    ]),
    ("Hinge and lift points", [
        ("Everbilt 1/2 in. x 6 ft. zinc threaded rod", "Model 23041", 1, f"hinge pin, cut to {fmt(W + 6)}", HD + "332733421"),
        ("1/2 in. hex nuts and 1/2 in. flat washers", "bin", "6 + 6", "pin: nut each side of each rail + outer washers", None),
        ("Everbilt 3/8 in. x 5 in. lag thread screw hook", "Model 806996", 2, "pin hooks, into the hinge blocking", HD + "204273858"),
        ("Everbilt 3/8 in. x 4 in. galvanized eye bolt with nut", "Model 813516", 2, "north lift eyes, through the top rails", None),
        ("Everbilt 3/8 in. x 4 in. galvanized forged screw eye", "Model 48316", 10, "6 blocks, 2 tackle anchors, 2 safety", HD + "203436092"),
    ]),
    ("Rigging", [
        ("Hillman 3 in. single sheave heavy-duty swivel pulley (2-pack)", "Model 852490.0", 3, "4 lift blocks + 2 head blocks", HD + "203810033"),
        ("TUF-TUG 4:1 rope hoist block and tackle, 700 lb, cam lock", "TTRH700-50", 2, "one per end, on the north and south walls", HD + "315534632"),
        ("SGT KNOTS 3/8 in. x 100 ft. double braid polyester rope", "RH-DBPRope-38x100-White", 1, "4 lift lines (about 55 ft) + safety tails", HD + "333499804"),
        ("Everbilt 6 in. nylon dock cleat", "Model 41714", 2, "backup tie-off beside each tackle", HD + "205883081"),
        ("Everbilt 3/8 in. x 2 in. swivel spring snap", "Model 43984", 2, "safety tails at the north end", HD + "205883092"),
    ]),
]

# ---------------- build and install steps ----------------
north_gap = P["GD"] / 2 + P["yf"] if False else None
def steps():
    GD = P["GD"]; yb, yf = P["yb"], P["yf"]             # u-coordinates (south-pointing) from the model
    from_n = GD / 2 + yf                                  # north wall to the free end (stowed)
    pin_s = GD / 2 - P["hy"]                              # south wall to the pin centre
    west_face = P["GW"] / 2 - P["xi"]
    lumber_lb = round(((4 * L + 12 * post_h + 8 * inner) / 12) * 1.25 + ((15 * L / 3 + 9 * dlen) / 12) * 0.5 + 4, -1)
    B = [
        ("Check the site", [
            f"Measure the ceiling height to the bottom of the joists along the rack line. The plans assume {fmt(P['GH'])}; the rack hangs {fmt(P['top_gap'])} below the joists, so its bottom ends up {fmt(P['zb'])} off the floor.",
            f"Confirm the joists run north–south at {fmt(joc)}. At 16″ spacing, stop: the rack width changes.",
            f"Measure from the east wall to the centre of the man door ({fmt(P['man_x'])} in the plans). The rack is centred on it.",
        ]),
        ("Build the two side trusses (drawing 1)", [
            "Pick the four straightest 18′ 2x4s for the rails. Crown up on the top rails.",
            f"Mark post centres every {fmt(pp)} from the north end; the first and last posts sit flush with the rail ends.",
            "Lay a top rail, bottom rail and six posts flat on the floor. Two 3″ screws through each rail into each post end.",
            f"Screw the 1x4 braces (F) to the outside face, alternating direction as drawn, three 1¼″ screws at each end. The west truss leaves out the south-bay brace; glue and screw a ½″ plywood gusset (J) into its two south corners instead.",
            "Drill a 9/16″ hole through each top rail 2″ from the south end, centred on the rail height, for the pin. Drill a 7/16″ hole 2″ from the north end for each lift eye bolt.",
        ]),
        ("Join them into the rack (drawing 2)", [
            f"Stand the trusses up {fmt(inner)} apart (inside faces), braces outward.",
            "Fit a floor joist (D) between the bottom rails at every post pair in LUS24 hangers, tops flush with the rails.",
            "Measure both diagonals; nudge the frame until they match, then fit the hinge cross (E, two 2x4s face-screwed) between the top rails 4″ in from the south end, so the pin passes behind it; two 3″ screws through each rail per 2x4.",
            "Screw down the five rows of 1x4 slats (G), two 1¼″ screws at every joist crossing. Joints land on floor joists 3 and 5.",
            f"Bolt the north lift eye bolts through the top rails, eye on the outside. Cut the threaded rod to {fmt(W + 6)}, push it through both pin holes with a nut and washer either side of each rail, and leave 3″ sticking out each side.",
            f"The empty rack weighs roughly {int(lumber_lb)} lb.",
        ]),
        ("Prepare the ceiling (drawings 3 and 4)", [
            f"Mark the rack outline on the joists: east side {fmt(east_gap)} from the east wall, west side {fmt(west_face)}, south end {fmt(P['back_gap'])} from the south wall.",
            f"Low blocking (K) for the pin hooks: in the bays just outside the two outer joists, centred {fmt(pin_s)} from the south wall, bottoms flush with the joists. Screw a hook up into each so it hangs about 4″ below the joists, opening facing north.",
            f"High blocking (K) for the pulley blocks, tops flush with the joists, in the same outside bays: south pair about {fmt(pin_s + 1.25)} from the south wall, north pair {fmt(from_n + 2)} from the north wall. Forged screw eye up into each, then hang a 3″ block.",
            "Head blocks: a forged screw eye into the wall framing just under the ceiling at each tackle position (north wall 30″ from the east wall, east of the man door; south wall about 20″ west of the rack). Tackle anchor eye into a stud about 30″ off the floor below it, and a cleat beside it.",
        ]),
        ("Hang and rig it (drawing 5)", [
            "Two step ladders and four people for the lift, or lift it on the tackles once they are rigged.",
            "Drop the pin into the hooks first, south end up. Then lift the north end until the top rails sit 2″ below the joists.",
            "Reeve each end: line from each lift point up through its block, along the bay to the wall, over the head block, down to the tackle's moving block. Tie both lines of an end to that block and adjust them so the rack hangs level side to side.",
            "Clip the north safety snaps to their screw eyes whenever the rack is up.",
        ]),
        ("Test before loading", [
            "Lower the north end empty, then with a couple of bags. It should stop with the bottom about 3′ 10″ off the floor and 3′ 3″ from the north wall.",
            "Lower the south end the same way; the hinge end should clear the south wall by about 2½″ on the way down.",
            "One end at a time, always. Nobody stands under it while it moves.",
        ]),
    ]
    return B, lumber_lb

# ---------------- SVG helpers ----------------
INK, DIM, ACC, FILL, FILL2, MUTE = "#1d2a3f", "#2d5a8c", "#b5382c", "#e8cfa0", "#f3e3c3", "#8a96a8"
class Svg:
    def __init__(s, w, h): s.w, s.h, s.el = w, h, []
    def add(s, x): s.el.append(x)
    def rect(s, x, y, w, h, fill=FILL, stroke=INK, sw=1.2, extra=""):
        s.add(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')
    def poly(s, pts, fill=FILL2, stroke=INK, sw=1.2):
        s.add('<polygon points="' + " ".join(f"{x:.2f},{y:.2f}" for x, y in pts) + f'" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    def line(s, x1, y1, x2, y2, c=INK, sw=1.2, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        s.add(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{c}" stroke-width="{sw}"{d}/>')
    def circle(s, x, y, r, fill="#fff", stroke=INK, sw=1.2):
        s.add(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    def text(s, x, y, t, size=13, c=INK, anchor="middle", weight=500, rot=None):
        r = f' transform="rotate({rot} {x:.2f} {y:.2f})"' if rot is not None else ""
        t = t.replace("&", "&amp;").replace("<", "&lt;")
        s.add(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}" fill="{c}" text-anchor="{anchor}" font-weight="{weight}" font-family="Inter, Helvetica, Arial, sans-serif"{r}>{t}</text>')
    def tag(s, x, y, t):
        s.circle(x, y, 10, fill="#fff", stroke=ACC, sw=1.5); s.text(x, y + 4.5, t, 12, ACC, weight=700)
    def hdim(s, x1, x2, y, t, ext_from=None, below=False):
        if ext_from is not None:
            for x in (x1, x2): s.line(x, ext_from, x, y + (6 if not below else -6), DIM, 0.8)
        s.line(x1, y, x2, y, DIM, 1);
        for x in (x1, x2): s.line(x - 4, y + 4, x + 4, y - 4, DIM, 1.4)
        s.text((x1 + x2) / 2, y + (16 if below else -6), t, 12.5, DIM, weight=600)
    def vdim(s, x, y1, y2, t, ext_from=None, left=True):
        if ext_from is not None:
            for y in (y1, y2): s.line(ext_from, y, x + (-6 if not left else 6), y, DIM, 0.8)
        s.line(x, y1, x, y2, DIM, 1)
        for y in (y1, y2): s.line(x - 4, y + 4, x + 4, y - 4, DIM, 1.4)
        tx = x - 8 if left else x + 8
        s.text(tx, (y1 + y2) / 2 + 4, t, 12.5, DIM, "end" if left else "start", 600)
    def svg(s):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" width="{s.w}" height="{s.h}">'
                f'<rect width="100%" height="100%" fill="#ffffff"/>' + "".join(s.el) + "</svg>")

def rotated_rect(cx, cy, length, width, ang):
    a = math.radians(ang); ux, uy = math.cos(a), -math.sin(a); vx, vy = -uy, ux
    hl, hw = length / 2, width / 2
    return [(cx + ux * hl + vx * hw, cy + uy * hl + vy * hw), (cx - ux * hl + vx * hw, cy - uy * hl + vy * hw),
            (cx - ux * hl - vx * hw, cy - uy * hl - vy * hw), (cx + ux * hl - vx * hw, cy + uy * hl - vy * hw)]

# ---------------- 1. side truss elevation ----------------
def side_truss():
    k = 4.6; m = 60
    S = Svg(int(L * k + 2 * m + 40), int(H * k + 215))
    X = lambda y: m + y * k               # y from the north end
    Y = lambda z: 95 + (H - z) * k        # z from the bottom
    S.text(m, 26, "1 · Side truss (make 2) — east side shown, looking west", 16, INK, "start", 700)
    S.text(m, 46, "North (free end, toward the man door) at left, south (hinge end) at right. West truss is the mirror image, without the brace in the south bay.", 12, MUTE, "start")
    for i in range(5):
        cx = X(lw / 2 + i * pp + pp / 2); cy = Y(H / 2)
        ang = dang if i % 2 == 0 else -dang
        S.poly(rotated_rect(cx, cy, dlen * k, lw * k, ang), fill="#f6ead2")
    S.rect(X(0), Y(H), L * k, lw * k); S.rect(X(0), Y(lw), L * k, lw * k)
    for i in range(6):
        S.rect(X(i * pp), Y(H - lw), lw * k, post_h * k)
    # pin hole and lift eye
    S.circle(X(L - 2), Y(H - lw / 2), 4, "#fff", ACC, 1.6)
    S.text(X(L - 2), Y(H) - 10, "pin hole", 11, ACC)
    S.circle(X(2), Y(H - lw / 2), 4, "#fff", ACC, 1.6)
    S.text(X(2) + 6, Y(H) - 10, "lift eye bolt (outside face)", 11, ACC, "start")
    S.tag(X(L * 0.30), Y(H - lw / 2), "A"); S.tag(X(L * 0.30), Y(lw / 2), "B")
    S.tag(X(pp) + lw * k / 2, Y(H / 2), "C"); S.tag(X(lw / 2 + 2.5 * pp) + 26, Y(H / 2) - 26, "F")
    # dims
    S.hdim(X(0), X(L), Y(0) + 62, f"{fmt(L)} overall", ext_from=Y(0) + 4, below=True)
    for i in range(5):
        S.hdim(X(i * pp + lw / 2), X((i + 1) * pp + lw / 2), Y(0) + 34, fmt(pp), ext_from=Y(0) + 4, below=True)
    S.vdim(X(0) - 18, Y(H), Y(0), fmt(H), ext_from=X(0) - 2)
    S.vdim(X(L) + 22, Y(H - lw), Y(lw), f"post {fmt(post_h)}", ext_from=X(L) + 2, left=False)
    S.text(X(L / 2), Y(0) + 104, f"Posts on {fmt(pp)} centres, measured from the north end of the rails (first post flush with the end).  Braces 1x4 on the outside face, about {fmt(dlen)} long, alternating.", 12, INK)
    return S

# ---------------- 2. floor frame plan ----------------
def floor_plan():
    k = 4.6; m = 120
    S = Svg(int(L * k + 2 * m + 40), int(W * k + 200))
    X = lambda y: m + y * k
    Y = lambda x: 80 + x * k          # x across the rack, west at top
    S.text(m, 26, "2 · Floor frame (plan, looking down)", 16, INK, "start", 700)
    S.text(m, 46, "Floor joists hang between the bottom rails in LUS24 hangers, one under each post pair. Slats run lengthwise so bags slide.", 12, MUTE, "start")
    S.rect(X(0), Y(0), L * k, lt * k, fill=FILL); S.rect(X(0), Y(W - lt), L * k, lt * k, fill=FILL)
    for j, yc in enumerate(joist_y):
        S.rect(X(yc - lt / 2), Y(lt), lt * k, inner * k, fill=FILL)
    gap = (inner - 5 * lw) / 4
    for r in range(5):
        x0 = lt + r * (lw + gap)
        for a, b in zip(slat_breaks[:-1], slat_breaks[1:]):
            S.rect(X(a) + 1, Y(x0), (b - a) * k - 2, lw * k, fill="#f6ead2", sw=0.9)
    S.rect(X(L - 4 - 2 * lt), Y(lt), 2 * lt * k, inner * k, fill="none", stroke=ACC, sw=1.4, extra='stroke-dasharray="6 4"')
    S.text(X(L - lw / 2), Y(W) + 18, "hinge cross E (up at the top rails)", 11, ACC, "end")
    S.rect(X(0) - st * k - 2, Y(lt), st * k, inner * k, fill="#f6ead2", stroke=INK)
    S.text(X(0) - 8, Y(W) + 18, "end gate H", 11, INK, "start")
    S.tag(X(joist_y[1]) + 12, Y(W / 2) - 30, "D"); S.tag(X(joist_y[1] + 20), Y(lt + lw / 2), "G")
    S.text(X(0) + 4, Y(0) - 8, "NORTH (man door)", 11, MUTE, "start", 700); S.text(X(L), Y(0) - 8, "SOUTH (hinge)", 11, MUTE, "end", 700)
    S.vdim(X(0) - 30, Y(0), Y(W), f"{fmt(W)} outside", ext_from=X(0) - 4)
    S.vdim(X(L) + 30, Y(lt), Y(W - lt), f"{fmt(inner)}", ext_from=X(L) + 2, left=False)
    S.hdim(X(slat_breaks[0]), X(slat_breaks[1]), Y(W) + 44, fmt(slat_pieces[0]), ext_from=Y(W) + 2, below=True)
    S.hdim(X(slat_breaks[1]), X(slat_breaks[2]), Y(W) + 44, fmt(slat_pieces[1]), ext_from=Y(W) + 2, below=True)
    S.hdim(X(slat_breaks[2]), X(slat_breaks[3]), Y(W) + 44, fmt(slat_pieces[2]), ext_from=Y(W) + 2, below=True)
    S.text(X(L / 2), Y(W) + 86, f"5 rows of 1x4 slats, about {fmt(gap)} apart, joints centred on floor joists 3 and 5 (stagger them if you like).", 12, INK)
    return S

# ---------------- 3. hinge and lift details ----------------
def details():
    k = 9
    S = Svg(1320, 440)
    S.text(30, 30, "3 · Hinge end and lift points", 16, INK, "start", 700)
    S.text(30, 50, "Blocking K: 2x4 on edge cut to fit between the joists, 3 screws each end. Low K (flush with the joist bottoms) takes the pin hooks; high K (flush with the joist tops) takes the pulley blocks, which then hang inside the bay.", 12, MUTE, "start")
    xi = P["xi"]
    jl = [(-P["GW"] / 2 + i * joc) - xi for i in range(1, 12)]
    jl = [j for j in jl if -14 < j < W + 14]               # joist centres in rack coordinates (0 = west face)
    zt, pz = -P["top_gap"], -P["top_gap"] - lw / 2
    # --- hinge end, looking south
    ox, oy = 170, 150
    X = lambda x: ox + (x + 12) * k
    Z = lambda z: oy + (8 - z) * k
    S.text(ox, 100, "Hinge end, looking south", 13, INK, "start", 700)
    for j in jl: S.rect(X(j - 0.75), Z(7.25), 1.5 * k, 7.25 * k, fill="#d9b880")
    S.line(X(-12), Z(0), X(W + 12), Z(0), MUTE, 0.8, "4 3")
    S.text(X(W + 12), Z(0) + 14, "underside of joists", 10.5, MUTE, "end")
    for hx in (-2, W + 2):
        side = -1 if hx < 0 else 1
        jn = min(jl, key=lambda j: abs(j - hx))
        x0, x1 = sorted([jn + side * 0.75, jn + side * 0.75 + side * 10])
        S.rect(X(x0), Z(lw), (x1 - x0) * k, lw * k, fill="#efd6a5")
        S.add(f'<path d="M {X(hx):.1f} {Z(0.6):.1f} L {X(hx):.1f} {Z(pz) + 9:.1f} a 9 9 0 0 0 {18 * -side:.0f} 0 L {X(hx) - 18 * side:.1f} {Z(pz) - 4:.1f}" fill="none" stroke="#5c6470" stroke-width="3"/>')
    S.text(X(-12) - 6, Z(lw / 2) + 4, "pin hook in low K", 11, ACC, "end")
    S.rect(X(0), Z(zt), lt * k, lw * k); S.rect(X(W - lt), Z(zt), lt * k, lw * k)
    S.rect(X(lt), Z(zt), inner * k, lw * k, fill=FILL2)
    S.text(X(W / 2), Z(zt) + 11, "hinge cross E (two 2x4s)", 10)
    S.line(X(-4.5), Z(pz), X(W + 4.5), Z(pz), "#5c6470", 5)
    for lx in (-3.6, W + 3.6):
        side = -1 if lx < 0 else 1
        jn = min(jl, key=lambda j: abs(j - lx))
        x0, x1 = sorted([jn + side * 0.75, jn + side * 0.75 + side * 10])
        S.rect(X(x0), Z(7.25), (x1 - x0) * k, lw * k, fill="#e6c88e", extra='stroke-dasharray="5 3"')
        S.line(X(lx) - 9 * side * 0 , Z(pz), X(lx), Z(1.25), "#d9a520", 2.5)
        S.line(X(lx) + 11, Z(2.5), X(lx) + 11, Z(7.25 - lw), "#5c6470", 2)
        S.circle(X(lx), Z(2.25), 11, "#fff", "#5c6470", 2.5)
    S.text(X(W + 3.6), Z(7.25) - 8, "south block, on high K", 11, INK, "start")
    S.text(X(W + 5.5), Z(pz) + 4, "south lift line", 11, "#a07a10", "start")
    S.text(X(W / 2), Z(zt - lw) + 22, f"½″ threaded-rod pin, {fmt(W + 6)} long: nut each side of each rail; washer + double nut at each end keeps the line on", 11.5)
    S.vdim(X(-12) + 6, Z(0), Z(zt), fmt(P["top_gap"]), ext_from=X(-1))
    S.hdim(X(0), X(W), Z(zt - lw) + 58, f"{fmt(W)} rack", ext_from=Z(zt - lw) + 2, below=True)
    S.text(X(W / 2), Z(7.25) - 8, "joists over the rack", 11, MUTE)
    # --- north lift point (east side; west is the mirror)
    ox2 = 940
    S.text(ox2, 100, "North lift point, east side, looking south", 13, INK, "start", 700)
    X2 = lambda x: ox2 + (x - W + 8) * k
    for j in jl:
        if W - 8 < j < W + 14: S.rect(X2(j - 0.75), Z(7.25), 1.5 * k, 7.25 * k, fill="#d9b880")
    S.line(X2(W - 8), Z(0), X2(W + 14), Z(0), MUTE, 0.8, "4 3")
    S.rect(X2(W - lt), Z(zt), lt * k, lw * k)
    S.rect(X2(W), Z(zt - 0.4), st * k, (lw - 0.8) * k, fill="#f6ead2")
    S.line(X2(W - lt - 0.6), Z(zt - lw / 2), X2(W + 0.75 + 0.5), Z(zt - lw / 2), "#5c6470", 4)
    S.circle(X2(W + 1.25 + 0.4), Z(zt - lw / 2), 6, "none", "#5c6470", 3)
    jn = max(jl, key=lambda j: j if j < W else -99)
    S.rect(X2(jn + 0.75), Z(7.25), 9 * k, lw * k, fill="#e6c88e")
    S.text(X2(jn + 5.25), Z(7.25 - lw / 2) + 4, "high K", 11)
    S.line(X2(W + 1.25) + 11, Z(2.25), X2(W + 1.25) + 11, Z(7.25 - lw), "#5c6470", 2)
    S.circle(X2(W + 1.25), Z(2.25), 11, "#fff", "#5c6470", 2.5)
    S.line(X2(W + 1.25), Z(2.25) + 11, X2(W + 1.25), Z(zt - lw / 2) - 6, "#d9a520", 2.5)
    S.text(X2(W + 3.6), Z(2.25) + 4, "3″ block on a forged screw eye", 11, INK, "start")
    S.text(X2(W - 8), Z(zt - lw) + 22, "3/8″ eye bolt through the top rail,", 11, INK, "start")
    S.text(X2(W - 8), Z(zt - lw) + 38, "eye outside the brace (F)", 11, INK, "start")
    S.text(660, 410, "Rails sit at the outer joists; every hook, eye and block lands in the bay just outside them, clear of the joists.", 12, MUTE)
    return S

# ---------------- 4. ceiling layout plan ----------------
def ceiling():
    GW, GD = P["GW"], P["GD"]; k = 2.25; m = 150
    S = Svg(int(GW * k + 2 * m + 120), int(GD * k + 2 * m + 20))
    X = lambda x: m + (x + GW / 2) * k          # world x (east +)
    Y = lambda y: m + 20 + (GD / 2 - y) * k     # world y (north +, up)
    S.text(m, 30, "4 · Ceiling layout (plan, north up)", 16, INK, "start", 700)
    S.text(m, 50, "Mark these on the joists before lifting the rack. Dimensions from the finished wall faces (stud faces).", 12, MUTE, "start")
    S.rect(X(-GW / 2), Y(GD / 2), GW * k, GD * k, fill="#faf8f3", stroke=INK, sw=2.5)
    x0 = -GW / 2
    xs = [x0 + 0.75] + [x0 + i * joc for i in range(1, 11) if x0 + i * joc < GW / 2 - 1] + [GW / 2 - 0.75]
    for x in xs: S.line(X(x), Y(GD / 2), X(x), Y(-GD / 2), "#d0b07a", 1.2)
    S.text(X(-GW / 2) + 6, Y(GD / 2) + 16, f"joists N–S at {fmt(joc)} (ASSUMED: confirm)", 11, "#a5823f", "start")
    xo, xi = P["xo"], P["xi"]; yN = -(P["yf"]); yS = -(P["yb"])
    S.rect(X(xi), Y(yN), W * k, L * k, fill="#f1dcae", stroke=INK, sw=1.6)
    S.text(X((xo + xi) / 2), Y(0), "SAIL RACK", 14, INK, weight=700)
    S.text(X((xo + xi) / 2), Y(0) + 18, f"{fmt(W)} × {fmt(L)}", 12, INK)
    mx = P["GW"] / 2 - P["man_x"]
    S.rect(X(mx - P["man_w"] / 2), Y(GD / 2) - 3, P["man_w"] * k, 6, fill="#fff", stroke=ACC, sw=2)
    S.text(X(mx), Y(GD / 2) - 10, "man door", 11, ACC)
    S.rect(X(-GW / 2) - 3, Y(P["door_w"] / 2), 6, P["door_w"] * k, fill="#fff", stroke=MUTE, sw=2)
    S.text(X(-GW / 2) - 10, Y(0), "garage door", 11, MUTE, rot=-90)
    S.rect(X(GW / 2) - 3, Y(23), 6, 46 * k, fill="#cfe1ee", stroke=MUTE, sw=1.5)
    S.text(X(GW / 2) + 14, Y(0), "window", 11, MUTE, rot=90)
    def mark(x, y, lab, c=ACC, dx=8, anchor="start"):
        S.circle(X(x), Y(y), 5, "#fff", c, 2); S.text(X(x) + dx, Y(y) + 4, lab, 10.5, c, anchor, 600)
    hy = -(P["hy"]); ly = -(P["yf"] + 2)
    mark(xi - 2, hy + 1, "pin hook", dx=-8, anchor="end"); mark(xo + 2, hy + 1, "pin hook")
    mark(xi - 2.25, hy - 5, "S block", "#a07a10", -8, "end"); mark(xo + 2.25, hy - 5, "S block", "#a07a10")
    mark(xi - 1.25, ly, "N block", "#a07a10", -8, "end"); mark(xo + 1.25, ly, "N block", "#a07a10")
    tx = GW / 2 - 30; sx = xi - 20
    S.circle(X(tx), Y(GD / 2 - 1), 5, "#fff", "#2d6a4f", 2); S.text(X(tx) + 6, Y(GD / 2 - 1) + 22, "N head block + tackle (on wall)", 10.5, "#2d6a4f", "start", 600)
    S.circle(X(sx), Y(-GD / 2 + 1), 5, "#fff", "#2d6a4f", 2); S.text(X(sx) - 8, Y(-GD / 2 + 1) + 20, "S head block + tackle (on south wall)", 10.5, "#2d6a4f", "end", 600)
    S.line(X(xi - 1.25), Y(ly), X(xi - 1.25), Y(GD / 2 - 1), "#d9a520", 1.5, "5 3")
    S.line(X(xo + 1.25), Y(ly), X(xo + 1.25), Y(GD / 2 - 1), "#d9a520", 1.5, "5 3")
    S.line(X(xi - 1.25), Y(GD / 2 - 1), X(tx), Y(GD / 2 - 1), "#d9a520", 1.5, "5 3")
    S.line(X(xi - 2.25), Y(hy), X(xi - 2.25), Y(-GD / 2 + 1), "#d9a520", 1.5, "5 3")
    S.line(X(xo + 2.25), Y(hy), X(xo + 2.25), Y(-GD / 2 + 1), "#d9a520", 1.5, "5 3")
    S.line(X(sx), Y(-GD / 2 + 1), X(xo + 2.25), Y(-GD / 2 + 1), "#d9a520", 1.5, "5 3")
    S.hdim(X(xo), X(GW / 2), Y(-20), fmt(east_gap), ext_from=None)
    S.hdim(X(mx), X(GW / 2), Y(GD / 2) - 26, f"{fmt(P['man_x'])} to door centre")
    S.hdim(X(xi), X(xo), Y(yN) - 14, fmt(W))
    S.vdim(X(xo) + 70, Y(yS), Y(-GD / 2), fmt(P["back_gap"]), left=False)
    S.vdim(X(xo) + 70, Y(GD / 2), Y(yN), fmt(GD / 2 - yN), left=False)
    S.vdim(X(-GW / 2) - 40, Y(GD / 2), Y(-GD / 2), f"{fmt(GD)} N–S", left=True)
    S.hdim(X(-GW / 2), X(GW / 2), Y(-GD / 2) + 46, f"{fmt(GW)} E–W", below=True)
    S.text(X(0), Y(-GD / 2) + 84, "Rack centred on the man door. Ceiling height used: " + fmt(P["GH"]) + " to the joists (measure along the rack line).", 11.5, MUTE)
    return S

# ---------------- 5. rigging schematic ----------------
def rigging():
    S = Svg(1200, 470)
    S.text(30, 30, "5 · Rigging (same at each end)", 16, INK, "start", 700)
    S.text(30, 50, "Both lift lines from one end run to the same wall, over a head block, and tie to the tackle's moving block. Adjust them so the rack hangs level side to side.", 12, MUTE, "start")
    jy = 100
    S.rect(40, jy - 24, 1100, 24, fill="#d9b880"); S.text(60, jy - 7, "joists", 11, INK, "start")
    S.rect(1120, jy, 24, 340, fill="#e3dccd"); S.text(1132, 460, "wall", 11, INK)
    S.rect(120, 140, 640, 60, fill=FILL2); S.text(440, 176, "rack (stowed)", 13)
    for x in (200, 300):
        S.circle(x, 140, 6, "#fff", "#5c6470", 2.5)
        S.circle(x + 8, jy + 14, 12, "#fff", "#5c6470", 2.5)
        S.line(x, 134, x, jy + 14, "#d9a520", 2.5)
        S.line(x + 8, jy + 2, x + 8, jy, "#5c6470", 2)
        S.line(x + 8, jy + 2, 1100, jy + 2, "#d9a520", 2.5) if x == 200 else S.line(x + 8, jy + 6, 1100, jy + 6, "#d9a520", 2.5)
    S.text(180, 160, "lift eye", 11, INK, "end"); S.text(330, jy + 34, "3″ blocks in the joist bay", 11, INK, "start")
    S.circle(1100, jy + 18, 14, "#fff", "#5c6470", 2.5); S.text(1080, jy + 52, "head block", 11, INK, "end")
    S.line(1112, jy + 18, 1112, 250, "#d9a520", 2.5); S.line(1108, jy + 18, 1108, 250, "#d9a520", 2.5)
    S.rect(1088, 250, 26, 22, fill="#9aa0a6"); S.text(1080, 265, "moving block", 11, INK, "end")
    for dx in (1094, 1101, 1108): S.line(dx, 272, dx, 360, "#5c6470", 1.5)
    S.rect(1088, 360, 26, 22, fill="#9aa0a6"); S.text(1080, 375, "TUF-TUG 4:1 (cam lock), fixed block", 11, INK, "end")
    S.line(1101, 382, 1101, 396, "#5c6470", 2); S.circle(1101, 400, 5, "#fff", "#5c6470", 2)
    S.text(1080, 405, "forged screw eye in a stud, ~30″ up", 11, INK, "end")
    S.line(1090, 382, 1040, 430, "#d9a520", 2); S.rect(1000, 426, 50, 10, fill="#4b4f55"); S.text(990, 436, "hauling part → cleat (backup)", 11, INK, "end")
    S.text(600, 300, "Haul down on the tackle to raise; ease it to lower.", 13, INK)
    S.text(600, 320, "Rack end travel ≈ 34″ → about 11–12 ft of rope through the tackle.", 12, MUTE)
    return S

def main():
    OUT.mkdir(exist_ok=True)
    sheets = {"plan-1-side-truss.svg": side_truss(), "plan-2-floor.svg": floor_plan(), "plan-3-details.svg": details(),
              "plan-4-ceiling.svg": ceiling(), "plan-5-rigging.svg": rigging()}
    for n, s in sheets.items(): (OUT / n).write_text(s.svg())
    # cut list + stock
    lines = ["# Cut list", "", "| Part | Name | Stock | Qty | Length | Notes |", "|---|---|---|---|---|---|"]
    for p, n, stock, q, ln, note in CUTS:
        lines.append(f"| {p} | {n} | {stock} | {q} | {fmt(ln) if ln else '—'} | {note} |")
    (OUT / "cut-list.md").write_text("\n".join(lines) + "\n")
    sl = ["# Shopping list (Home Depot)", ""]
    for g, items in SHOP:
        sl += [f"## {g}", "", "| Item | Part / model | Qty | For |", "|---|---|---|---|"]
        for name, part, q, use, url in items:
            sl.append(f"| {'[' + name + '](' + url + ')' if url else name} | {part} | {q} | {use} |")
        sl.append("")
    (OUT / "shopping-list.md").write_text("\n".join(sl))
    B, lumber_lb = steps()
    md = ["# Build and install", ""]
    for i, (h, items) in enumerate(B, 1):
        md += [f"## {i}. {h}", ""] + [f"- {t}" for t in items] + [""]
    (OUT / "build-steps.md").write_text("\n".join(md))
    (OUT / "plans.json").write_text(json.dumps({"cuts": CUTS, "shop": SHOP, "steps": B, "lumber_lb": lumber_lb, "fmt": {
        "W": fmt(W), "L": fmt(L), "H": fmt(H), "pp": fmt(pp), "post": fmt(post_h), "inner": fmt(inner), "dlen": fmt(dlen),
        "east_gap": fmt(east_gap), "pin": fmt(W + 6), "back_gap": fmt(P["back_gap"]), "GH": fmt(P["GH"]),
        "headroom": fmt(P["zb"]), "slats": [fmt(x) for x in slat_pieces], "man_x": fmt(P["man_x"])}}, indent=1))
    print("ok", {k: v for k, v in [("W", fmt(W)), ("pp", fmt(pp)), ("post", fmt(post_h)), ("inner", fmt(inner)), ("dlen", fmt(dlen)), ("east_gap", fmt(east_gap))]})

if __name__ == "__main__":
    main()
