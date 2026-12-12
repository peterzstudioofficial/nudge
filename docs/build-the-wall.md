# Build the wall for under £20

The ND-1 on a Raspberry Pi 3, with your 3D-printed case and the jumper wires you already have.
No soldering: every part below plugs together with female jumper wires.

## What to buy (about £20)

Prices are AliExpress UK estimates (December 2026); they move a little week to week. Buy everything
in **one order** so it ships together (2–3 weeks), and pick listings whose photos show the
**pins already soldered on**.

| # | part | search for | about |
|---|---|---|---|
| 1 | 2.8" SPI screen, 320×240, ILI9341, no touch | `2.8 inch SPI TFT ILI9341 240x320` | £5.00 |
| 2 | 8×8 WS2812B flexible LED panel (64 LEDs) | `WS2812B 8x8 flexible panel` | £4.00 |
| 3 | Gateron Brown keyboard switches (soft bump), 10-pack. Rounder bump: Wingtree Matcha Cream (light tactile), about £3 at The Thoc Exchange | `Gateron brown switches 10pcs` | £2.00 |
| 4 | KY-040 rotary encoder module (pins already fitted; throw its plastic knob away) | `KY-040 rotary encoder` | £1.00 |
| 5 | solid aluminium knob, about 30 mm, 6 mm shaft, grub screw | `aluminium knob 30mm 6mm grub screw` | £2.50 |
| 6 | TTP223 capacitive touch module (pack of 5) | `TTP223 touch module` | £1.00 |
| 7 | USB mini microphone | `USB mini microphone` | £1.80 |
| 8 | mini slide switches SS12D00 (pack of 10) | `SS12D00 slide switch` | £0.60 |
| | delivery buffer | | £2.00 |
| | **total** | | **≈ £19.90** |
| 9 | optional: mini speaker with a 3.5 mm plug | `mini speaker 3.5mm USB powered` | £2.50 |

**Print these on your Bambu (free):** 4 keycaps (any MX keycap model on Printables), a key plate
with four 14 × 14 mm square holes, 1.5 mm thick (the switches clip in), and a 0.6 mm white layer
over the lights so they glow as soft squares instead of dots.

**Why these feel good:** keyboard switches give every press a proper bump or click, the encoder has
firm clicks as it turns, and the metal knob's weight makes it spin smoothly. A grub-screw knob fits
any 6 mm shaft, D-shaped or ridged, including the KY-040's.

**Cheapest instead:** 12 × 12 mm tactile buttons with caps (`12x12 tactile push button with cap`,
£1.20 for 10) instead of the switches, and the KY-040's own plastic knob instead of the metal one.
Saves about £3, but they feel cheaper.

**Nicer still (over £20):** a heavier 38 × 22 mm aluminium knob from Amazon UK (about £10), or
Wingtree Matcha Cream switches (rounder soft bump, about £3 at The Thoc Exchange).

## Can it all be wired without soldering?

| part | how it connects | |
|---|---|---|
| screen | 2.54 mm header pins, female jumper ends | yes: pick a listing with the pins soldered on |
| LED panel | its 3-pin JST SM plug: push male jumper ends into it | yes: get the **flexible** panel with plugs, not a rigid board with only solder pads. Hot glue once it works |
| key switches | a female jumper end onto each of the switch's 2 pins | probably: the pins are about the size of header pins, but this isn't confirmed. Test one when they arrive; if loose, squeeze the jumper's metal end gently with pliers. If it really won't hold, the tactile buttons wire for sure |
| dial (KY-040) | 5 header pins | yes. A bare encoder's short pins hold jumpers badly, so the module is the one to get |
| metal knob | grub screw onto the 6 mm shaft | yes: check the knob's hole is no deeper than about 12 mm |
| touch pad (TTP223) | 3 header pins | yes: pick a listing with the pins soldered (some come loose) |
| slide switch | 3 legs, 2.54 mm apart | yes |
| mic, speaker | USB, 3.5 mm jack | yes |

The lights run on GPIO21 (PCM), not GPIO18, so the headphone jack still works for the speaker.

**Free alternatives:** any old wired speaker or earphones work instead of part 8 (they're only for
spoken answers). A 3.2" ILI9341 screen is the same resolution if it's cheaper or you want it bigger.

