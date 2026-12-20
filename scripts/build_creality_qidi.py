#!/usr/bin/env python3
import json

CHECKED = "2026-12-20"

ENDER_PRICE = "https://botland.com.pl/drukarki-3d-creality-ender/23770-drukarka-3d-creality-ender-3-v3-se-6971636403623.html"
ENDER_SPEC = "https://store.creality.com/products/ender-3-v3-se-3d-printer"
ENDER_MORELE = "https://www.morele.net/drukarka-3d-creality-ender-3-v3-se-1001020514-13236845/"

K2_SERIES = "https://www.creality.com/products/k2-series"
K2_STORE = "https://store.creality.com/products/k2-combo-3d-printer"
K2_BOTLAND = "https://botland.com.pl/drukarki-3d-creality-k/27130-drukarka-3d-creality-k2-combo.html"
K2_XKOM = "https://www.x-kom.pl/p/1502208-drukarka-3d-creality-k2-combo.html"
K2_NBC = "https://www.notebookcheck.net/3D-printer-with-multicolor-support-The-Creality-K2-Combo-prints-well-and-is-easy-to-use.1339559.0.html"
K2_GEEKBUY = "https://geekbuying.pl/pl/drukarka-3d/9035-creality-k2-combo-3d-printer-cfs-system-260260260mm-6977726810364.html"

K2P_STORE = "https://store.creality.com/products/k2-pro-combo-3d-printer"
K2P_ALTO = "http://www.al.to/p/1502205-drukarka-3d-creality-k2-pro-combo.html"
K2P_BOTLAND = "https://botland.com.pl/drukarki-3d-creality-k/27132-drukarka-3d-creality-k2-pro-combo-6977726810272.html"
K2P_3DJAKE = "https://www.3djake.pl/drukarki-3d-i-akcesoria-od-creality/k2-pro-combo"

Q2_PROD = "https://qidi3d.com/products/qidi-q2"
Q2_SPECS = "https://us.qidi3d.com/pages/qidi-q2-techspecs"
Q2_BOTLAND = "https://botland.com.pl/drukarki-3d-qidi/29511-pakiet-drukarka-3d-qidi-q2-combo.html"
Q2_3DJAKE = "https://www.3djake.pl/qidi-tech/q2-combo"

P4_PROD = "https://qidi3d.com/products/plus4-3d-printer"
P4_GEEKBUY = "https://geekbuying.pl/pl/drukarka-3d/6365-drukarka-3d-qidi-tech-plus4-kamera-1080p-rozmiar-srebrny-0728683350389.html"
P4_MORELE = "https://www.morele.net/drukarka-3d-qidi-plus-4-600522196/"

GH_K2 = "https://github.com/CrealityOfficial/K2_Series_Klipper"
GH_K2OPEN = "https://github.com/grant0013/K2-OpenKlipper"
GH_K2RE = "https://github.com/grant0013/k2-reverse-engineering"
CREALITY_OS_NEWS = "https://forum.creality.com/t/creality-open-source-3d-printer-firmware-is-here/47218"
HELIX_K2 = "https://helixscreen.org/dev/printers/creality-k2/"
GH_ENDER = "https://github.com/CrealityOfficial/Ender-3V3-SE"
ENDER_FORUM = "https://forum.creality.com/t/ender-3-v3-se-config-settings-to-roll-our-own-firmware-please/6333"
GH_ENDER_KLIPPER = "https://github.com/jpcurti/ender3-v3-se-klipper-with-display"
GH_Q2 = "https://github.com/QIDITECH/QIDI_Q2"
GH_Q2_MAINLINE = "https://github.com/MisterSheikh/Qidi_Q2_Mainline_Klipper"
GH_P4 = "https://github.com/QIDITECH/QIDI_PLUS4"
P4_WIKI_SSH = "https://github.com/qidi-community/Plus4-Wiki/blob/main/content/ssh-access/README.md"
P4_WIKI_SSR = "https://github.com/qidi-community/Plus4-Wiki/tree/main/content/ssr-board"
GH_P4_ISSUE = "https://github.com/QIDITECH/QIDI_PLUS4/issues/21"
SIMPLY_Q2 = "https://simplyprint.io/compatibility/qidi-q2"
QIDI_WIFI = "https://wiki.qidi3d.com/en/Q2/wifi"

