#!/bin/sh
# Slice the USB dock's parts with the user's Micron / PHA presets, on a copy of
# OrcaSlicer's data folder (4 walls, 25 % infill, no supports), into designs/.
# Usage: ./slice.sh [version]   (default v4)
set -e
V=${1:-v4}
HERE=$(cd "$(dirname "$0")" && pwd)
D=/home/seba/kDrive/Krake/switch-dock/designs
S=${ORCA_DATA_COPY:-/tmp/orca-data-bracket}
rm -rf "$S" && mkdir -p "$S"
cp -r ~/.config/OrcaSlicer/OrcaSlicer.conf ~/.config/OrcaSlicer/system ~/.config/OrcaSlicer/user ~/.config/OrcaSlicer/printers "$S"/
U="$S/user/default"
python3 - "$U/process/0.20mm Micron PHA.json" <<'PY'
import json, sys
f = sys.argv[1]; d = json.load(open(f))
d['compatible_printers'] = ['Micron 0.4 GOTO', 'MyKlipper 0.4 nozzle']
d['wall_loops'] = '4'; d['sparse_infill_density'] = '25%'; d['enable_support'] = '0'
json.dump(d, open(f, 'w'), indent=4)
PY
export APPIMAGE_EXTRACT_AND_RUN=1
# From v7 on the clamp jaw is a part of its own.
EXTRA=""; [ -f "$D/clamp-jaw-$V.stl" ] && EXTRA="$D/clamp-jaw-$V.stl"
OUT="$HERE/out"; rm -rf "$OUT"
~/Applications/managed/orca-slicer.AppImage --datadir "$S" --slice 0 --arrange 1 \
  --load-settings "$U/machine/Micron 0.4 GOTO.json;$U/process/0.20mm Micron PHA.json" \
  --load-filaments "$U/filament/ColorFabb PHA @micron.json" \
  --export-3mf "usb-dock-$V.3mf" --outputdir "$OUT" \
  "$D/usb-dock-$V.stl" "$D/cable-stop-$V.stl" $EXTRA > "$HERE/slice.log" 2>&1
cp "$OUT/plate_1.gcode" "$D/usb-dock-$V-micron-pha.gcode"
cp "$OUT/usb-dock-$V.3mf" "$D/usb-dock-$V-micron-pha.3mf"
grep -E "^; (estimated printing time \(normal|total filament used \[g\]|filament used \[m|max_z_height|curr_bed_type|first_layer_bed_temperature)" "$OUT/plate_1.gcode"
python3 -c "import json;r=json.load(open('$OUT/result.json'));print('result:',r['error_string'],'warnings:',r['warnings'])"
