#!/usr/bin/env python3
"""Writes sprinter-obd-cover.json. The planform polygon's inner (wall) offset is computed here so
its vertices are exact expressions in the wall thickness t. Run: python3 gen.py"""
import json, math

# Planform, cover's own frame (X across, Y along the cover, +Y = fastener end, viewed from the cabin).
# Each vertex is (x expr, y expr, numeric x, numeric y) at the default parameter values.
P = [("xl", "yb", 75, -131),
     ("xl", "yt - 73", 75, 86),
     ("xl - 18", "yt - 46", 57, 113),
     ("xr + 2", "yt", -74, 159),
     ("xr", "yb + 19", -76, -112),
     ("xr + 16", "yb", -60, -131)]
HINGE_EDGE = 5  # edge P[5] -> P[0] is the open hinge end

def inner_coeffs(pts):
    """Per vertex, k so that the inner vertex = v + t*k (edges offset t to the left of a CCW loop)."""
    n = len(pts); out = []
    for i in range(n):
        a, v, b = pts[i - 1], pts[i], pts[(i + 1) % n]
        def nrm(p, q):
            dx, dy = q[0] - p[0], q[1] - p[1]; L = math.hypot(dx, dy); return (-dy / L, dx / L)
        n1, n2 = nrm(a, v), nrm(v, b)
        d = 1 + n1[0] * n2[0] + n1[1] * n2[1]
        out.append(((n1[0] + n2[0]) / d, (n1[1] + n2[1]) / d))
    return out

num = [(p[2], p[3]) for p in P]
area = sum(num[i][0] * num[(i + 1) % 6][1] - num[(i + 1) % 6][0] * num[i][1] for i in range(6)) / 2
assert area > 0, "polygon must be CCW"
K = inner_coeffs(num)

def e(base, k): return f"{base} + ({k:.5f})*t" if abs(k) > 1e-9 else base
inner = [[e(P[i][0], K[i][0]), e(P[i][1], K[i][1])] for i in range(6)]
# Open the hinge end: move the two inner vertices on the hinge edge 20 mm past it along their side edges.
for i, j in ((0, 1), (5, 4)):
    ax, ay = num[i]; bx, by = num[j]; L = math.hypot(bx - ax, by - ay); ux, uy = (ax - bx) / L, (ay - by) / L
    inner[i] = [f"{inner[i][0]} + {20*ux/abs(uy):.4f}*1 mm", f"{inner[i][1]} - 20 mm"]

