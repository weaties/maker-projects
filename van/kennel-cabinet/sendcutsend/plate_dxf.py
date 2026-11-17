"""Clean cut DXF for the VN-002 track plate and its curve insert (both plates are the same flat part;
one is flipped). The hang curve cuts an insert loose from the plate; it is screwed down on its own.
Mirrors the plate features in kennel-cabinet.json; dims in inches, written in mm.

    uv run --with ezdxf --with shapely sendcutsend/plate_dxf.py OUT.dxf [--slot-allow MM] [--marks] [--coupon]

SendCutSend (laser, finished sizes):   sendcutsend/plate_dxf.py sendcutsend/vn002-track-plate.dxf
Plasma table (rough cut, then finish): sendcutsend/plate_dxf.py plasma/vn002-track-plate.dxf --slot-allow 0.5 --marks
  --slot-allow MM  draw every pin slot MM narrower on each side, left on for filing or routing to the pin.
                   Not kerf compensation: CAM still does that.
  --marks          screw holes as 1 mm circles on layer ETCH (centre-punch dots) instead of cut holes:
                   a #6 pilot is smaller than the plate is thick, so it gets drilled and countersunk.
  --coupon         write the test coupon instead of the plate (see the README, "Plasma").
"""
import argparse, math, ezdxf
from shapely.geometry import Point, LineString, box
from shapely.ops import unary_union

ap = argparse.ArgumentParser()
ap.add_argument("out", nargs="?")
ap.add_argument("--slot-allow", type=float, default=0.0, help="finishing allowance per slot side, mm")
ap.add_argument("--marks", action="store_true", help="screw holes as ETCH marks")
ap.add_argument("--coupon", action="store_true", help="write the plasma test coupon")
a = ap.parse_args()

IN = 25.4
W, H, t = 15, 32, 0.75
pin_z, pitch, band_m, drop_front, edge, drop = 1.5, 3, 1.25, 1.25, 0.75, 9.3125
hang_drop, r = 0, 0.25           # hang pivot at the top of the drop slot
slot_fit = 0.375 + 0.15 / IN     # finished slot: 3/8" pin + 0.15 mm
slot_w = slot_fit - 2 * a.slot_allow / IN        # slot as cut
scr_d = 0.164          # SendCutSend #6 82 deg countersink: draw the pilot (minor) diameter
mark_d = 1 / IN        # ETCH centre-punch dot
RES = 256

z1, z2 = H - pin_z, H - pin_z - pitch            # track centre lines
x0, xe = -W / 2 + 0.75, W / 2 - edge             # track start, drop slot line
zb = z2 - drop                                   # drop slot bottom (lower pin at the lowest desk)
zc = H - pin_z - hang_drop                       # hang pivot: upper pin here
za = zc - pitch                                  # hang curve starts here (lower pin)
zb0 = H - pin_z - pitch - band_m                 # band bottom
ztop = H - t
xd0 = W / 2 - edge - drop_front                  # drop leg front edge
zbot = zb - 1                                    # plate bottom


def round_convex(poly, cx, cz, sx, sz):
    """Round a convex corner at (cx, cz); (sx, sz) points into the material."""
    sq = box(min(cx, cx + sx * r), min(cz, cz + sz * r), max(cx, cx + sx * r), max(cz, cz + sz * r))
    return poly.difference(sq).union(Point(cx + sx * r, cz + sz * r).buffer(r, RES).intersection(sq))


def round_concave(poly, cx, cz, sx, sz):
    """Fill a concave corner at (cx, cz); (sx, sz) points into the empty quadrant."""
    sq = box(min(cx, cx + sx * r), min(cz, cz + sz * r), max(cx, cx + sx * r), max(cz, cz + sz * r))
    return poly.union(sq.difference(Point(cx + sx * r, cz + sz * r).buffer(r, RES)))


def slot(*pts, w=None):
    return LineString(pts).buffer((slot_w if w is None else w) / 2, RES)


