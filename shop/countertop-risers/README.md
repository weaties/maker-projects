# SH-001 · Countertop risers (36" test height)

Four printed cylindrical risers that lift the old wooden countertop off the office file cabinet to a 36" work
surface, to try the height out as a maker-space bench. Each one is a Ø40 mm column on a Ø80 mm foot, with a 10 mm
fillet between them. They stand on the cabinet top, 60 mm in from each corner, *inside* the countertop's batten
frame, so the panel rests on them directly. The sawn right end has no batten, and that no longer matters. The front,
back and left battens hang down around the risers, so the top can only shift until a batten meets a column.

| | |
|---|---|
| Status | v3 designed, sliced, not printed. Height **from photos, unverified** |
| Process | 3D print (Bambu X2D, 0.4), all four on one plate, standing upright, no supports |
| Material | PLA, 3 walls, 15 % infill |
| Hardware | optional: rubber pads or shelf liner under the feet and on the tops for grip |
| Key dims | riser height `rise` 146.7 mm = 36" − cabinet 29.6" − panel 5/8" |
| Print | 292 g, 5 h 16 m for all four |

## Measure before printing
The riser height is the only fit-critical number: **`rise` = 36" − (floor to cabinet top) − (panel thickness,
without battens)**. Measure `cab_h` and `top_t`, update them in `countertop-risers.json`, and run `./build.sh`.
Also check that nothing is screwed or stapled under the panel where the risers stand (60 mm in from each cabinet
corner; change `inset` to move them).

## Files
- `countertop-risers.json`: source (4 risers + the reference bodies `Cabinet` and `Countertop`).
- `print.json` → `print/risers-x4.3mf` (all four on one plate); `slice.json`: PLA, 3 walls, 15 %, no supports.
- `out/fit-iso.png`, `out/section-front.png`.

## Log
- 2026-11-25: v3, simple cylinders. v2 was printed and didn't fit; DW called it a waste of filament. Its skirts
  and keys depended on many photo-guessed dimensions. Riser volume 206 116 mm³ (hand: foot 25 133 + column
  178 046 + fillet 2 998 − chamfer 62). 292 g for four.
- 2026-11-24: v2, the countertop has no batten at its sawn right end: right risers get a pad under the panel,
  left risers get an outside lip. Volumes match by hand (FL 614 692, BL 351 224, FR 552 501, BR 306 038 mm³). 540 g.
- 2026-11-24: v1 designed from DW's photos. Hand volumes match SolidCraft exactly (FL 506 897 mm³,
  BL 282 208 mm³, countertop 8 397 346 mm³); top surface at 914.4 mm. Sliced for X2D: 480 g total.
