# SH-001 · Countertop risers (36" test height)

Four printed corner risers that lift the old wooden countertop off the office file cabinet, from
about 31" to a 36" work surface. The goal is to try the height out as a maker-space bench before building anything permanent.
Each riser hooks over one top corner of the cabinet with a 4 mm skirt, so it can't slide off. A small L-shaped key
on top sits inside the inner corner of the batten frame under the countertop. The countertop is half of a longer
top that was sawn in two, so its **right end has no batten**. The right risers therefore carry a `batten_d`-tall pad
that the panel rests on directly, and the pad's end stops the top moving front to back. Side to side, the left risers
hold the left batten from both sides: the key on the inside and a `lip_w` 5 mm lip outside the countertop's left edge.

| | |
|---|---|
| Status | designed v1, sliced, not printed; mating dims **from photos, unverified** |
| Process | 3D print (Bambu X2D, 0.4) |
| Material | PLA (indoor, compression only). 3 walls, 15 % infill, tree supports under the keys only |
| Fasteners / hardware | none |
| Key dims | riser height (`raise`) 127.6 mm = 36" − (cabinet 29.6" + batten 3/4" + panel 5/8") |
| Print | FL 173 g / 2 h 43 m, FR 156 g / 2 h 21 m, BL 113 g / 1 h 58 m, BR 98 g / 1 h 37 m: **540 g, ~9 h** |

## How it fits
- The countertop is a ~5/8" panel with a frame of ~3/4" battens around the underside. Today the battens
  rest on the cabinet's top edges (cabinet top 29.6" + 1.4" countertop edge ≈ the 31" measured surface).
- The risers recreate that: the battens rest on the riser tops, 127.6 mm higher.
- Skirt (`t` 4 mm × `skirt_d` 10 mm) wraps the cabinet's outside faces at each corner. It hangs
  less far than the battens do now, so the drawers still clear it. The right-side skirts have to fit in
  the gap to the next cabinet (about 6 mm in the photo).
- The left keys (`key_h` 12 mm, less than the 19 mm batten depth) sit `key_c` 1.5 mm inside the batten inner faces;
  the left lip is 1.5 mm outside the countertop edge. The left risers' outer skirt is 12.9 mm thick (open end, no neighbour).
- Right risers: no key. The pad is 30 mm wide and stops 1.5 mm short of the front/back batten inner faces.
- The top's front batten is about 1.4" in front of the cabinet face, so the front risers reach
  33 mm forward to place their keys there. The back keys sit at the cabinet's back face.
- Countertop is centred side to side; `top_back` sets how far its back edge is behind the cabinet
  (default 3/4", i.e. touching the wall as it is today).

## Measure before printing (all from photos)
| Parameter | Value used | Measure |
|---|---|---|
| `cab_h` | 29.6" | floor to cabinet top edge |
| `cab_w`, `cab_d` | 31" × 20" | cabinet outside, at the top |
| `top_w`, `top_d`, `top_t` | 31.5" × 23" × 5/8" | countertop, and the panel thickness without battens |
| `batten_w`, `batten_d` | 3/4", 3/4" | batten width, and depth below the panel |
| `top_back` | 3/4" | how far the countertop's back edge sits behind the cabinet back |
| (check) | | frame inner opening ≈ `top_w − 2·batten_w` × `top_d − 2·batten_w` (photo: ~30" × 21.5") |
| (check) | | gap to the next cabinet ≥ `t`, gap behind the cabinet ≥ `t`; face-frame lip at the front corners? |

The quickest fit test is to print one back riser. It's the cheapest, and it shows whether the skirt seats on the corner and the
key lands inside the frame corner.
The stapled cleat under the countertop is not modelled. It's inside the frame and rises with the top, so it
touches nothing.

## Files
- `countertop-risers.json`: source (risers + reference bodies `Cabinet`, `Countertop` for fit inspection).
- `print.json` → `print/riser-{front,back}-{left,right}.3mf`, laid on the outer side face (layers
  run vertically, load along the layers, supports only under the 12 mm keys).
- `slice.json`: PLA, 3 walls, 15 %, tree supports from the plate.
- `out/fit-iso.png`, `out/riser-fl.png`, `out/riser-fl-outside.png`, `out/section-side.png`, `out/riser-right-end.png`, `out/section-front-{L,R}.png`.

## Log
- 2026-11-24: v2, the countertop has no batten at its sawn right end: right risers get a pad under the panel,
  left risers get an outside lip. Volumes match by hand (FL 614 692, BL 351 224, FR 552 501, BR 306 038 mm³). 540 g.
- 2026-11-24: v1 designed from DW's photos. Hand volumes match SolidCraft exactly (FL 506 897 mm³,
  BL 282 208 mm³, countertop 8 397 346 mm³); top surface at 914.4 mm. Sliced for X2D: 480 g total.