def plate():
    o = unary_union([box(-W / 2, zb0, W / 2, ztop), box(xd0, zbot, W / 2, zb0 + 0.01)])
    o = round_concave(o, xd0, zb0, -1, -1)       # leg meets band
    o = round_convex(o, xd0, zbot, 1, 1)         # leg bottom front
    arc = LineString([(xe + pitch * math.cos(a_), zc + pitch * math.sin(a_))
                      for a_ in [math.radians(-90 - 90 * i / 512) for i in range(513)]])
    # drop slot runs out through the top edge so the lid drops in from above
    sl = unary_union([slot(*p) for p in (((x0, z1), (xe, z1)), ((x0, z2), (xe, z2)), ((xe, H), (xe, zb)))]
                     + [arc.buffer(slot_w / 2, RES)])
    # screw positions follow the finished slot, so they don't move with --slot-allow
    zm, zl, zs = H - pin_z - pitch / 2, H - pin_z - pitch - band_m / 2 - 0.125, (z1 + slot_fit / 2 + ztop) / 2
    xa, xdh = W / 2 - (edge - slot_fit / 2) / 2, W / 2 - edge - drop_front / 2 - 0.125
    holes = [(x, zm) for x in (-W / 2 + t / 2, -3.5, 0, 3.5, xa)]
    holes += [(x, zl) for x in (-W / 2 + t / 2, -3.5, 0, 3.5, xa)]
    holes += [(x, zs) for x in (-3.5, 0, 3.5, xa)]                     # top strip (open at the aft end)
    holes += [(xe - 0.75, zc - 0.75), (xe - 1.5, zc - 1.5)]              # curve insert
    holes += [(x, z) for z in (23.875, 21.5, 19.125, zb + 0.0625) for x in (xdh, xa)]  # leg
    hole_u = unary_union([Point(p).buffer(scr_d / 2, RES) for p in holes])
    assert hole_u.intersection(sl).area == 0 and o.contains(hole_u)
    body = o.difference(sl)                      # outline with the slots (the drop slot opens through the top edge)
    parts = sorted(getattr(body, "geoms", [body]), key=lambda g: -g.area)
    assert len(parts) == 2, f"expected the plate and one curve insert, got {len(parts)} pieces"
    print("pieces: plate %.4f in2, insert %.4f in2 (bounds %s)" % (parts[0].area, parts[1].area, [round(v, 3) for v in parts[1].bounds]))
    print(f"holes {len(holes)}  outline {o.area:.4f} in2  slots {o.intersection(sl).area:.4f} in2  "
          f"net {body.difference(hole_u).area:.4f} in2  bounds {o.bounds}")
    return parts, holes, (-W / 2, zbot)          # DXF origin at the plate's lower front corner


def coupon():
    """4 x 3 in test piece with the plate's critical features, to cut before the plates:
    slot A at the finished width (plasma accuracy with CAM's kerf), slot B as cut for the plate
    (with --slot-allow), slot C like the drop slot: open through the top edge, with the plate's
    0.56" screw strip beside it and two screw marks in that strip. ID dots: 1 by A, 2 by B."""
    CW, CH, xc = 4, 3, 4 - edge
    o = box(0, 0, CW, CH)
    sl = unary_union([slot((0.75, 2.25), (2.5, 2.25), w=slot_fit), slot((0.75, 1.25), (2.5, 1.25)),
                      slot((xc, CH), (xc, 0.75))])
    body = o.difference(sl)
    assert body.geom_type == "Polygon"
    xa = CW - (edge - slot_fit / 2) / 2
    holes = [(xa, 2.25), (xa, 1.25)]
    ids = [(0.35, 2.25), (0.3, 1.25), (0.45, 1.25)]
    print(f"coupon {CW} x {CH} in: slot A {slot_fit * IN:.2f} mm, slot B/C {slot_w * IN:.2f} mm, "
          f"strip {(CW - xc - slot_fit / 2):.3f} in finished")
    return [body], holes, (0, 0), ids


ids = []
if a.coupon:
    parts, holes, (ox, oz), ids = coupon()
else:
    parts, holes, (ox, oz) = plate()

ezdxf.options.write_fixed_meta_data_for_testing = True   # no timestamps/GUIDs: same input, same file
doc = ezdxf.new("R2010"); doc.header["$INSUNITS"] = 4; m = doc.modelspace()
f = lambda x, z: ((x - ox) * IN, (z - oz) * IN)
for ring in [r_ for g in parts for r_ in (g.exterior, *g.interiors)]:
    m.add_lwpolyline([f(*p) for p in ring.simplify(1e-5).coords], close=True)
if a.marks or a.coupon:
    doc.layers.add("ETCH", color=3)
for p in holes:
    if a.marks or a.coupon:
        m.add_circle(f(*p), mark_d / 2 * IN, dxfattribs={"layer": "ETCH"})
    else:
        m.add_circle(f(*p), scr_d / 2 * IN)
for p in ids:
    m.add_circle(f(*p), mark_d / 2 * IN, dxfattribs={"layer": "ETCH"})
if a.out:
    doc.saveas(a.out)
