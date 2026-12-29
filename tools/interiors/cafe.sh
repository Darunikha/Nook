#!/bin/sh
# everything for one café: cafe.sh <café> <work folder> <style folder> <painter folder>
set -e; N=$1; W=$2; R=$3; G=$4; HERE=$(cd "$(dirname "$0")" && pwd -W); export USE_HUB_KERNELS=NO HF_HUB_OFFLINE=1 PYTHONUTF8=1
if [ -z "$SKIP" ]; then mkdir -p "$W/guide"; rm -f "$W"/guide/*; LIMIT=1500 sh "$HERE/blend.sh" $N "$W" build guide bake; grep -q "^done" "$W/log.txt"; "$G/../venv/Scripts/python" "$HERE/repack.py" "$W" shell; fi
cd "$G"; ../venv/Scripts/python "$HERE/depth.py" "$W/guide"
for pass in "" rest; do ../venv/Scripts/python "$HERE/rooms.py" $N "$W" "$R" "$G/out" $pass > $N.json; venv/Scripts/python encode.py $N.json; venv/Scripts/python paint.py $N.json; done
venv/Scripts/python "$HERE/project.py" $N "$W" "$G/out"; echo ALL DONE $N
