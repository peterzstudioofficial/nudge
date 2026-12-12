#!/bin/bash
# Checks `nudge display` against a copy of a stock Raspberry Pi OS config.txt (no Pi needed):
#   bash pi-os/gpio/test_display.sh
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
mkdir -p "$T/boot" "$T/fw" "$T/etc"
printf 'dtparam=audio=on\ncamera_auto_detect=1\ndtoverlay=vc4-kms-v3d\nmax_framebuffers=2\n[all]\n' > "$T/boot/config.txt"
export NUDGE_BOOT="$T/boot" NUDGE_GPIO_DIR="$ROOT/pi-os/gpio" NUDGE_FIRMWARE_DIR="$T/fw" NUDGE_ETC="$T/etc"
D="$ROOT/pi-os/files/bin/nudge-display"
fail() { echo "FAIL: $*"; cat "$T/boot/config.txt"; exit 1; }

bash "$D" spi flip >/dev/null
grep -q '^dtoverlay=mipi-dbi-spi,spi0-0,speed=32000000$' "$T/boot/config.txt" || fail "no SPI overlay"
grep -q '^#nudge-spi# dtoverlay=vc4-kms-v3d$' "$T/boot/config.txt" || fail "KMS still on"
[ "$(head -c 8 "$T/fw/panel.bin")" = "MIPI DBI" ] || fail "panel.bin header"
grep -q WLR_RENDERER=pixman "$T/etc/display.env" || fail "no display.env"
bash "$D" spi slow >/dev/null
[ "$(grep -c '^# >>> nudge display' "$T/boot/config.txt")" = 1 ] || fail "block repeated"
grep -q 'speed=16000000' "$T/boot/config.txt" || fail "slow not applied"
bash "$D" hdmi >/dev/null
grep -q '^dtoverlay=vc4-kms-v3d$' "$T/boot/config.txt" || fail "KMS not restored"
! grep -q 'mipi-dbi' "$T/boot/config.txt" || fail "SPI overlay left behind"
[ ! -e "$T/etc/display.env" ] || fail "display.env left behind"
echo "display ok"
