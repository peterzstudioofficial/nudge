# Build the wall for under £20

The ND-1 on a Raspberry Pi 3, with your 3D-printed case and the jumper wires you already have.
No soldering: every part below plugs together with female jumper wires.

## What to buy (about £16–19)

Prices are AliExpress UK estimates (December 2026); they move a little week to week. Buy everything
in **one order** so it ships together (2–3 weeks), and pick listings whose photos show the
**pins already soldered on**.

| # | part | search for | about |
|---|---|---|---|
| 1 | 2.8" SPI screen, 320×240, ILI9341, no touch | `2.8 inch SPI TFT ILI9341 240x320` | £5.00 |
| 2 | 8×8 WS2812B flexible LED panel (64 LEDs) | `WS2812B 8x8 flexible panel` | £4.00 |
| 3 | 12×12 mm tactile buttons with caps (pack of 10) | `12x12 tactile push button with cap` | £1.20 |
| 4 | KY-040 rotary encoder module + knob | `KY-040 rotary encoder` | £1.00 |
| 5 | TTP223 capacitive touch module (pack of 5) | `TTP223 touch module` | £1.00 |
| 6 | USB mini microphone | `USB mini microphone` | £1.80 |
| 7 | Mini slide switches SS12D00 (pack of 10) | `SS12D00 slide switch` | £0.60 |
| | delivery buffer | | £2.00 |
| | **total** | | **≈ £16.60** |
| 8 | optional: mini speaker with a 3.5 mm plug | `mini speaker 3.5mm USB powered` | £2.50 |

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
| dial + touch pad (KY-040, TTP223) | an **old USB mouse**, taken out of its shell (2–3 screws) and mounted in the case | £2 + 8 wires | wheel = the dial, pressing the wheel = push, right button = the touch pad (assistant). Works with no setup |
| 4 keys + dial (buttons, KY-040) | a **USB macro pad with 4 keys and a knob** (`4 key 1 knob macro keyboard`, about £15 in the UK; only worth it for nicer keys) | 13 wires | set its keys to 1, 2, 3, 4 and the knob to ← / → / Enter with the seller's free app on your PC, once. Proper clicky keys, no wiring |

With an old charger, SD card, webcam, earphones and mouse, the wall costs about **£12** in new
parts (screen, LED panel, buttons, switches, delivery).

## Make it feel good

The keys and the dial are what you touch every day, so they're worth a few pounds more.
Prices seen in search results on 12 December 2026; check before buying.

| part | pick | about | why |
|---|---|---|---|
| keys | 4 mechanical keyboard switches, e.g. Gateron Brown (tactile bump) or Outemu clicky, 10-pack from Mechbox (UK) | £2–£5.50 | a proper keyboard feel; their two pins take female jumper ends |
| keycaps | print them on your Bambu (lots of MX keycap models on Printables), or blank XDA/DSA caps | free–£3 | match the case colour |
| key plate | print a plate with 14 × 14 mm square holes, 1.5 mm thick; the switches clip in | free | solid, no wobble |
| dial encoder | Bourns PEC11R-4220F-S0024 (24 firm clicks a turn, 20 mm D shaft), Farnell UK | £1.67 + VAT | crisper clicks than a KY-040 |
| dial knob | a solid aluminium knob, 30–40 mm, for a 6 mm shaft: grub-screw fit, or push-fit for the D shaft (e.g. the 38 × 22 mm one on Amazon UK) | £2–£10 | the weight makes it spin smoothly and feel expensive |
| light diffuser | print a 0.6 mm white layer over the 5×5 window, or 3 mm opal acrylic | free–£2 | soft glowing squares instead of dots |

With these, the wall comes to roughly £21–£28 plus postage, mostly depending on the knob. Buying
the screen and LED panel on AliExpress instead of eBay saves about £4.

**Wiring for these** (the map below covers the cheap buttons and the KY-040; swap in these lines):
- each key switch has two pins: signal to its key pin (29, 31, 33, 35), the other to a ground:
  key 1 → 25, key 2 → 30, key 3 → 39, key 4 → **32**;
- the bare encoder: the middle pin of the three (C) → 14, the outer two → 11 and 13 (swap them if
  it turns the wrong way), one push pin → 15, the other push pin → **7**.
Pins 32 and 7 are spare GPIOs that Nudge holds at ground for switches (`NUDGE_GND_PINS=12,4`, on
by default). Pin 1 (3.3 V) is then free: the encoder doesn't need it.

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
 key 2        31 ●● 32
 key 3        33 ●● 34 GND  → mic switch side leg
 key 4        35 ●● 36      → mic switch middle leg
 touch I/O    37 ●● 38
 key 3 ground 39 ●● 40      → LED panel DIN (green)
```

**Screen** (8 wires, its pins are labelled on the back): VCC → 2, GND → 6, CS → 24, RESET → 22,
DC → 18, SDI (MOSI) → 19, SCK → 23, LED → 16. Leave SDO and any T_ pins empty.

**LED panel** (3 wires into its input plug, the end with the arrow pointing *away*): red 5V → 4,
white/black GND → 9, green DIN → 40. Use male-to-female jumpers if the plug is a socket.

**Dial** (KY-040, 5 wires): CLK → 11, DT → 13, SW → 15, + → 1, GND → 14. The + must go to pin 1
(3.3 V), never to 5 V.

**Touch pad** (TTP223, 3 wires): VCC → 17, GND → 20, I/O → 37. It feels a light touch through up to
about 3 mm of plastic, wood or card, so it sits hidden behind the case wall. For a bigger or more
sensitive area, press a patch of kitchen foil or copper tape against its round pad (no soldering).
Leave its small A and B pads unbridged so it works as a normal momentary pad.

**Keys** (4 buttons, 8 wires, no soldering): slide jumpers' female ends onto the button legs.
Use two **diagonally opposite** legs on each button: diagonal legs always connect when pressed,
whichever way round the button sits.
- signal: key 1 → 29, key 2 → 31, key 3 → 33, key 4 → 35;
- ground: key 1 → 25, key 2 → 30, key 3 → 39; key 4's ground goes to the leg right next to key 3's
  ground leg (those two are joined inside the button, so key 4 shares that ground).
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
| Want HDMI after all | `sudo nudge display hdmi`, reboot |

## For the case (sizes to design around)

- Screen module: PCB about 86 × 50 mm, visible area 58 × 43 mm, mounting holes in the corners.
- LED panel: 80 × 80 mm, 10 mm between LEDs. Show a 5 × 5 window over columns 2–6 of the top
  five rows, and a slot over the bottom row for the bar; block the light from rows 6–7.
- Buttons: 12 × 12 mm body, caps about 12 mm square; leave room behind for the jumper ends.
- Dial: 6 mm shaft (about 15 mm long), M7 nut; the board is about 32 × 19 mm.
- Touch pad: 15 × 11 mm module behind a thin (≤ 3 mm) patch of the case.
- Air: a few vents near the Pi; the Pi 3 gets warm running the screen in software.
