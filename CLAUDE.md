# Working on Nudge

Peter's school ecosystem: the Pi wall (pi-hub, pi-screen, pi-os), the phone apps (apps, android),
the Windows app (windows-desktop) and shared code (shared). Docs live in docs/.

## Hardware choices

- Budget first. The wall's parts are kept under £20 (not counting the Pi 3, the 3D-printed case
  and jumper wires he already has). See docs/build-the-wall.md.
- Before buying a part, look for a cheap ready-made gadget, or something he may already own, that
  can be reused or rewired: an old USB mouse as the dial, a webcam as the mic, earphones as the
  speaker, a USB macro pad as keys. Choose it when it is safe, works well day to day, and is
  cheaper or simpler. Say what it saves.
- Safe means low-voltage, USB- or battery-powered parts used as they are. Never suggest opening
  mains chargers or plugs, or salvaging lithium cells.
- Prefer parts with pins already soldered, plug-in connectors and jumper wires: no soldering.
- Think about how it looks and feels, not just whether it works: things he touches every day
  should feel satisfying (tactile or clicky key switches, a detented encoder, a heavy metal knob)
  and look finished (diffused lights, a clean case). Give the cheap pick and the nice pick, with
  the price difference against the £20.
- Prices: give UK estimates, say they are estimates, and give search terms.

## Rules that always apply

- Never commit or print API keys; personal data (private/nudge-setup.json) stays out of git.
- Run `python3 scripts/subset-icons.py` and `node scripts/theme-palette.mjs` before committing.
