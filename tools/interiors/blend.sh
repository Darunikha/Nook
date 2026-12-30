#!/bin/sh
# run make.py in the Store copy of Blender and wait for it: blend.sh <café> <work folder> <steps...>
D=$(cygpath -w "$(dirname "$0")"); mkdir -p "$2"; : > "$2/log.txt"
"$LOCALAPPDATA/Microsoft/WindowsApps/blender-launcher.exe" --background --python "$D\\make.py" -- "$1" "$(cygpath -m "$2")" $3 $4 $5 $6 $7 $8 $9
until grep -qE "^(done|FAILED)" "$2/log.txt"; do sleep 1; [ $((i=i+1)) -gt ${LIMIT:-560} ] && break; done; cat "$2/log.txt"
