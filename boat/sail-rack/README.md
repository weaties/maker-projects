# BT-001 · J105 sail rack (tilting, ceiling-hung)

A ceiling rack in Alex and Victoria's garage for the J105's full race inventory and the boat's
cushions. It works like the one at the North Sails loft. The rack hangs along the right-hand side
wall and hinges at the back wall end. A line through two blocks in the joist bay, led to a tackle
and cleat on the wall, lowers the door end 9° so bags can be slid in from the doorway, then hauls
it back up flat against the ceiling.

| | |
|---|---|
| Status | concept: sizes ASSUMED, waiting on garage measurements |
| Process | site-built lumber (no CNC) |
| Material | 2x4 SPF frame, 1x4 floor slats and diagonal braces, steel hinge brackets, ½" pin |
| Hardware | 2 hinge brackets + ½" bolts, 2 eye bolts, 3 blocks, 4:1 tackle or brake winch, cleat, 2 safety hooks/chains, lags into truss chords |
| Key dims | rack 18′6″ × 40″ × 28″; 6′6″ clear under it stowed; door end lowers to 3′8″ |

## Requirements
- Holds 4 rolled sails (Ø12″ × 15′5″ tubes: 2 mains, 2 jibs), 3 spinnaker bags, and about 8 cushions.
  All sizes **unverified**: measure the longest and fattest bag. `tube_L` and `tube_d` drive the rack.
- Garage **assumed** 24′ × 24′ with a 9′ ceiling to the underside of exposed truss chords at 24″ o.c.,
  and one 16′ sectional door centred on the front wall. The rack must clear the door's horizontal
  track: it needs **≥ 46″ from the side wall to the track**, and this layout leaves about 3½″ to spare.
- Loading: the free end stops about 5½′ from the door wall, behind the 4′ wall pier, so a bag
  can't go in dead straight. It goes in at about 25° through the door opening with the right-hand
  car backed out. Rolled bags bend enough for this. Take the end gate out first.
- Loads (estimated): rack about 175 lb of lumber, plus about 200 lb of sails and cushions, so about
  375 lb in all. About 95 lb on each hinge and each lift line, and about 60 lb on the hauling part
  through 4:1. A brake winch (trailer-winch type) is easier and holds by itself.
- Trusses are usually designed for 10 psf on the bottom chord (light attic storage). This load is
  about 6 psf over the footprint, but the point loads at the hinges and blocks go through
  strongbacks lagged across 2–3 chords. Check the truss tags or ask the builder.
- Safety: 2 hooks or chains hold the stowed rack so the rope isn't the only support, and a stop
  strap limits how far it can drop.

## Files
- `sail-rack.json`: source of truth (SolidCraft script). The `tilt` parameter sets the angle: 0 = stowed, 9 deg = loading.
- `stowed-view.json`, `loading.json`, `ghost.json`: view variants run on top of the design by `build.sh`
  (left car removed and door closed / rack lowered with a bag going in / lowered with a ghost of the stowed position).
- `annotate.py`: dimension callouts on the two orthographic views → `out/elev-end.png`, `out/elev-side.png`.
- `./build.sh` regenerates everything; `out/render-*.png` are the path-traced pictures (skipped with `--fast`).

## Questions for the garage owners
1. Inside width and depth of the garage, and ceiling height to the bottom of the truss chords.
2. Door width, and the distance from the right-hand side wall to the door's horizontal track.
3. Which way the trusses run, and their spacing.
4. Anything already on that side wall or ceiling (lights, opener rail, shelves, a side door)?

## Log
- 2026-11-18: v0 concept modelled for Alex and Victoria (side-wall location, 9° tilt, lumber frame).
