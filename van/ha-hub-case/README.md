# VN-003 · Big Air Home Assistant hub case

One printed enclosure for the van's Home Assistant kit: a Raspberry Pi 5 with the Active Cooler and
the Raspberry Pi SSD Kit (M.2 HAT+ with 512 GB SSD) stacked on top, and a GL.iNet GL-MT3000
(Beryl AX) router, side by side on one tray with a screwed-on vented lid. The SkyPro GPS receiver
mounts outside the case (it needs sky view) and its cable comes in through the cable notch.

| | |
|---|---|
| Status | v3 designed and fit-checked against device models, **not yet printed**; fit test print ready |
| Process | 3D print, Bambu Lab X2D |
| Material | ASA (a parked van gets hot; PETG/PLA would creep) |
| Mass | base 202 g, lid 75 g (model); sliced 149 g + 54 g |
| Outside | 197 × 145 × 47 mm, 176 mm front to back across the ears |
| Fasteners | 4 × M3 heat-set inserts + 4 × M3 × 8 pan head (lid); 4 × M2.5 × 12 button head (Pi, from under the floor into the HAT+ standoffs); 4 × #10 / M4 pan head through the ears (front and back walls) into the van wall or shelf |

## Layout (top view, +Y = back)
```
           ears          [ cable notch 80 × 16 ]          ears
 back wall ┌───────────────────────────────────────────────────┐
           │ cable bay 44.5 deep        (2 zip-tie bridges)    │
           │   router ports ▼ (back long side)    Pi USB/ETH ▼ │
           │ ┌──────────── GL-MT3000 ───────────┐   ┌ Pi 5 ┐   │ ──► USB-C + 2 × micro-HDMI
           │ │  120 × 83 on 4 mm rails          │   │85×56 │   │     (one 42.5 × 9 window, +X wall)
           │ ▌antenna up                antenna ▌   └──────┘   │
           │                                         BIG AIR   │
 front wall└────────────── 25 intake slots (low) ──────────────┘
           ears                                           ears
```
- **Pi 5 on the +X side**, USB/Ethernet end to the cable bay, USB-C/HDMI edge to the +X wall.
  (v1 had the board mirrored: its port holes were on the GPIO side and its USB-C faced the router.)
  Standoffs 5 mm, Ø7, screwed from under the floor into the M.2 HAT+ spacers.
- **Router on the -X side, lying across the case**: its ports are on a long side, which faces the
  bay. On two 4 mm rails along X (air channel under it, fed by the front slots), located by tabs on
  the Pi side and front/back stops. (v2 had it turned 90°, with the ports on a short end.)
- **Antennas deployed:** they fold along the router's short ends and hinge at the front corners,
  opposite the ports; raised, they stand through two 10 × 19 slots in the lid (tips ~40 mm above
  the lid). Raise them before the lid goes on.
- **Ears on the front and back walls**, clear of the Pi's power plug on the +X wall.
- Cables (router power + WAN, Pi–router patch, GPS USB into the Pi) stay in the bay; the notch is
  open at the top so terminated cables drop in. Zip-tie them to the two bridges.
- Lid: vents over the Pi's Active Cooler and the router; 3 mm over the router for a foam pad.

## Fit check (`fit.json`, run by `build.sh`)
Places the devices and cable plugs in the case, saves `out/fit.sc` (open it in SolidCraft to look
around) and runs `inspect.interference`; the build fails if anything overlaps. Pictures:
`out/fit-iso.png`, `out/fit-top.png`, `out/fit-ports.png`.