R_K2_CFS = "https://reddit.com/r/Creality_k2/comments/1uhdqno/high_hour_maintenance"
R_K2_TUBE = "https://reddit.com/r/Creality_k2/comments/1v0f2mf/well_that_explains_it"
R_K2_JAM = "https://reddit.com/r/Creality_k2/comments/1j7ltjp/cfs_crunching_filament_constantly_jamming"
R_K2_ERR = "https://reddit.com/r/Creality_k2/comments/1w8a84d/creality_k2_combo_fr2836_error_at_my_wits_end"
R_Q2_BOX = "https://www.reddit.com/r/QidiTech3D/comments/1tdcv94/is_the_q2_still_worth_it_now_concerns_about_qidi"
R_Q2_BOXFIX = "https://www.reddit.com/r/QidiTech3D/comments/1pioasq/some_box_issues_seem_to_have_been_addressed_with"
R_Q2_CLOG = "https://www.reddit.com/r/QidiTech3D/comments/1njp4gy/q2_nozzle_clog_help_needed"
R_Q2_BOXLOAD = "https://www.reddit.com/r/QidiTech3D/comments/1tkuj4x/qidi_box_loadunload_failure"
R_Q2_MAINLINE = "https://www.reddit.com/r/QidiTech3D/comments/1reolcb/mainline_klipper_on_qidi_q2"
R_P4_EXP = "https://reddit.com/r/QidiTech3D/comments/1h3bwch/qidi_4_experiences"