par = lambda n, x, c: {"command": "parameters.add", "params": {"name": n, "expression": x, "comment": c}}
cmd = lambda c, **p: {"command": c, "params": p}
C = [
 par("rf", "180 mm", "UNVERIFIED (scan/photo): outer radius of the face along the cover's length"),
 par("yap", "14 mm", "UNVERIFIED: Y of the highest point of the face arc (arc axis is along X at Y=yap, Z=-rf)"),
 par("t", "3 mm", "wall thickness (OEM measured 3.12)"),
 par("fl", "29 mm", "side flange depth, radial (OEM measured 28.3 / 29.9)"),
 par("flz", "35 mm", "flange depth limit along Z, keeps the steep ends from growing deep walls"),
 par("xl", "75 mm", "UNVERIFIED (photo): X of the straight long side"),
 par("xr", "-76 mm", "UNVERIFIED (photo): X of the long side with the swept lip"),
 par("yb", "-131 mm", "UNVERIFIED (photo): Y of the hinge end"),
 par("yt", "159 mm", "UNVERIFIED (photo): Y of the fastener end corner"),
 par("st", "2.78 mm", "hinge strip thickness (OEM measured)"),
 par("sw", "70.5 mm", "hinge strip length across the cover (OEM measured)"),
 par("sx", "-13 mm", "UNVERIFIED (photo): X of the hinge strip centre"),
 par("sl", "9 mm", "UNVERIFIED: how far the hinge strip reaches past the hinge end, in Y"),
 par("fx", "3 mm", "UNVERIFIED (photo): X of the quarter-turn fastener"),
 par("fy", "69 mm", "UNVERIFIED (photo): Y of the quarter-turn fastener"),
 par("fd", "16 mm", "UNVERIFIED: hole for the OEM quarter-turn fastener"),
 par("rx", "-32 mm", "UNVERIFIED (van photo): X of the reader centre"),
 par("ry", "100 mm", "UNVERIFIED (van photo): Y of the reader centre"),
 par("rw", "26 mm", "UNVERIFIED: reader width across X (WiCAN Pro, photo ~23)"),
 par("rl", "66 mm", "UNVERIFIED: reader length along Y (WiCAN Pro, ruler ~63)"),
 par("rc", "4 mm", "clearance around the reader inside the blister"),
 par("bh", "20 mm", "UNVERIFIED: blister height above the face (how far the reader stands proud)"),
 cmd("material.create", name="ASA", density_g_cm3=1.07),

 # Stage 1: curved slab between the face and the flange depth
 cmd("solid.cylinder", radius="rf", height="200 mm", base=["-100 mm", "yap", "-rf"], axis="X", operation="new", name="FaceCyl", body_name="Cover"),
 cmd("solid.cylinder", radius="rf - fl", height="210 mm", base=["-105 mm", "yap", "-rf"], axis="X", operation="cut", targets=["Cover"], name="FlangeDepth"),
 cmd("solid.cylinder", radius="rf", height="210 mm", base=["-105 mm", "yap", "-rf - flz"], axis="X", operation="cut", targets=["Cover"], name="FlangeDepthZ"),
 cmd("sketch.create", plane="XY", name="Planform"),
 cmd("sketch.line", points=[[p[0], p[1]] for p in P], closed=True),
 cmd("sketch.finish"),
 cmd("solid.extrude", sketch="Planform", distance="300 mm", direction="symmetric", operation="intersect", targets=["Cover"], name="Outline"),
]
C += [
 # Stage 2: hollow it: everything inside the face's inner radius and inside the wall offset goes
 cmd("solid.cylinder", radius="rf - t", height="210 mm", base=["-105 mm", "yap", "-rf"], axis="X", operation="new", name="CavityCyl", body_name="Cavity"),
 cmd("sketch.create", plane="XY", name="PlanformInner"),
 cmd("sketch.line", points=inner, closed=True),
 cmd("sketch.finish"),
 cmd("solid.extrude", sketch="PlanformInner", distance="300 mm", direction="symmetric", operation="intersect", targets=["Cavity"], name="CavityOutline"),
 cmd("solid.combine", target="Cover", tools=["Cavity"], operation="cut"),
]
C += [
 # Stage 3: hinge strip, flush with the inside of the face, running on past the hinge end
 cmd("solid.cylinder", radius="rf - t + st", height="sw", base=["sx - sw/2", "yap", "-rf"], axis="X", operation="new", name="StripCyl", body_name="Strip"),
 cmd("solid.cylinder", radius="rf - t", height="sw + 2 mm", base=["sx - sw/2 - 1 mm", "yap", "-rf"], axis="X", operation="cut", targets=["Strip"], name="StripInner"),
 cmd("solid.box", length="sw + 4 mm", width="sl + 2 mm", height="200 mm", center=["sx", "yb - sl/2 + 1 mm", "-100 mm"], operation="intersect", targets=["Strip"], name="StripLength"),
 cmd("solid.combine", target="Cover", tools=["Strip"], operation="join"),
]
C += [
 # Stage 4: blister over the reader, following the face curve
 cmd("solid.cylinder", radius="rf + bh", height="rw + 2*rc + 2*t", base=["rx - rw/2 - rc - t", "yap", "-rf"], axis="X", operation="new", name="BlisterCyl", body_name="Blister"),
 cmd("solid.cylinder", radius="rf - t", height="rw + 2*rc + 2*t + 2 mm", base=["rx - rw/2 - rc - t - 1 mm", "yap", "-rf"], axis="X", operation="cut", targets=["Blister"], name="BlisterUnder"),
 cmd("solid.box", length="rw + 2*rc + 2*t + 4 mm", width="rl + 2*rc + 2*t", height="300 mm", center=["rx", "ry", "-50 mm"], operation="intersect", targets=["Blister"], name="BlisterFootprint"),
 cmd("solid.extrude", sketch="Planform", distance="300 mm", direction="symmetric", operation="intersect", targets=["Blister"], name="BlisterOutline"),
 cmd("solid.combine", target="Cover", tools=["Blister"], operation="join"),
 cmd("solid.cylinder", radius="rf + bh - t", height="rw + 2*rc", base=["rx - rw/2 - rc", "yap", "-rf"], axis="X", operation="new", name="PocketCyl", body_name="Pocket"),
 cmd("solid.box", length="rw + 2*rc + 4 mm", width="rl + 2*rc", height="300 mm", center=["rx", "ry", "-50 mm"], operation="intersect", targets=["Pocket"], name="PocketFootprint"),
 cmd("solid.extrude", sketch="PlanformInner", distance="300 mm", direction="symmetric", operation="intersect", targets=["Pocket"], name="PocketOutline"),
 cmd("solid.combine", target="Cover", tools=["Pocket"], operation="cut"),
]
C += [
 # Stage 5: hole for the OEM quarter-turn fastener, normal to the face
 cmd("solid.cylinder", diameter="fd", height="40 mm",
     base=["fx", "fy - 20 mm*(fy - yap)/rf", "-rf + sqrt(rf^2 - (fy - yap)^2) - 20 mm*sqrt(1 - ((fy - yap)/rf)^2)"],
     axis=[0, 0.30556, 0.95217], operation="cut", targets=["Cover"], name="FastenerHole"),
 cmd("material.assign", bodies=["Cover"], material="ASA"),
]
json.dump({"commands": C}, open("sprinter-obd-cover.json", "w"), indent=1)
print("wrote", len(C), "commands; inner polygon:", inner)
