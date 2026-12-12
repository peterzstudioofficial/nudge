#!/usr/bin/env python3
"""
Writes the start-up commands for a cheap 2.8"/3.2" ILI9341 SPI screen (320x240), in the format
the Raspberry Pi kernel's panel-mipi-dbi driver loads from /lib/firmware/panel.bin.

  make_panel.py OUT [--flip] [--rgb] [--invert]

  --flip    turn the picture upside down (the other landscape way round)
  --rgb     swap red and blue (some modules wire the colours the other way)
  --invert  invert colours (IPS versions of the module)

File format: "MIPI DBI" padded with NULs to 15 bytes, a version byte (1), then commands: the
command byte, how many bytes follow, those bytes. Command 0x00 with one byte is a pause in ms.
"""

import sys

MAGIC = b"MIPI DBI" + bytes(7)


def ili9341(flip=False, rgb=False, invert=False):
    # Memory access control: MV (swap rows/columns) makes it landscape; MY|MX turns it round.
    madctl = 0x20 | (0xC0 if flip else 0x00) | (0x00 if rgb else 0x08)
    cmds = [
        (0x01, []),  # software reset
        (0x00, [150]),
        (0xEF, [0x03, 0x80, 0x02]),
        (0xCF, [0x00, 0xC1, 0x30]),
        (0xED, [0x64, 0x03, 0x12, 0x81]),
        (0xE8, [0x85, 0x00, 0x78]),
        (0xCB, [0x39, 0x2C, 0x00, 0x34, 0x02]),
        (0xF7, [0x20]),
        (0xEA, [0x00, 0x00]),
        (0xC0, [0x23]),  # power control
        (0xC1, [0x10]),
        (0xC5, [0x3E, 0x28]),  # VCOM
        (0xC7, [0x86]),
        (0x36, [madctl]),
        (0x3A, [0x55]),  # 16 bits a pixel
        (0xB1, [0x00, 0x18]),  # frame rate
        (0xB6, [0x08, 0x82, 0x27]),
        (0xF2, [0x00]),
        (0x26, [0x01]),  # gamma curve
        (0xE0, [0x0F, 0x31, 0x2B, 0x0C, 0x0E, 0x08, 0x4E, 0xF1, 0x37, 0x07, 0x10, 0x03, 0x0E, 0x09, 0x00]),
        (0xE1, [0x00, 0x0E, 0x14, 0x03, 0x11, 0x07, 0x31, 0xC1, 0x48, 0x08, 0x0F, 0x0C, 0x31, 0x36, 0x0F]),
    ]
    if invert:
        cmds.append((0x21, []))
    cmds += [(0x11, []), (0x00, [120]), (0x29, []), (0x00, [20])]  # wake, pause, display on
    out = bytearray(MAGIC + bytes([1]))
    for cmd, args in cmds:
        out += bytes([cmd, len(args), *args])
    return bytes(out)


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1].startswith("-"):
        print(__doc__)
        sys.exit(1)
    data = ili9341("--flip" in sys.argv, "--rgb" in sys.argv, "--invert" in sys.argv)
    with open(sys.argv[1], "wb") as f:
        f.write(data)
    print(f"wrote {sys.argv[1]} ({len(data)} bytes)")