**Already got?** This assumes you have a **microSD card** (16 GB or more) and a **micro-USB power
supply for the Pi 3** (5 V, 2.5 A; a good 2 A phone charger usually works). If not, add about
£4 and £5.

**Left out to stay under £20:** the NFC reader (any USB reader that types tag IDs plugs in later,
no wiring) and the dial's LED. The wall works without both.

**Why these parts:** the wall's design is exactly 320×240, so the 2.8" screen shows it pixel for
pixel. The 8×8 panel arrives with its plug already fitted, and gives both the 5×5 (top five rows)
and the light bar (bottom row), so there's nothing to solder. The case hides the LEDs in between.

## Spend less: reuse what you've got

Old gadgets often do the job for free. Only reuse things that run off USB or batteries you
**don't** open: never take apart a mains charger or plug, and never pull lithium batteries out of
old phones, vapes or power banks (they can catch fire).

| instead of | use | saves | how |
|---|---|---|---|
| Pi power supply | an old phone charger that says **5V 2A** (or more) + a micro-USB cable | £5 | plug in; a weaker one makes the Pi slow down or restart |
| microSD card | one from an old phone, camera or console (16 GB+) | £4 | it gets wiped |
| USB mic | an old USB webcam or USB headset | £1.80 | plug in; Nudge uses the first mic it finds |
| speaker | old wired earphones/headphones, or any speaker with an aux cable | £2.50 | into the Pi's 3.5 mm jack |
| dial + touch pad (parts 4–6) | an **old USB mouse**, taken out of its shell (2–3 screws) and mounted in the case | £4.30 + 8 wires (but no metal knob) | wheel = the dial, pressing the wheel = push, right button = the touch pad (assistant). Works with no setup |
| 4 keys + dial (parts 3–5) | a **USB macro pad with 4 keys and a knob** (`4 key 1 knob macro keyboard`, about £15 in the UK, so it costs more) | 13 wires | set its keys to 1, 2, 3, 4 and the knob to ← / → / Enter with the seller's free app on your PC, once. Proper clicky keys, no wiring |

With an old charger, SD card, webcam and earphones, the wall costs about **£18** in new parts.
Using an old mouse as the dial too brings it to about **£13.60**, but you lose the metal knob.

## Wiring (29 jumper wires)

Unplug the Pi first. Pin numbers are the Pi's header pins: pin 1 is the corner nearest the SD
card slot, odd pins along the inside row, even pins along the edge.

```
 dial +   3.3V  1 ●● 2  5V   → screen VCC
               3 ●● 4  5V   → LED panel 5V (red)
               5 ●● 6  GND  → screen GND
                7 ●● 8
 LED panel GND 9 ●● 10
 dial CLK     11 ●● 12
 dial DT      13 ●● 14 GND  → dial GND
 dial SW      15 ●● 16      → screen LED
 touch VCC    17 ●● 18      → screen DC
 screen SDI   19 ●● 20 GND  → touch GND
              21 ●● 22      → screen RESET
 screen SCK   23 ●● 24      → screen CS
 key 1 ground 25 ●● 26
              27 ●● 28
 key 1        29 ●● 30 GND  → key 2 ground
 key 2        31 ●● 32      → key 4 ground
 key 3        33 ●● 34 GND  → mic switch side leg
 key 4        35 ●● 36      → mic switch middle leg
 touch I/O    37 ●● 38
 key 3 ground 39 ●● 40      → LED panel DIN (green)
```

**Screen** (8 wires, its pins are labelled on the back): VCC → 2, GND → 6, CS → 24, RESET → 22,
DC → 18, SDI (MOSI) → 19, SCK → 23, LED → 16. Leave SDO and any T_ pins empty.

**LED panel** (3 wires into its input plug, the end with the arrow pointing *away*): red 5V → 4,
white/black GND → 9, green DIN → 40. Use male-to-female jumpers if the plug is a socket.

**Dial** (KY-040, 5 wires): CLK → 11, DT → 13, SW → 15, GND → 14, + → 1. The + must go to pin 1
(3.3 V), never to 5 V. Fit it through a 7 mm hole with its nut, then tighten the metal knob's grub
screw onto the shaft. Turns the wrong way? Swap the wires on 11 and 13.

