# Nudge OS — the ND-1 wall device

Raspberry Pi OS Lite (64-bit), stripped down to one job: the Nudge hub and the wall screen.
There's no desktop. The Pi boots straight into the screen, full-screen, in about 25 seconds.

| | Pi 3 B/B+ (1 GB) | Pi 4 (2 GB+) — recommended |
|---|---|---|
| Wall screen, keys, lights, apps syncing | ✓ | ✓ |
| School reader (headless Chromium every 30–60 min) | ✓ slower (about 40 s per run, uses swap) | ✓ (about 10 s) |
| Assistant (cloud models) | ✓ | ✓ |
| On-device speech-to-text + smart search | ✓ (a 10 s note takes ~5 s) | ✓ (~2 s) |

A Pi 3 manages this for a few reasons:

- The school reader only runs on a schedule. It runs at low CPU and disk priority, skips a run
  when there's less than 280 MB free, and waits until a focus session ends unless its data is
  over 3 hours old.
- The wall's browser switches itself to low-memory mode on 1 GB boards. On a Pi 4 or 5 it uses
  the GPU instead.
- Compressed RAM swap (zram) absorbs memory spikes, and /tmp lives in RAM to spare the SD card.
- The on-device models (speech-to-text ~60 MB, search ~80 MB) load only when they're used and
  unload after 10 quiet minutes. The Gemini and Composio libraries only load if their keys are set.

If the screen ever stutters, a Pi 4 fixes it.

## Install: pick one

### A. Raspberry Pi Imager + installer (easiest)

1. **Raspberry Pi Imager** → *Raspberry Pi OS Lite (64-bit)*. Under **Edit settings**:
   - hostname `nudge`
   - a username and password
   - your Wi-Fi
   - under Services, turn on SSH
2. Boot the Pi, then from your PC: `ssh you@nudge.local`
3. Get `nudge-pi.tar.gz` (GitHub → Actions → latest *build* run → **nudge-pi** artifact, or a Release),
   copy it over and install:
   ```sh
   scp nudge-pi.tar.gz you@nudge.local:
   ssh you@nudge.local
   tar xzf nudge-pi.tar.gz && cd nudge-pi && sudo ./install.sh
   sudo reboot
   ```
   This also downloads the on-device models (speech-to-text and search, ~70 MB); add
   `--no-models` to skip them. Add `--screen 1024x600` only if the screen stays black.

### B. Flash the ready-made image

GitHub → Actions → *build* → **Run workflow** with *Pi OS image* ticked. After about an hour you
get **nudge-os-image**. Flash it with Imager (*Use custom*). Before first boot, open the SD card's
boot partition on your PC and fill in `nudge.txt`:

```
wifi_country = GB
wifi_ssid = YourWifi
wifi_password = …
ssh_pubkey = ssh-ed25519 AAAA…   # optional — switches password login off
tailscale_authkey = tskey-…      # optional — joins your tailnet by itself
```

It's applied once at boot, then wiped. The SSH user is `admin`. Its password is the
`NUDGE_ADMIN_PASS` repo secret (or use the key).

## After installing

```sh
# The assistant: either press "connect openrouter" on the setup page (nothing to paste), or
sudo nudge key openrouter   # paste your OpenRouter key → the assistant switches on
sudo nudge key gemini       # optional: Gemini key → talk to the wall (Gemini Live)
sudo nudge key composio     # optional: Composio key → connected apps (sign in from the app's setup page)
sudo nudge pair owner       # pairing code for your phone / PC (the wall's Pair screen shows one too)
sudo nudge pair parent      # …for a parent's phone
nudge status                # what's running + addresses
nudge logs hub              # live logs (hub | kiosk | gpio)
sudo nudge update nudge-pi.tar.gz   # new version, keeps all data
sudo nudge backup           # database + secrets → one private file
sudo nudge import nudge-setup.json  # timetable, homework plan, birthdays, staff
sudo nudge calendar term.pdf        # read a term's school calendar
```

**Tailscale** is how your phone and PC reach the Pi away from home. The installer asks you to log
in once. For the `https://nudge.<tailnet>.ts.net:8787` address (needed for the mic in phone
browsers), turn on **HTTPS Certificates** in the Tailscale admin console under DNS. The Pi fetches
and renews its certificate by itself.

## What's running

| service | user | what |
|---|---|---|
| `nudge-hub` | `nudge` (no login) | API, rules, database, school reader, assistant: `:8787`, plus loopback-only `:8788`, and built tools on their own origin `:8790` |
| `nudge-kiosk` | `kiosk` (no login) | `cage` + Chromium full-screen on `http://127.0.0.1:8788/screen/` |
| `nudge-gpio` | `nudge` | keys, dial, touch pad, switches, LEDs, NFC, voice → hub over loopback |
| `nudge-cert.timer` | root | weekly Tailscale HTTPS certificate renewal |
| `nudge-firstboot` | root | applies `nudge.txt` |

Layout:

- `/opt/nudge`: the software. Owned by root, read-only to the services.
- `/var/lib/nudge`: data, only readable by the hub. It holds the database, the encrypted school
  cookies and the key.
- `/etc/nudge/hub.env`: settings and the API key, readable by root only.

### Security, in short

- **Firewall:** everything in is blocked except the hub and SSH, and only from Tailscale or the
  home network.
- **The hub itself** turns away any address that isn't loopback, Tailscale or a private LAN. Every
  request needs a paired device token. Pairing codes are single-use, last 10 minutes and are
  rate-limited.