data = [
  {
    "model": "Creality Ender-3 V3 SE",
    "brand": "Creality",
    "price_pln": 645,
    "price_url": [ENDER_PRICE],
    "price_checked": CHECKED,
    "shop": "Botland.pl",
    "in_stock_pl": True,
    "specs": {
      "build_mm": [220, 220, 250],
      "kinematics": "bed slinger (Cartesian, dual Z, steel linear shafts on Y)",
      "enclosed": False,
      "max_speed_mm_s": 250,
      "max_accel": 2500,
      "bed_temp_c": 100,
      "nozzle_temp_c": 260,
      "nozzle_mm": 0.4,
      "multicolor": None,
      "camera": False,
      "auto_leveling": True,
      "noise_db": None,
      "weight_kg": 7.34,
      "power_w": 350,
      "connectivity": "microSD card only; no Wi-Fi, no Ethernet",
      "screen": "3.2\" colour LCD with knob (not touch)",
      "chamber_heating": None
    },
    "foss": {
      "score": 2,
      "klipper_or_firmware": "Marlin-based Creality firmware on a GD32F303 MCU (32-bit silent board). Source is published under GPL-3.0 at CrealityOfficial/Ender-3V3-SE but the repo was last pushed in July 2024 and Creality support has told owners the firmware is 'not open source yet' with the display protocol undocumented. No Klipper from the factory, no shell/SSH. Community Klipper ports exist (jpcurti, 0xD34D, bernardokcosta) and flash over SD, but you lose the stock screen and the strain-gauge auto Z-offset unless you patch them back.",
      "cloud_lockin": "None. No network interface at all: slicing is local (Creality Print, Cura, Simplify3D), files go on a microSD card. No account, no cloud, no subscription.",
      "repairability_openness": "High. Open frame, standard Creality parts (0.4 mm nozzles, Sprite hotend, belts, PC/PEI plate) widely stocked in PL; Botland is the official PL distributor with an in-country service. No locked modules, no vendor filament restriction.",
      "notes": "Best FOSS picture is hardware-level, not software-level: you can replace anything, but Creality's published source is stale and flashes break the proprietary display interface. OctoPrint/Klipper users report the screen becomes useless without community patches.",
      "sources": [GH_ENDER, ENDER_FORUM, GH_ENDER_KLIPPER]
    },
    "consensus": {
      "verdict": "Still the budget reference: Tom's Hardware gave it an Editor's Choice ('a beginner's dream'), TechRadar scored it 4.5/5 for reliable performance and zero-fuss auto-levelling, and at 645 zł it is the cheapest credible auto-levelling printer in Poland. But it is a 2023 open-frame bed-slinger: 250 mm/s, no camera, no Wi-Fi, no runout sensor, and it cannot print ABS/ASA properly.",
      "strengths": [
        "CR Touch plus strain-gauge auto Z-offset gives a perfect first layer without paper or screws",
        "Sprite direct-drive extruder handles PLA/PETG/TPU 95A well",
        "About 20 minutes from box to first print; 90% pre-assembled",
        "Cheap, widely available spare parts and huge community documentation",
        "Power-loss recovery and a readable knob screen"
      ],
      "complaints": [
        "No touchscreen, no camera, no Wi-Fi and no filament runout sensor (an optional add-on)",
        "Clogs and occasional levelling/Z-offset errors reported by owners; needs basic maintenance know-how",
        "250 mm/s / 2500 mm/s² is slow next to modern CoreXY machines",
        "Open frame: no chamber, so ABS/ASA warp",
        "PC-coated build plate is a downgrade from PEI (Tom's Hardware)"
      ],
      "rating": 4.9,
      "rating_count": 61,
      "sources": [
        "https://www.tomshardware.com/reviews/creality-ender-3-v3-se",
        "https://www.techradar.com/pro/creality-ender-3-v3-se-3d-printer-review",
        "https://whatprinter.co.uk/reviews/creality-ender-3-v3-se/",
        ENDER_PRICE
      ]
    },
    "maintenance": {
      "level": "low",
      "typical_issues": [
        "Nozzle clogs / heat creep, especially PETG",
        "Bed adhesion and first-layer issues on the PC-coated plate (clean or replace with PEI)",
        "Occasional CR Touch / Z-offset errors requiring a re-probe",
        "Belt tension and Y-axis rod wear over time",
        "Nozzle wear at 260 °C with filled filaments"
      ],
      "consumables": [
        "0.4 mm MK8-style nozzle",
        "PC spring-steel build plate",
        "hotend heater/thermistor and fan",
        "Y/X belts",
        "optional filament runout sensor"
      ],
      "sources": ["https://whatprinter.co.uk/reviews/creality-ender-3-v3-se/", ENDER_PRICE]
    },
    "notes": "645 zł at Botland (in stock) is the lowest verified offer; Morele lists 981.87 zł and is out of stock (marketplace). Price is for the printer only - no camera, no Wi-Fi, no runout sensor. Total cost of ownership stays low: it is the only machine here that needs no chamber, no dryer and no multicolour box."
  },
  {
    "model": "Creality K2 Combo",
    "brand": "Creality",
    "price_pln": 2139,
    "price_url": [K2_BOTLAND, K2_XKOM],
    "price_checked": CHECKED,
    "shop": "Botland.pl",
    "in_stock_pl": False,
    "specs": {
      "build_mm": [260, 260, 260],
      "kinematics": "CoreXY (step-servo motors on X/Y and extruder)",
      "enclosed": True,
      "max_speed_mm_s": 600,
      "max_accel": 20000,
      "bed_temp_c": 100,
      "nozzle_temp_c": 300,
      "nozzle_mm": 0.4,
      "multicolor": "CFS (Creality Filament System): 4 slots included, up to 4 units / 16 colours; no active drying, desiccant only; CFS does not support TPU",
      "camera": True,
      "auto_leveling": True,
      "noise_db": 45,
      "weight_kg": 18.3,
      "power_w": 1350,
      "connectivity": "Wi-Fi 2.4 GHz, USB-A drive, Creality 485 (CFS); no Ethernet",
      "screen": "4\" colour touchscreen",
      "chamber_heating": "none - enclosed chamber only, no active heater (bed heat only)"
    },
    "foss": {
      "score": 3,
      "klipper_or_firmware": "Yes, it runs a fork of Klipper (Creality OS on Tina Linux, Allwinner Cortex-A7). Source is published under GPL-3.0 at CrealityOfficial/K2_Series_Klipper (created Sep 2025, last push Mar 2026), but Creality's own modules ship as compiled .so blobs - prtouch_v3 probe, CFS driver, closed-loop stepper bus - with the C source missing, and the repo lags released firmware; the Creality forum thread calls it an incomplete, half-abandoned 'open source' release. Root is officially supported: Settings > 'Root account information' shows a root SSH password (commonly creality_2024). Community projects: k2-reverse-engineering documents the stack, K2-OpenKlipper (alpha) replaces Creality's stack with mainline Klipper + Mainsail on a K2 Combo; K2 Pro is untested there.",
      "cloud_lockin": "Optional, not required. Creality Cloud and Creality Print are push-button but the printer works offline over LAN/USB with no account and no subscription. Reviewers report cloud binding can be flaky and a 2026 firmware update caused false AI object-detection pauses. Root access is gated behind a 30-second on-screen disclaimer.",
      "repairability_openness": "Good but CFS-bound. Steel nozzle, quick-swap hotend, step-servo XY; Botland is the official PL distributor and runs service with spare parts. The CFS is the wear item: feed modules, 5-way hub, buffer, PTFE tubes and filament-sensor boards are all user-replaceable but consumable.",
      "notes": "This is a 'rootable, partly open' Klipper machine: firmware hacks are possible but must cope with closed binary modules. For full FOSS the K2 Pro/K2 Plus are equally locked; the difference vs QIDI is that Creality's own shared configs still depend on binary blobs.",
      "sources": [GH_K2, GH_K2OPEN, GH_K2RE, CREALITY_OS_NEWS, HELIX_K2]
    },
    "consensus": {
      "verdict": "The value pick of the group: an enclosed 260 mm CoreXY with a 4-slot CFS for ~2139 zł. Notebookcheck (Jul 2026) found reliable multicolour printing, good print quality, easy setup and 'very robust' build, criticising only the missing active chamber heater, the CFS having no active drying, and purge waste. CFS jams and PTFE-tube wear are the recurring owner complaint.",
      "strengths": [
        "Enclosed CoreXY, 600 mm/s / 20 000 mm/s², 300 °C nozzle - for ~2139 zł",
        "4-slot CFS in the box, RFID filament recognition, up to 16 colours",
        "720p AI camera, full-auto levelling, step-servo XY and extruder",
        "Quiet (~45 dB silent mode) and clean-looking multicolour prints",
        "Creality Print + app ecosystem; LAN/offline usable"
      ],
      "complaints": [
        "No active chamber heater - ABS/ASA warping risk rises vs K2 Pro",
        "CFS has no active drying; desiccant only, and TPU is not supported in CFS",
        "CFS builds/mis-feeds: PTFE tubes wear through (Creality suggests replacing them every ~2 months of steady use), 5-way hub and feed gears jam and chew filament",
        "Purge waste on multicolour prints is high",
        "Some owners report hardware wear (extruder, hotends, filament-sensor boards) after ~1500 h and false FR2836 jam errors after firmware updates"
      ],
      "rating": 5.0,
      "rating_count": 5,
      "sources": [K2_NBC, "https://www.cgmagonline.com/review/hardware/creality-k2-combo-3d-printer/", "https://www.lesimprimantes3d.fr/test-creality-k2-combo-cfs-20251011", "https://theprinterreview.com/reviews/creality-k2-combo-review"]
    },
    "maintenance": {
      "level": "medium",
      "typical_issues": [
        "CFS feeding jams / filament chewing at the 5-way hub and feed gears (dirt, grease loss, spring tension)",
        "PTFE guide tubes wear through inside the CFS and along the cable chain",
        "Buffer / filament-sensor failures",
        "Extruder, heating block and hotend wear at high hours (~1500 h reported)",
        "False jam/filament errors after firmware updates; community workaround is rolling back firmware",
        "Chamber heat creep on PLA/PETG with door shut"
      ],
      "consumables": [
        "PTFE tubing kit for CFS + cable chain",
        "CFS feed gears / 5-way hub / buffer",
        "filament-runout sensor board",
        "0.4 mm steel nozzle and hotend assembly",
        "PEI spring-steel plate",
        "humidity desiccant for CFS"
      ],
      "sources": [R_K2_CFS, R_K2_TUBE, R_K2_JAM, R_K2_ERR, K2_NBC]
    },
    "notes": "2139 zł is Botland's backorder price (ships around 15 Jan 2027); x-kom shows the same 2139 zł but is 'temporarily unavailable'. The only verified in-stock offer found was pro3ds.pl at 2690 zł (10 pcs). K2 has NO active chamber heater according to Creality's own K2-series spec table - several Polish shop descriptions wrongly claim one; only K2 Pro / K2 Plus do. At this price it is the cheapest enclosed, multicolour machine in the shortlist."
  },
  {
    "model": "Creality K2 Pro Combo",
    "brand": "Creality",
    "price_pln": 3289,
    "price_url": [K2P_ALTO, K2P_BOTLAND, K2P_3DJAKE],
    "price_checked": CHECKED,
    "shop": "al.to (x-kom group)",
    "in_stock_pl": True,
    "specs": {
      "build_mm": [300, 300, 300],
      "kinematics": "CoreXY (step-servo motors on X/Y and extruder)",
      "enclosed": True,
      "max_speed_mm_s": 600,
      "max_accel": 20000,
      "bed_temp_c": 110,
      "nozzle_temp_c": 300,
      "nozzle_mm": 0.4,
      "multicolor": "CFS: 4 slots included, up to 4 units / 16 colours; RFID-tagged filaments, no active drying",
      "camera": True,
      "auto_leveling": True,
      "noise_db": None,
      "weight_kg": 23.7,
      "power_w": 1300,
      "connectivity": "Wi-Fi 2.4 GHz, RJ45 Ethernet, USB drive, Creality 485 (CFS)",
      "screen": "4\" colour touchscreen",
      "chamber_heating": "active, up to 60 °C"
    },
    "foss": {
      "score": 3,
      "klipper_or_firmware": "Runs Klipper (Creality OS). GPL-3.0 source at CrealityOfficial/K2_Series_Klipper, but again with compiled binary modules for the nozzle probe, CFS and closed-loop stepper bus and a lagging release cadence. Root SSH is officially exposed from the touchscreen (Settings > Root account information); HelixScreen reports K2 Pro confirmed running a custom screen build. K2-OpenKlipper's mainline-Klipper port is developed on the K2/K2 Combo and lists K2 Pro (F012) as untested - the installer refuses it without force.",
      "cloud_lockin": "Optional. Local LAN printing and USB work with no account; Creality Cloud and the phone app are opt-in, no subscription. Firmware and Creality Print are vendor binaries; community notes frequent firmware-driven behaviour changes and occasional cloud-binding flakiness.",
      "repairability_openness": "Good. Steel nozzle, quick-swap hotend, replaceable CFS modules/hub/buffer, dual cameras, easy-access toolhead; Botland keeps PL stock and service. Mainboard and chamber heater access needs panel removal on the enclosed body.",
      "notes": "Same FOSS ceiling as the K2: partially published Klipper with blobs, official root, community-only mainline path that is not validated on the Pro yet.",
      "sources": [GH_K2, GH_K2RE, GH_K2OPEN, HELIX_K2, CREALITY_OS_NEWS]
    },
    "consensus": {
      "verdict": "The polished middle of the K2 line: Tom's Hardware called it 'a polished performer' with a long run of perfect prints, heated chamber and step-servos, only let down by TPU handling and purge waste; PCMag scored it 4.0 ('flawless multi-color prints'); TechRadar scored 28/30 and called it one of the most refined printers on the market. Best all-round machine here if 300 mm³ and 60 °C chamber matter.",
      "strengths": [
        "300 x 300 x 300 mm build volume with active 60 °C chamber - ABS/ASA/PA-CF/PPA-CF-capable",
        "600 mm/s, 20 000 mm/s², 300 °C hotend, 110 °C bed",
        "Dual AI cameras (chamber 720p + nozzle camera for flow calibration and spaghetti detection)",
        "Full-auto levelling, input shaping, auto flow calibration, RFID, 32 GB eMMC",
        "Very high print consistency and reliability in reviews (100+ h test runs)"
      ],
      "complaints": [
        "TPU printing is the weak point - under-extrusion that slicer flow tweaks did not fix (Tom's)",
        "High-flow hotend purges a lot per colour change; multicolour is slow and wasteful",
        "CFS cables are too short, so the CFS must sit on top of the printer; lid access means powering down",
        "CFS cannot dry filament; laggy touchscreen; noisy fans (~46 dB measured by one reviewer)",
        "Chamber takes a long time to reach 60 °C; price is the highest of the K2 range"
      ],
      "rating": 4.92,
      "rating_count": 13,
      "sources": [
        "https://tomshardware.com/3d-printing/creality-k2-pro-combo-review",
        "https://pcmag.com/reviews/creality-k2-pro-combo",
        "https://www.techradar.com/pro/creality-k2-pro-3d-printer-review",
        K2P_3DJAKE
      ]
    },
    "maintenance": {
      "level": "medium",
      "typical_issues": [
        "Same CFS wear as the K2: PTFE tubes, 5-way hub, feed gears and buffer",
        "Filament-sensor board and extruder replacements reported around 600-1500 h",
        "TPU feed problems; purge chute / nozzle wiper clogging",
        "Chamber heater warm-up is slow; chamber fan runs at 35 °C",
        "Firmware regressions causing false jam or detection errors"
      ],
      "consumables": [
        "PTFE tubing for CFS",
        "CFS feed gears / hub / buffer",
        "0.4 mm steel nozzle and hotend",
        "PEI plate",
        "filament-runout sensor board"
      ],
      "sources": [R_K2_CFS, R_K2_TUBE, "https://tomshardware.com/3d-printing/creality-k2-pro-combo-review"]
    },
    "notes": "3289 zł at al.to in stock (ships within days); Botland 3349 zł on backorder; 3DJake 3510 zł in stock. K2 Plus (350 mm, 5579 zł at Botland) is over the 5000 zł cap. Buy this over the K2 Combo only if you need 300 mm³ and hot-chamber materials; for PLA/PETG the K2 Combo saves ~1150 zł."
  },
  {
    "model": "QIDI Q2 Combo",
    "brand": "QIDI Tech",
    "price_pln": 2737,
    "price_url": [Q2_3DJAKE],
    "price_checked": CHECKED,
    "shop": "3DJake.pl",
    "in_stock_pl": False,
    "specs": {
      "build_mm": [270, 270, 256],
      "kinematics": "CoreXY (1.5GT belts, X linear rail, dual independent Z lead screws)",
      "enclosed": True,
      "max_speed_mm_s": 600,
      "max_accel": 20000,
      "bed_temp_c": 120,
      "nozzle_temp_c": 370,
      "nozzle_mm": 0.4,
      "multicolor": "QIDI Box included: 4 slots, expandable to 4 boxes / 16 materials, dries filament to 65 °C while printing, NFC recognition, tangle detection",
      "camera": True,
      "auto_leveling": True,
      "noise_db": None,
      "weight_kg": 18.1,
      "power_w": 350,
      "connectivity": "Wi-Fi 2.4 GHz, Ethernet, USB",
      "screen": "4.3\" colour touchscreen 480x272",
      "chamber_heating": "active PTC (2nd gen), up to 65 °C, with air circulation"
    },
    "foss": {
      "score": 4,
      "klipper_or_firmware": "Klipper, Moonraker and Fluidd as shipped. QIDI publishes QIDITECH/QIDI_Q2 under GPL-3.0 (created Jan 2026) with config/, klipper/klippy, moonraker and fluidd trees, plus per-version firmware packages. SSH is open by default (user mks, password makerbase; QIDI no longer publishes the root password but mks has sudo), so printer.cfg is directly editable; backup before touching. Limit: QIDI does not ship the MCU/firmware source needed to build mainline firmware for the GD32F425, and a community member reimplemented it (MisterSheikh/Qidi_Q2_Mainline_Klipper). QIDI Box source was reportedly pulled from GitHub shortly after release, per a beta tester.",
      "cloud_lockin": "No account needed locally: Fluidd web UI + documented Moonraker API, QIDI Studio connects by IP. The QIDI Link app/cloud is optional (Aliyun in China, AWS elsewhere) and 'LAN Only Mode' disconnects the printer from the cloud entirely. QIDI Studio is a Bambu-Studio-derived slicer; OrcaSlicer and PrusaSlicer are supported.",
      "repairability_openness": "Good. Individual parts are sold down to mainboards and eMMC modules, per-model wiki pages document maintenance, firmware and configs are public, and the hotend is a standard bimetal unit. Weak point is the QIDI Box: >30 screws to reach its PTFE tubes and gear train.",
      "notes": "Best-open firmware of the group alongside the Plus4. Note the firmware security caveat: default SSH passwords (mks/makerbase) should be changed immediately on a networked printer.",
      "sources": [GH_Q2, GH_Q2_MAINLINE, R_Q2_MAINLINE, SIMPLY_Q2, QIDI_WIFI]
    },
    "consensus": {
      "verdict": "Split verdict: the printer is excellent, the Box is the problem. Tom's Hardware (Nov 2025) called the Q2 'a fine printer that performed exceptionally well on high temperature filaments' but 'skip the box' - its QIDI Box jammed repeatedly and ended up as an expensive filament dryer. TechRadar found it ran for months without issues as a single-filament machine. 2026 owners report the revised Q2-specific Box (new riser, single buffer, new runout sensor) is much better but still finicky.",
      "strengths": [
        "370 °C bimetal hardened-steel nozzle and 120 °C bed - PAHT, PA6/11/12, PC, PPS, ABS, ASA",
        "Actively heated 65 °C chamber with multi-sensor control; 3-in-1 G3+HEPA+carbon filtration",
        "Fast, stable CoreXY; 600 mm/s at 20 000 mm/s²",
        "Load-cell nozzle probing gives perfect first layers with zero offset",
        "1080p AI camera, input shaping, power-loss recovery, 32 GB eMMC, MET/IECEE CB safety certification",
        "Quiet-ish high-temp workhorse; QIDI Box doubles as a 65 °C dryer"
      ],
      "complaints": [
        "QIDI Box unreliable: filament-path friction, tight 90° bend into the extruder, jams on load/unload (QDE_004_008) - Tom's Hardware could not complete multicolour prints",
        "Touchscreen physically interferes with the door; loud clatter when the Box loads/cuts",
        "Needs a printed riser to route the PTFE tube (QIDI itself supplies files)",
        "Heat creep / clogging when printing PLA or PETG with the lid closed",
        "Stock touchscreen filament list can disagree with the slicer, blocking prints",
        "Slow, wasteful purges; 2-3 minute colour changes"
      ],
      "rating": 4.9,
      "rating_count": 10,
      "sources": [
        "https://www.tomshardware.com/3d-printing/qidi-q2-combo-review",
        "https://www.techradar.com/pro/qidi-q2-3d-printer-review",
        R_Q2_BOX, R_Q2_BOXFIX, Q2_3DJAKE
      ]
    },
    "maintenance": {
      "level": "medium",
      "typical_issues": [
        "QIDI Box load/unload failures from PTFE kinks, hub debris or wrong tube length",
        "Box gear-train jams; access needs ~30 screws",
        "Nozzle clogs / heat creep on PLA-PETG with the chamber closed (lid shut, chamber hot)",
        "Broken nozzle after a blob; bimetal nozzle is a wear part",
        "Filament wrapping/tangle false triggers from the Box sensor",
        "Dirty nozzle wiper / purge chute causing layer shifts"
      ],
      "consumables": [
        "0.4 mm bimetal nozzle (0.2/0.6/0.8 optional)",
        "PTFE tubes for QIDI Box and hub",
        "QIDI Box feed gears / hub",
        "silicone nozzle wiper",
        "PEI dual-sided plate",
        "hotend fan and heater"
      ],
      "sources": [R_Q2_BOX, R_Q2_BOXLOAD, R_Q2_CLOG, "https://www.tomshardware.com/3d-printing/qidi-q2-combo-review", R_Q2_BOXFIX]
    },
    "notes": "Stock is nearly gone in PL (Dec 2026): Morele 2879 zł, e-media 2879 zł, Neonet 2749 zł and Botland 3138 zł are all out of stock or discontinued; Komputronik 2799 zł is unavailable. The cheapest verifiable listing is 3DJake 2737 zł on pre-order (restock 9 Feb). QIDI's current successor is the Q2C Combo (same 270x270x256 but no chamber heater) at 2299 zł at Komputronik, and Botland now lists Q2C / Q2 / Plus 5 / Max 4 instead. If you buy a Q2 Combo, confirm it ships with the revised Q2-specific Box (riser, single buffer tube, new runout sensor) and not the early 2025 unit Tom's Hardware tested."
  },
  {
    "model": "QIDI Plus4",
    "brand": "QIDI Tech",
    "price_pln": 2839,
    "price_url": [P4_MORELE],
    "price_checked": CHECKED,
    "shop": "Morele.net (marketplace, seller iKable)",
    "in_stock_pl": True,
    "specs": {
      "build_mm": [305, 305, 280],
      "kinematics": "CoreXY (9 mm belts, dual independent Z lead screws, 10 mm linear shafts)",
      "enclosed": True,
      "max_speed_mm_s": 600,
      "max_accel": 20000,
      "bed_temp_c": 120,
      "nozzle_temp_c": 370,
      "nozzle_mm": 0.4,
      "multicolor": "QIDI Box optional (4 slots, up to 16 colours) - not included at this price; Plus4 Combo bundles it",
      "camera": True,
      "auto_leveling": True,
      "noise_db": None,
      "weight_kg": 27.0,
      "power_w": 450,
      "connectivity": "Wi-Fi 2.4 GHz, Ethernet, USB",
      "screen": "5\" colour touchscreen 800x480",
      "chamber_heating": "active PTC, up to 65 °C (400 W heater)"
    },
    "foss": {
      "score": 4,
      "klipper_or_firmware": "Klipper-based with QIDI's fork. QIDITECH/QIDI_PLUS4 is published under AGPL-3.0 and actively maintained (last push Dec 2026), with per-version firmware branches and Klipper/Moonraker/Fluidd editions. SSH works out of the box (mks/makerbase), configs at /home/mks/printer_data/config, so printer.cfg and Moonraker API are yours. qidi-community/Plus4-Wiki documents mods, calipers, probes and even an SSR replacement. Caveat: it is not pure upstream Klipper - QIDI adds plugins, and the firmware repo does not hand you every MCU-side source needed for a true mainline build (community has done it anyway).",
      "cloud_lockin": "Local-first. Fluidd + Moonraker, QIDI Studio by IP, OrcaSlicer/PrusaSlicer supported; QIDI Link app/cloud optional, and LAN-only mode cuts the cloud. Default SSH password is weak (mks/makerbase) and should be changed.",
      "repairability_openness": "Very good for a Chinese CoreXY: hotend cover comes off, a dedicated hatch exposes the filament path, fans/heaters/PSU are serviceable, QIDI sells spares, and the community wiki covers the common failures. The early SSR board was a warranty replacement item.",
      "notes": "Same openness class as the Q2, but the Plus4 repo is the most actively maintained of all five models (AGPL, updates through Dec 2026). The chamber-heater control is the one area where firmware, not hardware, is still being tuned.",
      "sources": [GH_P4, P4_WIKI_SSH, GH_P4_ISSUE, "https://github.com/qidi-community/Plus4-Wiki"]
    },
    "consensus": {
      "verdict": "Best capability per złotych in this group. PCMag gave it 4.0 and an Editors' Choice for spacious volume, active chamber heating and a versatile high-temp extruder; Tom's Hardware: 'bigger is better' - excellent quality for ABS/PC/Nylon, held back by filament loading and clogs on material changes; Polish test (techManiaK/mobimaniak) 9.5/10. Buy it for engineering filaments and 305 mm parts, not for PLA convenience.",
      "strengths": [
        "305 x 305 x 280 mm build volume - largest here",
        "Active 65 °C chamber (400 W) plus 370 °C hotend and 120 °C bed - ABS, ASA, PA, PC, CF/GF composites",
        "Thick 6 mm aluminium bed, 9 mm belts, input shaping - low VFA per testers",
        "Klipper + Fluidd, SSH, mainline mods - the most hackable machine in the shortlist",
        "Easy maintenance (hotend cover, filament-path hatch), good spares and QIDI support",
        "Quiet at speed when the chamber fan is not screaming"
      ],
      "complaints": [
        "Early units (before Dec 2024) shipped an under-rated SSR for the 400 W chamber heater that could overheat/melt on 110 V - fire-risk warning, warranty replacement offered",
        "Chamber heater fan is a high-failure part; heater airflow design has been iterated several times via firmware",
        "Z-offset/leveling can fail or drag on the PEI sheet at high bed temperatures (ABS/ASA) - community workarounds only",
        "Heat creep/clogging with PLA/PETG in a closed chamber; lid should be off",
        "Filament loading needs a firm push; clogs when switching between TPU, PC-CF and PLA (Tom's)",
        "Laggy touchscreen UI, manual re-mesh after every plate swap, plastic panels and self-tapping screws",
        "27 kg and 505 x 487 x 550 mm - needs real bench space; QIDI Box multicolour still the weak add-on"
      ],
      "rating": 4.8,
      "rating_count": 20,
      "sources": [
        "https://tomshardware.com/3d-printing/qidi-plus4-review",
        "https://www.pcmag.com/reviews/qidi-plus-4",
        "https://www.mobimaniak.pl/396527/qidi-plus-4-test/",
        "https://www.3djake.pl/qidi-tech/plus4",
        P4_MORELE
      ]
    },
    "maintenance": {
      "level": "medium",
      "typical_issues": [
        "SSR board overheating on pre-Dec-2024 units (110-120 V) - verify the revision before long chamber-heated prints",
        "Chamber heater fan rumbling then failing; firmware duty-cycle (PWM) tuning changed several times",
        "Z-offset / first-layer failures at bed temps >=90 °C",
        "Clogs and heat creep when switching material families or printing PLA hot",
        "VFA / loose lower print-head bearing mount (early units, documented user fix)",
        "Self-tapping screws stripping in the print-head shell after repeated opening"
      ],
      "consumables": [
        "bimetal/ceramic-heatbreak 0.4 mm nozzle (0.2/0.6/0.8 optional)",
        "chamber heater SSR board (early units) and chamber heater fan",
        "hotend cooling fan",
        "PTFE tubes and filament cutter blade",
        "PEI plate",
        "belts"
      ],
      "sources": [P4_WIKI_SSR, R_P4_EXP, "https://savingshook.com/products/qidi-plus4-problems-and-costs.html", "https://www.mobimaniak.pl/396527/qidi-plus-4-test/"]
    },
    "notes": "2839.99 zł at Morele (marketplace seller iKable, in stock); Media Expert lists 2899 zł; Botland no longer carries it (Plus 5 replacement 3390 zł, Plus 5 Combo 3999 zł). This is the standalone printer, not a Combo. End-of-life model: QIDI has replaced it with Plus 5, so firmware and part support will taper. If buying, insist on a unit built after Dec 2024 (new SSR), firmware >=1.6.0, and check the Z-offset behaviour at 90 °C+ bed temperature in the first week."
  }
]

out = "/home/hermes/projects/3d-printer-report/data/research/creality_qidi.json"
with open(out, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print("wrote", out, len(data), "objects")
print(json.dumps(data, ensure_ascii=False)[:400])