**Touch pad** (TTP223, 3 wires): VCC → 17, GND → 20, I/O → 37. It feels a light touch through up to
about 3 mm of plastic, wood or card, so it sits hidden behind the case wall. For a bigger or more
sensitive area, press a patch of kitchen foil or copper tape against its round pad (no soldering).
Leave its small A and B pads unbridged so it works as a normal momentary pad.

**Keys** (4 switches, 8 wires, no soldering): clip the switches into the printed plate, then slide
jumpers' female ends onto each switch's two pins (either way round).
- signal: key 1 → 29, key 2 → 31, key 3 → 33, key 4 → 35;
- ground: key 1 → 25, key 2 → 30, key 3 → 39, key 4 → 32.

Pin 32 isn't normally a ground: Nudge holds it at ground for key 4 (`NUDGE_GND_PINS=12` in
`/etc/nudge/gpio.env`, on by default). *Cheapest build:* tactile buttons
wire the same way, using two diagonally opposite legs.
A dab of hot glue holds the jumpers on the legs once it all works.

**Mic switch** (2 wires): the middle leg → 36, one side leg → 34. Slid towards that side = mic on.
It tells Nudge to stop listening; for a hard off, unplug the USB mic.

**Mic and speaker:** the USB mic into any USB port; the speaker into the 3.5 mm jack.

**Power:** everything runs off the Pi's own supply. The lights are capped at 35 % brightness
(`NUDGE_LED_BRIGHTNESS`) so they stay within it; don't raise that above about 0.5 without a
separate 5 V supply for the panel.

## Software (20 minutes, mostly waiting)

1. Flash the Nudge image to the microSD card (or Raspberry Pi OS Lite then `install.sh`; see
   [first-run.md](first-run.md)). The installer sets up the 2.8" screen by itself.
2. First boot: the screen should show the clock. Then run the self-test:
   ```sh
   sudo nudge selftest
   ```
   A light runs along the **top row** of the 5×5 first, then down, while the bar fills. Then it
   asks you to press each key, turn and press the dial, touch the pad and flip the mic switch, and
   ticks each one off. Anything it doesn't hear: check those wires.

## If something looks wrong

| what you see | fix |
|---|---|
| Screen stays white | Check CS, DC, RESET and SCK, then `sudo nudge display spi slow` and reboot (long wires) |
| Picture upside down | `sudo nudge display spi flip`, reboot |
| Red and blue swapped | `sudo nudge display spi rgb`, reboot (add `flip` too if you needed it) |
| Colours look negative | `sudo nudge display spi invert`, reboot |
| Screen dark, Pi running | LED wire on pin 16; or move it to pin 17 (3.3 V) for always on |
| Lights start in the wrong corner | set `NUDGE_LED_ROTATE=90` (or 180, 270) in `/etc/nudge/gpio.env`, `sudo nudge restart` |
| Lights flicker or wrong colours | shorten the DIN wire; brightness is capped by `NUDGE_LED_BRIGHTNESS` |
| Mic always off | the switch is the other way, or set `NUDGE_MIC_SWITCH=0` if you didn't fit one |
| Dial goes the wrong way | swap the wires on pins 11 and 13 |
| Key 4 does nothing | check its ground wire; pin 32 only works as a ground once Nudge is running |
| Want HDMI after all | `sudo nudge display hdmi`, reboot |

## For the case (sizes to design around)

- Screen module: PCB about 86 × 50 mm, visible area 58 × 43 mm, mounting holes in the corners.
- LED panel: 80 × 80 mm, 10 mm between LEDs. Show a 5 × 5 window over columns 2–6 of the top
  five rows, and a slot over the bottom row for the bar; block the light from rows 6–7.
- Keys: a plate with 14 × 14 mm square holes, 1.5 mm thick, 19 mm apart (centre to centre); leave
  about 20 mm behind the plate for the switch body and jumper ends.
- Dial: KY-040 board about 32 × 19 mm, 7 mm hole for its threaded collar (M7 nut), 6 mm shaft
  about 15 mm long; leave room for a 30 mm knob.
- Touch pad: 15 × 11 mm module behind a thin (≤ 3 mm) patch of the case.
- Air: a few vents near the Pi; the Pi 3 gets warm running the screen in software.
