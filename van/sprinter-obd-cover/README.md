# VN-004 · Sprinter OBD / fuse cover with WiCAN Pro blister

A printed replacement for the OEM cover over the OBD port and fuse block in the driver's footwell of
the 2017 Sprinter (Big Air). The MeatPi WiCAN Pro plugged into the OBD port stops the OEM cover from
closing, so this copy has a blister over the reader. It keeps the OEM fixings: the hinge strip at the
bottom goes into the slot under the fuse block, and the OEM quarter-turn fastener (moved over from the
old cover) locks it into the grey receptacle at the top.

| | |
|---|---|
| Status | v1 modelled from photos and a partial scan; **every fit dimension except the caliper readings is UNVERIFIED**; not printed |
| Process | 3D print (Bambu X2D), tilted 47° about X, tree supports inside |
| Material | ASA (cab heat when parked; van rule) |
| Fasteners / hardware | OEM quarter-turn fastener, moved over from the old cover |
| Key dims | 151 × 290 mm planform (chord), face R180, 3 mm walls, 29 mm flanges; 211 cm³, 226 g part, about 317 g / 14 h with supports |

## How the model is built
Axes: X across the cover, +Y along it toward the fastener end, +Z out of the face toward the cabin.
- The face is a cylinder of radius `rf` with its axis along X at (Y=`yap`, Z=-`rf`): it is convex
  along its length (the banana in the side photo) and straight across.
- The walls follow the planform outline (`xl`, `xr`, `yb`, `yt` and the corner offsets in `gen.py`).
  They are `fl` deep measured radially, but no deeper than `flz` along Z, so the steep ends don't grow
  deep walls. The hinge end is open.
- The hinge strip is `sw` × `st`. It sits flush with the inside of the face and runs `sl` (in Y) past
  the hinge end.
- The blister follows the face curve, `bh` proud of it, over a pocket of `rw` × `rl` plus `rc` clearance at (`rx`, `ry`).
- `fd` is the hole for the OEM fastener, at (`fx`, `fy`) and normal to the face. Its axis vector is
  written as numbers for `rf` = 180, `yap` = 14, `fy` = 69; recompute it if those change.

`gen.py` writes `sprinter-obd-cover.json`. It computes the inner (wall) outline from the outer
outline as exact expressions in `t`. To change the outline shape, edit `gen.py`. To change a size,
edit the parameter in `gen.py` (or the JSON), then run `python3 gen.py && ./build.sh --fast`.

## Where the numbers came from
| Parameter | Value | Source |
|---|---|---|
| `t` | 3 | caliper, OEM wall at the flange edge: 3.12 |
| `fl` | 29 | caliper, side flange depth: 28.3 and 29.9 |
| `st`, `sw` | 2.78, 70.5 | caliper, hinge strip (a second reading of 65.65 is not yet placed) |
| `xl`, `xr`, `yb`, `yt`, corners | 75, −76, −131, 159 | ruler photo of the outside, read off the image: UNVERIFIED (±5 mm) |
| `rf`, `yap` | 180, 14 | side photo (chord about 300, bow about 80) cross-checked with the scan: UNVERIFIED |
| `sx`, `sl` | −13, 9 | photo; a caliper reading of 14.2 or 24.1 is probably the strip's reach: UNVERIFIED |
| `fx`, `fy`, `fd` | 3, 69, 16 | photo of the fastener position; hole size a guess: UNVERIFIED |
| `rx`, `ry`, `rw`, `rl` | −32, 100, 26, 66 | van photos and rulers (reader about 63 long, 23 across): UNVERIFIED |
| `bh` | 20 | guess at how far the reader stands proud of the closed cover: UNVERIFIED |

The Polycam scan (`scan/oem-cover-polycam.stl`, metres, Y up) covers only about 234 mm of the
part and has holes. Its scale also disagrees with the ruler photos, so it was used only to confirm
the shape. Clipping the tabletop out of it took a plane fit to triangles facing up.

Not modelled yet:
- the swept lip along the `xr` side
- the pointed horn at the hinge-end corner on the `xl` side
- the locating ribs inside the flanges
- the recessed dish around the fastener head

## Fit check before the 14 h print
Print the gauges first (about 1.5 h, 30 g):
- `print/gauge-profile.3mf`: the side view of the cover (face arc plus flange depth) in two halves.
  Butt the halves together on the bench, stand the OEM cover on its side next to them, and compare
  the curve and the end positions. If they differ, adjust `rf`, `yap`, `yb` and `yt`.
- `print/gauge-outline-*.3mf`: the planform as a 3 mm frame in two halves. Lay the OEM cover face-down
  on it and read off how far each edge is out. If it's out, adjust `xl`, `xr`, `yb`, `yt` and the corners in `gen.py`.

Then measure with the cover off:
- [ ] Reader position: from the opening's top edge and its left edge to the reader's top-left corner.
- [ ] How far the reader stands proud: lay a straightedge across the opening rim over the reader and
      measure from the straightedge to the reader face (negative if it's below).
- [ ] The OEM fastener: its shank diameter, and whether it pulls out of the old cover.
- [ ] Hinge strip: where it sits across the cover, and how far it reaches past the cover edge.

## Requirements
- Must close flush with the knee panel and hold with the OEM hinge strip and quarter-turn fastener.
- Clears the WiCAN Pro by `rc` all round. The reader runs warm; add vent slots if it gets hot.
- Environment: footwell, kicks and scuffs, cab heat in summer.

## Files
- `gen.py` → `sprinter-obd-cover.json`: source of truth (SolidCraft script). `./build.sh` regenerates the rest.
- `print.json` → `print/`: the cover tilted 47° to fit the X2D (151 × 227 × 255 mm), and the gauges.
- `slice.json`: ASA, 4 walls, 20 % infill, tree supports, for all four plates.
- `scan/oem-cover-polycam.stl`: raw Polycam scan of the OEM cover (metres).
- `out/snap-iso.png`, `snap-cabin.png` (from the cabin, +Y up), `snap-side.png`, `snap-inside.png`.

## Log
- 2026-11-21: v1 modelled from photos, caliper readings and a partial Polycam scan. Slices at
  13 h 55 min and 317 g ASA (226 g of it is the part). Not printed.
