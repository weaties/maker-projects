# VN-003 · Big Air Home Assistant hub case

One printed enclosure for the van's Home Assistant kit: a Raspberry Pi 5 with the Active Cooler and
the Raspberry Pi SSD Kit (M.2 HAT+ with 512 GB SSD) stacked on top, and a GL.iNet GL-MT3000
(Beryl AX) router, side by side on one tray with a screwed-on vented lid. The SkyPro GPS receiver
mounts outside the case (it needs sky view) and its cable comes in through the cable notch.

| | |
|---|---|
| Status | designed, **not yet printed** (all device dims unverified) |
| Process | 3D print, Bambu Lab X2D |
| Material | ASA (a parked van gets hot; PETG/PLA would creep) |
| Mass | base 204 g, lid 75 g (model); sliced 151 g + 54 g |
| Outside | 160 × 180 × 47 mm, 191 mm across the ears |
| Fasteners | 4 × M3 heat-set inserts + 4 × M3 × 8 pan head (lid); 4 × M2.5 × 12 button head (Pi, from under the floor into the HAT+ standoffs); 4 × #10 / M4 pan head through the ears into the van wall or shelf |

## Layout (top view, +Y = back)
```
 back wall  ┌──────────[ cable notch 80 × 16 ]──────────┐
            │ cable bay 44.5 deep   (2 zip-tie bridges) │
            │ Pi USB/ETH end ▼        router ports ▼    │
 USB-C  ◄── │ ┌ Pi 5 ┐            ┌── GL-MT3000 ──┐     │  ears ±X
 HDMI ×2    │ │85×56 │            │   120 × 83    │     │
            │ └──────┘            │  on 4 mm rails │     │
            │  BIG AIR            └───────────────┘     │
 front wall └──────── 19 intake slots (low) ───────────┘
```
- Pi 5 sits with its USB/Ethernet end facing the cable bay and its USB-C/HDMI edge against the
  -X end wall (openings for USB-C and both micro-HDMI). Standoffs 5 mm, Ø7.
- Router sits on two 4 mm rails (air channel under it, fed by the front-wall slots), located by
  side tabs and front/back stops; its port end faces the bay. Back stops are only 5 mm above the rail
  so they should clear the ports: check.
- Cables (router power + WAN, Pi–router Ethernet patch, GPS USB to the Pi) stay in the bay. The notch
  is open at the top, so cables with plugs on drop in before the lid goes on. Zip-tie them to the two
  bridges for strain relief. Stuff foam in the notch if dust is a problem.
- Lid: vent slots over the Pi (Active Cooler intake) and the router; 3 mm headroom over the router
  for a foam pad stuck under the lid, so the router can't rattle.

## Requirements
- Fits (**all unverified**, from datasheets/memory; measure before printing):
  - Pi 5: 85 × 56, M2.5 holes 58 × 49 at (3.5, 3.5); port positions as EL-001.
  - SSD Kit: M.2 HAT+ on 16 mm standoffs, stack ~27 mm above the floor; fits under the 41 mm cavity.
  - GL-MT3000: 120 × 83 × 34 mm with antennas folded (`router_l/w/h`). Port face assumed on the 83 mm end.
  - SkyPro GPS: outside; only its USB cable comes in.
- Environment: van interior, vibration, up to ~70 °C parked in sun → ASA, screwed lid, heat-set inserts.

## Files
- `ha-hub-case.json`: **source of truth**. Edit, then `./build.sh` (`--fast` skips the render).
- `print.json` → `print/`: base (floor down) and lid (top face down), 3MF + STL.
- `slice.json`: ASA, 4 walls, 25 % infill. On the X2D: base 4 h 30 m / 151 g, lid 1 h 55 m / 54 g.
- `out/`: `snap-iso.png`, `snap-open.png` (lid ghosted), `snap-top-open.png`, `measure.json`.

## Parameters
`W` 160, `D` 180, `H` 44, `wall` 3 (walls and floor), `corner_r` 6, `bay` 44.5, `side_clr` 1.5,
`pi_l` 85, `pi_w` 56, `router_l` 120, `router_w` 83, `router_h` 34, `rail_h` 4, `standoff_h` 5,
`insert_d` 4.0, `insert_depth` 6, `notch_w` 80, `notch_d` 16, `ear_t` 5, `ear_hole` 5, `lid_t` 3.
Derived: `pi_x0`, `pi_y0`, `rcx`, `rcy` (device positions). Standoffs, rails, tabs, bosses and ears
follow the parameters; the Pi port slots, vent slots, zip-tie bridges and label are plain numbers
for this size. If the router measures differently, change `router_*` and re-check `W`/`D`/`H`
(W = 2·wall + 2·side_clr + pi_w + 12 + router_w; D = 2·wall + 9.5 + router_l + bay).

## Verification (hand calc vs `eval`)
| Stage | Expected mm³ | Model mm³ |
|---|---|---|
| Shelled base | 167 521 | 167 521.0 |
| + bosses, standoffs, rails, tabs, ties | +19 742 | +19 663.7 (boss/wall overlap) |
| + port slots, notch, vents, ears | +3 050 | +3 049.4 |
| Lid (before label deboss) | 70 350 | 70 161.3 (label ≈ 190) |

## Before printing
1. Measure the router (L × W × H, which face the ports are on, port heights above its base) and the
   Pi + HAT+ stack height; update the parameters.
2. Check the HAT+ standoff thread depth: M2.5 × 12 assumes ≥ 4 mm of thread.
3. Optional test print: just the -X end wall (USB-C/HDMI) as a 0.2 mm slice to check port alignment.

## Log
- 2026-11-20: v1 designed (Claude). Not printed.
