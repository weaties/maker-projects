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
# view variants (tilt=0 is stowed; the variants lower it to 9 deg): see README "Views"
"$SC" run stowed-view.json --in "$NAME.sc" --save out/stowed.sc --quiet
"$SC" run loading.json --in "$NAME.sc" --save out/loading.sc --quiet
"$SC" run ghost.json --in "$NAME.sc" --save out/ghost.sc --quiet
CAM_STOWED='{"target":[2800,0,1750],"yaw":1.2,"pitch":0.0,"distance":6800,"fov":1.05}'
CAM_LOADING='{"target":[2600,-2600,1500],"yaw":0.5,"pitch":0.16,"distance":6600,"fov":1.0}'
snap() { "$SC" snapshot "$1" --out "out/$2.png" --camera "$3" --width 1600 --height 1000 --no-grid --no-axes "${@:4}" >/dev/null; }
snap out/stowed.sc view-stowed "$CAM_STOWED"
snap out/loading.sc view-loading "$CAM_LOADING"
FRONT=(--body "Front pier L:opacity=0" --body "Front pier R:opacity=0" --body "Door header:opacity=0")
CARS=(); for c in L R; do for p in body cabin "wheel 1" "wheel 2" "wheel 3" "wheel 4"; do CARS+=(--body "Car $c $p:opacity=0"); done; done
snap "$NAME.sc" view-end '{"target":[1200,0,1400],"yaw":0,"pitch":0,"distance":5200,"fov":0}' "${FRONT[@]}"
snap out/ghost.sc view-side '{"target":[0,0,1400],"yaw":1.5708,"pitch":0,"distance":8200,"fov":0}'
uv run -q annotate.py
if [[ "${1:-}" != "--fast" ]]; then
  for v in stowed loading; do [[ $v == loading ]] && cam=$CAM_LOADING || cam=$CAM_STOWED
    printf '{"commands":[{"command":"doc.open","params":{"path":"%s"}},{"command":"render.camera.set","params":{"camera":%s}}]}' "$PWD/out/$v.sc" "$cam" > out/render-$v.json
    "$SC" render out/render-$v.json --out out/render-$v.png --width 1600 --height 1000 --progressive --samples 96 --timeout 600 --overwrite >/dev/null
  done
fi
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
echo done
