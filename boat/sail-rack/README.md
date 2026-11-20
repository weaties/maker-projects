# BT-001 · J105 sail rack (tilting, ceiling-hung)

A ceiling rack in Alex and Victoria's garage for the J105's full race inventory and the boat's
cushions. It works like the one at the North Sails loft. The rack runs north–south under the
ceiling joists, three joists wide, about 3′ off the east wall (the wall away from the garage door). It's hinged 6″ off
the south wall and lined up on the man door in the north wall. A line through two blocks in the
joist bay, led to a tackle and cleat on the north wall, lowers the north end 9°. Bags then slide
straight in from outside through the man door, and the line hauls it back up flat.

| | |
|---|---|
| Status | concept v2: room from a Polycam scan; ceiling height and door offset to be confirmed |
| Process | site-built lumber (no CNC) |
| Material | 2x4 SPF frame, 1x4 floor slats and diagonal braces, steel hinge brackets, ½" pin |
| Hardware | 2 pin hooks + ½" pin, 2 eye bolts, 6 blocks, two 4:1 tackles (north and south walls), 2 cleats, 2 safety hooks/chains, ply corner gussets, lags into the joists |
| Key dims | rack 18′ × 52″ × 24″ (spans 3 joists at 24″ o.c.); 6′7″ clear under it stowed; north end lowers to 3′10″, 3′3″ from the north wall |

## Requirements
- Holds 4 rolled sails (Ø12″ × 15′5″ tubes: 2 mains, 2 jibs) in one layer, 8 cushions two-high on top, and 3 spinnaker bags across the hinge bay.
  Bag sizes are **unverified**: measure the longest and fattest bag. `tube_L` and `tube_d` drive the rack.
- Room (Polycam scan, 2026-11-19): 19′10″–19′11″ E–W × 21′6.6″ N–S. The ceiling reads 8′8.9″–9′6.2″,
  and the model uses the lowest (**measure at the rack**). Garage door opening is about 15′3″ in the
  west wall. Man door is 2′9.5″ × 6′11″ in the north wall, centre about 70″ from the east wall
  (**measure**). Window is in the east wall. Joists look north–south in the photos; spacing assumed 24″ (**confirm**: at 16″, three joists is only 36″).
- Clearances: about 56″ from the open garage door. The pin is near the top of the rack, so the bottom of the
  hinge end swings about 3.5″ toward the south wall at 9°. With `back_gap` 6″ it clears by 2.5″ (v2 had 3″ and
  hit the wall by 1.1″). Free end to north wall: 39″ lowered, 35.9″ stowed, against a 33½″ man door swing.
  The stowed rack bottom (75″) is below the door top (83″), so an inswing door has only 2.3″ to spare when stowed.
- Loads (estimated from the cut list): rack about 220 lb plus about 200 lb of sails and cushions, so about 420 lb.
  About 105 lb on each hinge and each lift line, and about 30 lb per lift line's share on the hauling part through 4:1. Hinge and block loads go into the joists through a strongback and
  blocking that span several joists.
- South end lowers too (`tilt_s`), for the spinnaker bags. The pin normally sits in 2 ceiling hooks; the pin ends also hang on
  their own lines, led to a second 4:1 tackle on the south wall. Take the weight, lift the pin out, and the rack pivots on the
  north lift eyes: at 9° the end bay floor is ~50″ up, 8.8″ off the south wall. The south bay has no west-side diagonal
  (ply corner gussets instead), so bags go in from the side through a ~36″ × 17″ opening. Use one end at a time.
- Safety: 2 hooks or chains hold the stowed rack so the rope isn't the only support, and a stop
  strap limits how far it can drop.
- The scan files contain the street address. They stay out of this public repo.

## Files
- `sail-rack.json`: source of truth (SolidCraft script). The `tilt` parameter sets the angle: 0 = stowed, 9 deg = loading.
- `stowed-view.json`, `loading.json`, `ghost.json`, `kites.json` (south end lowered with a spinnaker bag going in): view variants run on top of the design by `build.sh`
  (south and west walls out / lowered with a bag going in through the man door / lowered with a ghost of the stowed position).
- `annotate.py`: dimension callouts on the two orthographic views → `out/elev-end.png`, `out/elev-side.png`.
- `./build.sh` regenerates everything (shaded views; path-traced renders of this scene show face striping in 0.43).

## Build plans
`python3 plans.py` (run by `build.sh`) reads the parameters from `sail-rack.json` and writes
`out/plan-1..5-*.svg|png` (side truss, floor frame, hinge and lift details, ceiling layout, rigging),
`out/cut-list.md`, `out/shopping-list.md` (Home Depot model numbers) and `out/build-steps.md`.
Build details that differ from the schematic model: hooks and pulley blocks hang from 2x4 blocking between the joists
(low for the pin hooks, high for the blocks); north lift eyes are eye bolts through the top rails, eye outboard, so
every line rises in the bay just outside the outer joists; the hinge cross sits 4″ in from the south end, clear of the pin.

## To check on site
1. Ceiling height to the bottom of the joists along the rack line.
2. East wall to the man door centre (the rack lines up on it), and which way the door swings.
3. Joist direction, size and spacing; the ceiling light position.

## Log
- 2026-11-18: v0 concept modelled for Alex and Victoria (side-wall location, 9° tilt, lumber frame).
- 2026-11-19: v2 moved to the real room from a Polycam scan and photos: N–S under the joists, hinged at the south wall, aimed at the north man door; 18′ rack; cars removed.
- 2026-11-19: v2.1 hinge end moved to 6″ off the south wall: at 9° its bottom swung 1.1″ into the wall (DW spotted it).
- 2026-11-19: v3 model axes fixed (+Y = north; v2 was mirrored, so the man door showed on the south). Rack three joists wide (52″) with the 4 tubes in one layer; 24″ tall instead of 28″, so 6′7″ headroom.
- 2026-11-19: v4 south end can be lowered too, on its own lines and a south-wall tackle, for loading the spinnaker bags from the west side.
- 2026-11-19: build plans: cut list, 5 drawings, Home Depot shopping list, build/install steps (plans.py). North lift eyes moved outboard of the rails; hinge cross moved clear of the pin.
