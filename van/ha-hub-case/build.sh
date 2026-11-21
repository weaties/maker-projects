#!/usr/bin/env bash
# Rebuild this part from NAME.json. ./build.sh [--fast]  (--fast skips the path-traced render)
set -euo pipefail
cd "$(dirname "$0")"
find_hub() { local d="$PWD"; while [[ "$d" != / ]]; do [[ -f "$d/.maker-hub" ]] && { echo "$d"; return; }; d="$(dirname "$d")"; done
  echo "build.sh: no .maker-hub above $PWD; clone this repo into <hub>/projects/ or set MAKER_HUB" >&2; return 1; }
HUB="${MAKER_HUB:-$(find_hub)}"; SC="$HUB/tools/bin/solidcraft-cli"
NAME="$(basename "$PWD")"
mkdir -p out print
"$SC" run "$NAME.json" --save "$NAME.sc" --out "$NAME.step" --quiet
"$SC" eval "$NAME.sc" --json-out out/measure.json
python3 -c "
import json; d=json.load(open('out/measure.json'))
for b in d['bodies']: print(f'  {b[\"name\"]:12} {b.get(\"volume_mm3\",0):10.1f} mm3 {b.get(\"mass_g\",0):7.1f} g faces={b[\"faces\"]} closed={b[\"closed\"]}')"
[[ -f print.json ]] && "$SC" run print.json --in "$NAME.sc" --quiet
"$SC" snapshot "$NAME.sc" --out out/snap-iso.png --view iso --width 1200 --height 800 --no-grid --no-axes >/dev/null
[[ "${1:-}" != "--fast" ]] && "$SC" render "$NAME.sc" --out out/render.png --width 1600 --height 1000 --progressive --samples 128 --overwrite >/dev/null
# Bambu Lab: slice print/*.3mf for this Mac's printer (material/settings from slice.json; skipped
# without Bambu Studio or with NO_SLICE=1)
[[ -f print.json && -z "${NO_SLICE:-}" && -d "${BAMBU_STUDIO_APP:-/Applications/BambuStudio.app}" ]] && "$HUB/tools/bambu/slice.py" .
[[ -f drawing.json ]] && uv run -q "$HUB/tools/drawing/drawing.py" drawing.json
[[ -f shaper.json ]] && "$SC" run shaper.json --in "$NAME.sc" --quiet && for f in shaper/*.dxf; do uv run -q "$HUB/tools/shaper/to_shaper_svg.py" "$f"; done
if [[ -f plasma.json ]]; then
  : "${PLASMA_T:?set PLASMA_T to the plate thickness in mm, e.g. PLASMA_T=3.2 ./build.sh}"
  mkdir -p plasma && "$SC" run plasma.json --in "$NAME.sc" --quiet
  for f in plasma/*.dxf; do [[ "$f" == *.r12.dxf ]] && continue
    uv run -q "$HUB/tools/plasma/check_dxf.py" "$f" --thickness "$PLASMA_T" --out "${f%.dxf}.r12.dxf"; done
fi
# Fit check (this part only): place the Pi 5 stack, router and cable plugs in the case, check interferences, render
if [[ -f fit.json ]]; then
  "$SC" run fit.json --in "$NAME.sc" --save out/fit.sc --results --quiet > out/fit-results.json
  python3 - <<'PY'
import json, sys
def find(o):
    if isinstance(o, dict):
        if "interferences" in o: return o
        o = list(o.values())
    if isinstance(o, list):
        for v in o:
            r = find(v)
            if r: return r
r = find(json.load(open("out/fit-results.json")))
for x in r["interferences"]: print(f"  INTERFERENCE {x['a']} <-> {x['b']}: {x.get('volume_mm3', 0):.2f} mm3")
print(f"  fit check: {r['count']} interferences, {len(r.get('unchecked', []))} unchecked, {r['checked']} pairs")
sys.exit(1 if r["count"] or r.get("unchecked") else 0)
PY
  for v in iso top; do "$SC" snapshot out/fit.sc --out "out/fit-$v.png" --view $v --width 1200 --height 900 --no-grid --no-axes \
    --body Lid:opacity=0.15 --body Base:opacity=0.55 >/dev/null; done
  "$SC" snapshot out/fit.sc --out out/fit-ports.png --camera '{"target":[80,-18,11],"yaw":-1.25,"pitch":0.2,"distance":95}' \
    --width 1200 --height 800 --no-grid --no-axes --body Lid:opacity=0.15 >/dev/null
fi
echo done