- **Hardware control** (keys, NFC, LEDs) is only accepted from the Pi itself.
- **Services** run as users that can't log in, under systemd sandboxing: read-only system, no
  home dirs, no privilege escalation.
- **Maintenance:** security updates install nightly and the Pi reboots at 03:30 if one needs it.
  SSH never accepts root. Password login switches off as soon as an SSH key is installed.
- **The school reader** only ever *reads*. It can't click, send, delete or post a form. Only
  Microsoft addresses are allowed, and anything that looks like a write is blocked at the network
  level. See [`../docs/security.md`](../docs/security.md).

## Screen

The default is the cheap build's **2.8" or 3.2" ILI9341 SPI screen** (320×240) on jumper wires:
the UI is designed at exactly 320×240, so it's pixel for pixel. The installer sets it up; to
change it later:

```sh
sudo nudge display spi            # the SPI screen (add: flip, rgb, invert, slow)
sudo nudge display hdmi           # any HDMI screen (UI scales up, widening for wide screens)
sudo reboot
```

On the SPI screen the kernel's `panel-mipi-dbi` driver draws it (the start-up commands are written
to `/lib/firmware/panel.bin` by `gpio/make_panel.py`), the GPU's KMS driver is switched off, and
the kiosk draws in software. For HDMI with the wrong size: `sudo ./install.sh --update --screen 1024x600`.

## Wiring (BCM numbers, header pins in brackets)

The step-by-step build with the parts list is in [`../docs/build-the-wall.md`](../docs/build-the-wall.md).

```
 dial + ─── 3V3  (1) (2)  5V ─── screen VCC
                 (3) (4)  5V ─── LED panel +5V
                 (5) (6)  GND ── screen GND
                 (7) (8)
       LED GND ─ GND  (9) (10)
 dial CLK ─ GPIO17 (11) (12)
 dial DT ── GPIO27 (13) (14) GND ── dial GND
 dial SW ── GPIO22 (15) (16) GPIO23 ── screen LED (backlight)
 touch VCC ─ 3V3 (17) (18) GPIO24 ── screen DC
 screen SDI GPIO10 (19) (20) GND ── touch GND
                 (21) (22) GPIO25 ── screen RESET
 screen SCK GPIO11 (23) (24) GPIO8 ─── screen CS
 key 1 GND ─ GND (25) (26)
                 …
 key 1 ─── GPIO5  (29) (30) GND ── key 2 GND
 key 2 ─── GPIO6  (31) (32)
 key 3 ─── GPIO13 (33) (34) GND ─── mic switch (side leg)
 key 4 ─── GPIO19 (35) (36) GPIO16 ─ mic switch (middle leg)
 touch I/O GPIO26 (37) (38)
 key 3+4 GND ─ GND (39) (40) GPIO21 ─ LED panel DIN
```

| part | pins | notes |
|---|---|---|
| SPI screen (ILI9341) | VCC 5V, GND, CS GPIO8, RESET 25, DC 24, SDI GPIO10, SCK GPIO11, LED 23 | SDO and the touch pins stay unconnected |
| 4 keys | GPIO 5, 6, 13, 19 → GND (25, 30, 39) | internal pull-ups; diagonal legs; key 4 shares key 3's ground through the button |
| rotary encoder (KY-040) | CLK 17, DT 27, SW 22, + 3V3, GND | + must be 3.3 V, never 5 V |
| touch pad (TTP223) | I/O 26, VCC 3V3, GND | active high |
| mic switch | middle leg GPIO16, a side leg → GND | on = towards the GND side. `NUDGE_MIC_SWITCH=0` if there isn't one |
| power switch (optional) | GPIO20 → GND | set `NUDGE_POWER_SWITCH=1`; open = night mode |
| WS2812 lights | DIN GPIO21 (PCM), 5V, GND | an 8×8 panel: the 5×5 in its top rows, the bar along the bottom (`NUDGE_LED_LAYOUT=panel8`, `NUDGE_LED_ROTATE`). Or a 5×5 board + bar strip: `chain` |
| dial LED (optional) | GPIO12 → 220 Ω → LED → GND | software PWM |
| upgrade: mechanical keys | each switch: signal pin to its key GPIO, other pin to GND 25 / 30 / 39 / **32** | GPIO12 (pin 32) and GPIO4 (pin 7) are held low as extra grounds (`NUDGE_GND_PINS=12,4`, default); the dial LED is then off |
| upgrade: bare encoder (Bourns PEC11R) | A → 17, B → 27, C → GND (14), switch → 22 and pin 7 | no 3.3 V needed. See docs/build-the-wall.md, "Make it feel good" |
| NFC (optional) | USB reader that types tag IDs | set `NUDGE_NFC_DEVICE` in `/etc/nudge/gpio.env` |
| mic | any USB mic | only needed for voice |
| speaker (optional) | the 3.5 mm jack, or USB | spoken replies |

Test the hardware without the hub: `sudo nudge selftest` (a light runs along the top row of the
5×5 first, then the bar fills; it also reports which controls it found).

Every part is optional. Anything missing is simply skipped.

## Building the image yourself

This needs Linux with Docker, and takes about an hour:

```sh
npm ci && npm run bundle:pi
NUDGE_ADMIN_PASS='something-long' pi-os/pi-gen/build-image.sh   # → pi-os/deploy/nudge-os-*.img.xz
```
