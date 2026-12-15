#!/bin/sh
# Make a JPEG copy of an SVG figure (used for the lesson's share picture). Usage: sh .github/scripts/svg_to_jpg.sh path/to/figure.svg
set -e
SVG="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"; PNG="/tmp/$(basename "$1" .svg).png"
google-chrome --headless=new --no-sandbox --disable-gpu --hide-scrollbars --window-size=1200,675 --screenshot="$PNG" "file://$SVG" >/dev/null 2>&1
python3 -c "import sys;from PIL import Image;Image.open(sys.argv[1]).convert('RGB').save(sys.argv[2],quality=86,optimize=True)" "$PNG" "${1%.svg}.jpg"
echo "${1%.svg}.jpg"
