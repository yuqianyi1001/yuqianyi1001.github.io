#!/bin/zsh
# 合集封面：cover.html → out/cover-16x9.png（1920×1080）和 out/cover-4x3.png（居中裁切 1440×1080）
cd "$(dirname "$0")"
CHROME="${CHROME:-$HOME/Library/Caches/ms-playwright/chromium_headless_shell-1243/chrome-headless-shell-mac-arm64/chrome-headless-shell}"
mkdir -p out
"$CHROME" --headless --hide-scrollbars --window-size=1920,1080 --force-device-scale-factor=1 \
  --virtual-time-budget=2000 --screenshot="$PWD/out/cover-16x9.png" "file://$PWD/cover.html" 2>/dev/null
ffmpeg -v error -y -i out/cover-16x9.png -vf crop=1440:1080:240:0 out/cover-4x3.png
ls out
# 3:4 竖版：cover-3x4.html → out/cover-3x4.png（1080×1440）
"$CHROME" --headless --hide-scrollbars --window-size=1080,1440 --force-device-scale-factor=1 \
  --virtual-time-budget=2000 --screenshot="$PWD/out/cover-3x4.png" "file://$PWD/cover-3x4.html" 2>/dev/null
for r in 16x9 4x3 3x4; do sips -s format jpeg -s formatOptions 85 out/cover-$r.png --out out/cover-$r.jpg >/dev/null; done
ls out
