#!/bin/zsh
# 封面三尺寸：16:9 = 第 1 张图卡；4:3、3:4 由 cover.html 导出
cd "$(dirname "$0")"
CHROME="${CHROME:-$HOME/Library/Caches/ms-playwright/chromium_headless_shell-1243/chrome-headless-shell-mac-arm64/chrome-headless-shell}"
mkdir -p out
cp out/card-1.png out/cover-16x9.png
"$CHROME" --headless --hide-scrollbars --window-size=1440,1080 --force-device-scale-factor=1 \
  --virtual-time-budget=2000 --screenshot="$PWD/out/cover-4x3.png" "file://$PWD/cover.html" 2>/dev/null
"$CHROME" --headless --hide-scrollbars --window-size=1080,1440 --force-device-scale-factor=1 \
  --virtual-time-budget=2000 --screenshot="$PWD/out/cover-3x4.png" "file://$PWD/cover.html?r=3x4" 2>/dev/null
for r in 16x9 4x3 3x4; do sips -s format jpeg -s formatOptions 85 out/cover-$r.png --out out/cover-$r.jpg >/dev/null; done
ls out | grep cover