| Body | Source |
|---|---|
| Pi 5 board, Ethernet, USB stacks, USB-C, micro-HDMI, microSD, PCIe/camera connectors | bounding boxes of the parts in Raspberry Pi's official STEP (RP-010083, MIT licence; pip.raspberrypi.com). Port centres sit 2.45 mm above the PCB underside. |
| M.2 HAT+ (65 × 56.5, 16 mm stacking header) | official product brief |
| SSD 2230, ribbon loop, Active Cooler | **approximate** envelopes |
| GL-MT3000 body 120 × 83 × 34 | GL.iNet spec (no CAD exists: GL.iNet won't publish it, GrabCAD has none) |
| Antennas, router port positions | **estimated from GL.iNet photos: measure** |
| Plugs | typical overmolds: USB-C 12 × 6.5, RJ45 11.7 × 13, USB-A 16 × 8, 30 long |

Result v3: 0 interferences, 10 pairs checked.

## Fit test print (`print/ha-hub-case-fittest.3mf`, 58 min, 19 g ASA)
The Pi corner of the base cut out of the real model (the Pi footprint to the +X wall, 18 mm tall,
positioned from the Pi so it follows the layout): all four Pi standoffs with their counterbores, the
+X wall with the port window, and an M3 insert stub just behind the Pi's USB end. Unchanged in
shape from v2, so a v2 coupon still answers the same questions. Check:
1. Pi screws down onto the standoffs (with the HAT+ spacers) and USB-C/HDMI line up with the window;
   plug in the real power supply and an HDMI cable.
2. Heat-set insert goes into the stub straight and holds.
3. The Pi's USB-C edge sits ~0.4 mm from the wall: if it binds, raise the `2` in `pi_xe`.

## Files
- `ha-hub-case.json`: **source of truth**. Edit, then `./build.sh` (`--fast` skips the render).
- `print.json` → `print/`: base (floor down) and lid (top face down), 3MF + STL.
- `slice.json`: ASA, 4 walls, 25 % infill. On the X2D: base 4 h 35 m / 149 g, lid 1 h 51 m / 54 g, fit test 58 min / 18 g.
- `fit.json` → `out/fit.sc` + `out/fit-*.png`: devices placed in the case + interference check.
- `out/`: `snap-iso.png`, `fit-*.png`, `fittest.png`, `measure.json`.

## Parameters
`W` 197, `D` 145, `H` 44, `wall` 3 (walls and floor), `corner_r` 6, `bay` 44.5, `side_clr` 1.5,
`pi_l` 85, `pi_w` 56, `router_l` 120, `router_w` 83, `router_h` 34, `rail_h` 4, `standoff_h` 5,
`insert_d` 4.0, `insert_depth` 6, `ant_t` 7, `ant_w` 16, `ant_y` 10, `ant_top` 80, `ant_clr` 1.5, `notch_w` 80, `notch_d` 16, `ear_t` 5, `ear_hole` 5, `lid_t` 3.
Derived: `pi_xe` (Pi USB-C edge), `pi_y0`, `rcx`, `rcy`. Standoffs, rails, tabs, bosses, ears, antenna
slots and the fit-check bodies follow the parameters; the Pi port window, vent slots, zip-tie bridges and label are plain numbers
for this size. If the router measures differently, change `router_*` and re-check `W`/`D`/`H`
(W = 2·wall + side_clr + router_l + gap 11.5 + pi_w + 2; D = 2·wall + 9.5 + pi_l + bay, and the router
needs router_w + bay + 2·wall ≤ D).

## Verification (hand calc vs `eval`)
| Stage | Expected mm³ | Model mm³ |
|---|---|---|
| Shelled base | 167 521 | 167 521.0 |
| + bosses, standoffs, rails, tabs, ties | +19 742 | +19 663.7 (boss/wall overlap) |
| + port slots, notch, vents, ears | +3 050 | +3 049.4 |
| Lid (before label deboss) | 70 350 | 70 161.3 (label ≈ 190) |
| v2: port window replaces 3 slots | −398.9 | −398.8 |
| v2 lid: 3 fewer router vents, 2 antenna slots | +678.6 | +678.6 |
| v3 base: 197 × 145 shell (−214), 6 more front slots (−1 315) | −1 529 | −1 528.3 |
| v3 base: front slots start 2 mm higher (clear the ears) | +450 | +450.0 |
| v3 lid: plate −705, Pi vents 13→10 (+1 089), router vents 15×65 → 12×93 (−1 205) | −821 | −822.1 |

## Before printing the whole box
1. Print the fit test (above) and try the real Pi stack in it.
2. Measure the router: L × W × H; the antennas (thickness, width, distance of the hinge from the front
   corner, tip height above the base when deployed); and roughly where each port is on the long side.
   Update `router_*` / `ant_*` and the plug positions in `fit.json`, rebuild, and check the fit report.
3. Check the HAT+ spacer thread depth: M2.5 × 12 assumes ≥ 4 mm of thread.

## Log
- 2026-11-20: v1 designed (Claude). Not printed.
- 2026-11-21: v2. v1 had the Pi mirrored (port holes on the GPIO side, Pi USB-C into the router). Pi moved to +X and rotated correctly, router to -X; one port window (separate slots didn't clear a 12 × 6.5 USB-C plug); antenna slots in the lid for deployed antennas; fit check with device models (0 interferences); fit test coupon.
- 2026-11-21: v3. DW: the router's ports are on a long side and the antennas on the short ends, hinged opposite the ports. Router turned to lie across the case (ports to the bay), case widened to 197 × 145 to fit it beside the Pi; Pi unchanged relative to the +X wall and bay. Ears moved to the front/back walls (the +X front ear sat under the Pi's power plug). Fit check 0 interferences.
