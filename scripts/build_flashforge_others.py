#!/usr/bin/env python3
"""Build data/research2/flashforge_others.json from verified research (20 Dec 2026)."""
import json, os

BOT = "https://botland.com.pl/drukarki-3d-"
ME = "https://www.mediaexpert.pl/komputery-i-tablety/drukarki-i-urzadzenia-biurowe/drukarki-3d/"
XK = "https://www.x-kom.pl/p/"

def spec(build, kin, enc, spd, acc, bed, noz, multi, cam, noise, wt, pwr, conn, scr, ch):
    return {
        "build_mm": build, "kinematics": kin, "enclosed": enc,
        "max_speed_mm_s": spd, "max_accel": acc, "bed_temp_c": bed,
        "nozzle_temp_c": noz, "nozzle_mm": 0.4, "multicolor": multi,
        "camera": cam, "auto_leveling": True, "noise_db": noise,
        "weight_kg": wt, "power_w": pwr, "connectivity": conn,
        "screen": scr, "chamber_heating": ch,
    }

data = []

# ---------------------------------------------------------------- Adventurer 5M
data.append({
 "model": "Flashforge Adventurer 5M",
 "brand": "Flashforge",
 "price_pln": 1199,
 "price_url": [BOT + "flashforge/23994-drukarka-3d-flashforge-adventurer-5m-6937120305590.html"],
 "price_checked": "2026-12-20",
 "shop": "Botland.pl",
 "in_stock_pl": True,
 "specs": spec([220,220,220], "CoreXY", False, 600, 20000, 100, 280, None, False, 55, 13.8, 350,
   "Wi-Fi 2.4 GHz, Ethernet, USB-A; FlashPrint/Orca-Flashforge/OrcaSlicer; LAN and USB printing without an account",
   "4.3-inch colour touchscreen", None),
 "foss": {
  "score": 3,
  "klipper_or_firmware": "Stock firmware is Klipper-based and FlashForge publishes the AD5M_Series_Klipper tree (GPL-3.0) for Adventurer 5M/5M Pro, including klippy, MCU firmware and printer configs; the display application and cloud services stay closed. Community mods (Z-Mod, Forge-X, xblax's Klipper mod) add Moonraker, Mainsail/Fluidd, KAMP, SSH/root and OrcaSlicer agent support.",
  "cloud_lockin": "Cloud is optional: LAN (Wi-Fi/Ethernet) and USB printing work without an account, though the FlashForge app is the easiest remote path. FlashPrint is proprietary; Orca-Flashforge is AGPL-3.0.",
  "repairability_openness": "Good: open-frame CoreXY with quick-swap all-in-one nozzles, standard PEI plate, fans and belts, and a documented community mod ecosystem. Spare nozzles are proprietary assemblies, so per-nozzle cost is higher than a bare MK8 tip.",
  "notes": "The 5M is the most open FlashForge generation: official Klipper source plus three active community firmware projects. FlashForge updates firmware and slicer in lockstep; mismatched versions can make the printer disappear from the network.",
  "sources": [
   "https://github.com/FlashForge/AD5M_Series_Klipper",
   "https://github.com/ghzserg/zmod",
   "https://github.com/DrA1ex/ff5m",
   "https://github.com/xblax/flashforge_ad5m_klipper_mod",
   "https://flashforge.com/products/adventurer-5m-3d-printer"
  ]
 },
 "consensus": {
  "verdict": "The cheapest credible CoreXY in Poland: a rigid all-metal 220 mm cube with load-cell auto leveling and a 600 mm/s headline for 1,199 zl. Reviewers consistently put the hardware above its price but describe out-of-box print quality as midrange, and the 600 mm/s figure is maximum travel rather than sustained printing. No camera, no enclosure and no multicolor.",
  "strengths": [
   "CoreXY gantry with linear rails and direct drive for the price of a slow bed-slinger",
   "Auto bed leveling via load cells; roughly 15 minutes from box to first print",
   "Quick-detach 0.4 mm nozzle; 280 C hotend and 100 C bed handle PLA/PETG/ABS with a draft shield",
   "20,000 mm/s^2 acceleration and 600 mm/s travel; about 31-52 minutes for a Benchy depending on profile",
   "GPL Klipper source and active community mods (Z-Mod, Forge-X) unlock Fluidd/Mainsail"
  ],
  "complaints": [
   "600 mm/s is a travel spec; real printing runs closer to 300 mm/s",
   "Out-of-box print quality is midrange: seams, stringing and bridging need profile tuning",
   "Open frame: no enclosure, so ABS/ASA warp; no camera or chamber light",
   "Noise around 50-55 dB at working speed, mostly fans",
   "Proprietary all-in-one nozzle assembly; brass nozzle wears quickly with PLA-CF/PETG-CF",
   "Clogs on long prints and TPU feed issues are recurring owner reports",
   "Firmware and slicer updates must match or LAN connectivity breaks"
  ],
  "rating": 4.86,
  "rating_count": 7,
  "sources": [
   "https://printer-hub.com/posts/flashforge-ad5m-review",
   "https://3dprintpicks.co.uk/flashforge-adventurer-5m-review",
   "https://beginnerlayer.com/comparisons/flashforge-adventurer-5m-review",
   "https://botland.com.pl/drukarki-3d-flashforge/23994-drukarka-3d-flashforge-adventurer-5m-6937120305590.html"
  ]
 },
 "maintenance": {
  "level": "medium",
  "typical_issues": [
   "Nozzle clogs / heat creep on long PLA and PETG prints",
   "First-layer adhesion fussiness on the PEI sheet; glue stick or Z-offset tweak",
   "TPU under-extrusion or jams at the extruder",
   "Nozzle wear when printing carbon-filled filament (brass tips)",
   "Firmware/slicer version mismatch breaking LAN discovery after updates",
   "Belt tension and Z lead-screw lubrication"
  ],
  "consumables": [
   "0.4 mm quick-swap nozzle assembly (0.6 mm for TPU/CF)",
   "PEI spring-steel build plate",
   "hotend heater/thermistor and part-cooling fan",
   "PTFE tube, filament runout sensor",
   "X/Y belts, Z grease"
  ],
  "sources": [
   "https://printer-hub.com/posts/flashforge-ad5m-review",
   "https://reddit.com/r/FlashForge/comments/1wffu6o/adventurer_5m_keeps_clogging",
   "https://reddit.com/r/FlashForge/comments/1r44r5b/adventurer_5m_clog_inside_the_nozzle",
   "https://botland.com.pl/drukarki-3d-flashforge/23994-drukarka-3d-flashforge-adventurer-5m-6937120305590.html"
  ]
 },
 "notes": "1,199 zl at Botland (in stock). Price is printer only: no enclosure, camera, light or multicolor. For +300 zl the AD5X adds four-color IFS; for +350 zl the 5M Pro adds a passive enclosure, HEPA/carbon filtration and a camera. The 5M Pro is listed at 2,499.99 zl at Media Expert, so Botland is the price reference for Flashforge in PL."
})

# ---------------------------------------------------------------- AD5X
data.append({
 "model": "Flashforge AD5X",
 "brand": "Flashforge",
 "price_pln": 1499,
 "price_url": [BOT + "flashforge/27051-drukarka-3d-flashforge-ad5x-6937120321088.html"],
 "price_checked": "2026-12-20",
 "shop": "Botland.pl",
 "in_stock_pl": True,
 "specs": spec([220,220,220], "CoreXY", False, 600, 20000, 110, 300,
   "IFS (Intelligent Filament System): 4-color printing from a side-mounted feeder box through a 4-in-1 connector to a single nozzle; no external AMS-style tower", False, 72, 11.4, 650,
   "Wi-Fi, Ethernet, USB-A; IFS is driven by FlashForge's proprietary serial protocol; Orca-Flashforge is the only stock slicer with full slot control",
   "4.3-inch colour touchscreen", None),
 "foss": {
  "score": 3,
  "klipper_or_firmware": "Klipper-based FlashForge firmware. The official AD5M_Series_Klipper GPL repository covers the 5M/5M Pro, not the IFS. The IFS runs on its own STM32 over a proprietary binary protocol, so vanilla OrcaSlicer cannot select slots. Z-Mod (Apache-2.0) supports AD5X and exposes limited IFS control plus Fluidd/Mainsail and SSH.",
  "cloud_lockin": "Cloud optional; LAN and USB printing work offline. Multicolor workflow is still tied to Orca-FlashForge and FlashForge profiles, and firmware updates have broken older slicer versions.",
  "repairability_openness": "Mixed: nozzles, PEI plate and fans are standard, but the IFS 4-in-1 hub, cutter and sensors are proprietary and are the main failure point. Community projects (Z-Mod, IFS splitter/jacker) exist but are reverse-engineered.",
  "notes": "Best FOSS route is Z-Mod; it preserves the stock UI while adding Mainsail/Fluidd. Without it, colour management is locked to FlashForge's slicer. The IFS protocol is undocumented and no official AD5X source tree exists.",
  "sources": [
   "https://github.com/ghzserg/zmod",
   "https://github.com/FlashForge/AD5M_Series_Klipper",
   "https://printer-hub.com/posts/flashforge-ad5x-known-issues",
   "https://github.com/ninjamida/ifs-jacker"
  ]
 },
 "consensus": {
  "verdict": "The cheapest way to get built-in four-color printing on a CoreXY in Poland. Tom's Hardware's verdict is 'a good printer with a bad slicer': hardware and print quality are strong for the price, but Orca-FlashForge is buggy, hides purge consumption and crashes. It is an open-frame, single-nozzle machine, so purge waste and 72 dB noise are the price of entry.",
  "strengths": [
   "4-color IFS built in at 1,499 zl, undercutting every other multicolor CoreXY here",
   "300 C hotend and 110 C bed; 600 mm/s travel / 20,000 mm/s^2 with quick-swap 0.4 mm nozzle",
   "Compact 220 mm cube with spools mounted at the side rather than in a separate tower",
   "Easy loading and good print quality; power-loss recovery and filament runout sensing",
   "Klipper base with Z-Mod support for Fluidd/Mainsail"
  ],
  "complaints": [
   "Orca-FlashForge is buggy: crashes, does not sync filament types/colors to the prepare tab, hides purge waste",
   "IFS jams at the 4-in-1 connector (errors E0100-E0113); cutter can leave angled tips",
   "Purge waste is heavy: one test used 154 g of filament for a 44 g model; TPU purge bug purged ~1.75 kg for a 150 g print",
   "No camera, no light and no enclosure; both sold as add-ons",
   "Loud open-frame operation: about 72 dB average, 80 dB peaks",
   "600 mm/s is travel; sustained printing is about 300 mm/s",
   "Firmware v3.0 broke older slicer connectivity and wiped calibration data for some owners"
  ],
  "rating": 5.0,
  "rating_count": 2,
  "sources": [
   "https://www.tomshardware.com/3d-printing/flashforge-ad5x-review",
   "https://3dprintgearlab.com/guides/flashforge-ad5x-review",
   "https://3dprint.com/316928/flashforge-ad5x-review-multicolor-tpu-3d-printing-made-simple/",
   "https://printer-hub.com/posts/flashforge-ad5x-known-issues",
   "https://botland.com.pl/drukarki-3d-flashforge/27051-drukarka-3d-flashforge-ad5x-6937120321088.html"
  ]
 },
 "maintenance": {
  "level": "medium-high",
  "typical_issues": [
   "IFS filament jams in the 4-in-1 PTFE connector (E0100-E0113); trim tips flat and clear residue",
   "IFS cutter leaves angled or mushroomed tips that jam on the next load",
   "Massive purge waste on multicolor jobs, worst on TPU",
   "Nozzle clogs and heat creep on long prints",
   "Firmware/slicer version mismatch after updates; calibration data can be wiped",
   "Touchscreen requires firm pressure; laggy UI reported",
   "Spool holders and guide tubes kink or pinch, raising feed resistance"
  ],
  "consumables": [
   "0.4 mm quick-swap nozzle (0.25/0.6/0.8 optional)",
   "IFS 4-in-1 hub, cutter blade and feeder gears",
   "PTFE guide tubes",
   "PEI spring-steel plate",
   "part-cooling fan, filament runout sensor"
  ],
  "sources": [
   "https://printer-hub.com/posts/flashforge-ad5x-known-issues",
   "https://3dprinttechindex.com/guide-flashforge-ad5x-ifs-feeding-errors-e0100-e0103-e0108-e0109",
   "https://www.tomshardware.com/3d-printing/flashforge-ad5x-review",
   "https://www.forgeprint.cloud/guides/printers/flashforge-ad5x"
  ]
 },
 "notes": "1,499 zl at Botland (in stock) is the lowest PL offer found; the AD5X Combo with IFS is the standard retail configuration. Tom's Hardware calls the hardware good and the slicer flawed - budget filament for purge and consider Z-Mod. No enclosure or camera in the box; a DIY enclosure is an extra purchase."
})

# ---------------------------------------------------------------- Adventurer 5M Pro
data.append({
 "model": "Flashforge Adventurer 5M Pro",
 "brand": "Flashforge",
 "price_pln": 1549,
 "price_url": [BOT + "flashforge/23995-drukarka-3d-flashforge-adventurer-5m-pro-6937120305606.html"],
 "price_checked": "2026-12-20",
 "shop": "Botland.pl",
 "in_stock_pl": True,
 "specs": spec([220,220,220], "CoreXY", True, 600, 20000, 110, 280, None, True, 50, 18.7, 350,
   "Wi-Fi, Ethernet, USB-A; LAN/USB printing without cloud; camera stream local",
   "4.3-inch colour touchscreen",
   "none (passive enclosed chamber; internal circulation with replaceable HEPA + activated-carbon filter)"),
 "foss": {
  "score": 3,
  "klipper_or_firmware": "Same Klipper-based platform as the 5M; FlashForge publishes AD5M_Series_Klipper (GPL-3.0) covering 5M and 5M Pro. The enclosure's camera, lighting and filter controls are handled by closed userspace code. Z-Mod, Forge-X and xblax's Klipper mod support the Pro and add Moonraker, Mainsail/Fluidd and SSH.",
  "cloud_lockin": "Cloud optional; LAN and USB work. FlashForge app is convenient but not required. Camera and firmware updates go through FlashForge's own stack.",
  "repairability_openness": "Good: quick-swap nozzle, standard belts/fans, replaceable HEPA/carbon filter and PEI plate; community mods cover the firmware. All-in-one nozzle assemblies are proprietary and pricier than bare nozzles.",
  "notes": "Enclosure and filtration do not reduce firmware openness - the Pro is as moddable as the 5M. Tom's Hardware's complaints were software (single profile per nozzle, low-res camera) and auto-level consistency, not hardware locks.",
  "sources": [
   "https://github.com/FlashForge/AD5M_Series_Klipper",
   "https://github.com/ghzserg/zmod",
   "https://github.com/DrA1ex/ff5m",
   "https://www.tomshardware.com/reviews/flashforge-adventurer-5m-pro-3d-printer"
  ]
 },
 "consensus": {
  "verdict": "A 5M with a lid: same fast 220 mm CoreXY, now passively enclosed with HEPA/carbon filtration, a camera and a 50 dB quiet mode for 350 zl more. Tom's Hardware liked the hardware (fast, direct-drive, enclosed, filtered) but found the software and profiles undercooked and auto-leveling unreliable across attempts. At 1,549 zl it is the cheapest enclosed CoreXY in this set.",
  "strengths": [
   "Fully enclosed 220 mm cube with HEPA + activated-carbon filtration for ABS/ASA/PLA-CF",
   "Quiet: 50 dB low-noise mode, 55 dB standard",
   "CoreXY, direct drive, 600 mm/s / 20,000 mm/s^2, 280 C hotend, 110 C bed",
   "Built-in camera and LED lighting; quick-swap nozzle",
   "Same open Klipper base and community mod support as the 5M"
  ],
  "complaints": [
   "Camera is only 640x480",
   "FlashPrint 5 ships a single profile per nozzle; documentation unclear",
   "Auto bed leveling failed on repeated attempts in Tom's Hardware testing",
   "TPU jammed in the extruder during testing",
   "Still a single-colour, single-nozzle machine",
   "No active chamber heater; chamber is passive",
   "1,549 zl at Botland is a strong PL price but Media Expert lists it at 2,499.99 zl"
  ],
  "rating": 4.92,
  "rating_count": 12,
  "sources": [
   "https://www.tomshardware.com/reviews/flashforge-adventurer-5m-pro-3d-printer",
   "https://3dprint.com/312375/flashforge-adventurer-5m-pro-review-a-compact-powerhouse-for-3d-printing/",
   "https://www.makersempire.com/review-of-the-2024-flashforge-adventurer-5m-pro-3d-printer-a-true-leap-forward/",
   "https://botland.com.pl/drukarki-3d-flashforge/23995-drukarka-3d-flashforge-adventurer-5m-pro-6937120305606.html"
  ]
 },
 "maintenance": {
  "level": "medium",
  "typical_issues": [
   "Nozzle clogs / heat creep; TPU jams in the extruder",
   "Auto-leveling failures requiring a re-probe or manual Z-offset",
   "First-layer adhesion on the PEI sheet",
   "HEPA/carbon filter loading with ABS/ASA - replace as prescribed",
   "Camera ribbon/connection faults and firmware update regressions",
   "Nozzle wear with carbon-filled filaments"
  ],
  "consumables": [
   "0.4 mm quick-swap nozzle assembly (0.6 mm optional)",
   "HEPA + activated-carbon filter cartridge",
   "PEI spring-steel build plate",
   "part-cooling fan, hotend heater/thermistor",
   "PTFE tube, filament runout sensor"
  ],
  "sources": [
   "https://www.tomshardware.com/reviews/flashforge-adventurer-5m-pro-3d-printer",
   "https://www.3dprinterworld.com/flashforge-adventurer-5m-pro-review/",
   "https://printer-hub.com/posts/flashforge-ad5m-review",
   "https://botland.com.pl/drukarki-3d-flashforge/23995-drukarka-3d-flashforge-adventurer-5m-pro-6937120305606.html"
  ]
 },
 "notes": "1,549 zl at Botland (in stock) - the cheapest enclosed CoreXY in the 12-model set and 350 zl above the open 5M. No chamber heater (passive only) and no multicolor. Tom's Hardware's issues were software-level; check current profiles before judging."
})

# ---------------------------------------------------------------- Creator 5
data.append({
 "model": "Flashforge Creator 5",
 "brand": "Flashforge",
 "price_pln": 2440,
 "price_url": [BOT + "flashforge/29172-drukarka-3d-flashforge-creator-5.html"],
 "price_checked": "2026-12-20",
 "shop": "Botland.pl",
 "in_stock_pl": True,
 "specs": spec([256,256,256], "CoreXY with 4 independent FlashSwap toolheads (toolchanger)", False, 300, 30000, 120, 320,
   "4 independent direct-drive toolheads, one filament each; manual loading, no RFID, no AMS/dryer; small prime tower only", True, 65, 14.0, 700,
   "Wi-Fi 2.4/5 GHz, USB-A; local LAN mode; no Ethernet",
   "4-inch colour touchscreen (800x480)",
   None),
 "foss": {
  "score": 3,
  "klipper_or_firmware": "Stock firmware is FlashForge's closed Flash Studio platform (older Klipper 0.12-era tree underneath); FlashForge does not publish a Creator 5 source repository. Community firmware replaces it: Reforge (Klipper4FlashForge) installs real Klipper + Moonraker + Mainsail + HelixScreen from a USB stick, and Z-Mod adds Fluidd/Mainsail on top of stock. SSH as root is available via Reforge.",
  "cloud_lockin": "Cloud optional; USB and local LAN printing work, Orca-Flashforge/OrcaSlicer profiles are provided. Remote monitoring via Flash Maker app requires the vendor cloud.",
  "repairability_openness": "Mixed: four identical modular toolheads are user-swappable and nozzles are replaceable, but the toolchanger electronics, firmware and calibration are proprietary. Reforge voids warranty and is community-maintained.",
  "notes": "Openness is community-driven rather than vendor-driven: no official GPL firmware for Creator 5, but a full Klipper replacement exists and has been run on real Creator 5/Pro hardware. The IFS/AMS-style colour box is absent by design (four tools).",
  "sources": [
   "https://github.com/Klipper4FlashForge/firmware",
   "https://github.com/ghzserg/zmod",
   "https://github.com/FlashForge-C5-Modding-Group/OpenCreator",
   "https://printer-hub.com/posts/flashforge-creator-5-review"
  ]
 },
 "consensus": {
  "verdict": "A genuine four-toolhead changer for the price of a mid-range single-nozzle printer. Reviewers praise the capability - four direct-drive tools, short swaps, multicolor TPU, far less waste than purge systems - but call it 'capability, not polish': open frame, 65 dB, manual loading, no RFID/dryer, locked firmware and a buggy toolbar. It is a specialist machine, not a set-and-forget one.",
  "strengths": [
   "True toolchanger: four independent direct-drive toolheads, ~4-7 second swaps, every nozzle reaches the whole bed",
   "Much less waste than single-nozzle purge systems (small prime tower only); multicolor TPU and dedicated support material possible",
   "256 mm cube, 320 C hotend, 120 C bed, 30,000 mm/s^2, 32 mm^3/s flow",
   "720p camera, power-loss recovery, filament runout and tangle detection, auto head-offset calibration",
   "Orca-based slicer (Orca-Flashforge) and OrcaSlicer support"
  ],
  "complaints": [
   "Open frame: ABS/ASA warp; no enclosure and no official upgrade path to Pro",
   "65 dB at working speed",
   "Manual filament loading, no RFID, no AMS-style auto switcher, no official filament dryer",
   "Nozzle changes need screws and disassembly; no automatic nozzle cleaning",
   "Purges into the build chamber and leaves scrap inside the chassis (no waste chute)",
   "Camera billed Full HD but exported timelapses are 640x480",
   "Firmware is locked down and the software ecosystem lags Bambu; ~40 minute initial calibration"
  ],
  "rating": None,
  "rating_count": None,
  "sources": [
   "https://printer-hub.com/posts/flashforge-creator-5-review",
   "https://printer-hub.com/posts/flashforge-creator-5-pro-review",
   "https://flashforge.com/products/flashforge-creator-5-pro",
   "https://botland.com.pl/drukarki-3d-flashforge/29172-drukarka-3d-flashforge-creator-5.html"
  ]
 },
 "maintenance": {
  "level": "medium",
  "typical_issues": [
   "Phantom clog errors on individual tools; reloading filament often clears them",
   "TPU feed failures and 'state error after extruder release'",
   "Nozzle offsets drift between tools; rerun auto calibration after service",
   "Nozzle swaps require screws/disassembly; heater and thermistor wires are cabled, not pogo-pinned",
   "Prime tower waste and plastic scrap accumulating inside the open chassis",
   "65 dB noise and fan wear",
   "Manual filament loading means no tangle detection upstream of the toolhead"
  ],
  "consumables": [
   "0.4 mm FlashSwap nozzles (0.25/0.6/0.8 optional)",
   "PEI spring-steel plate",
   "toolhead heater/thermistor and cooling fan",
   "PTFE/guide tubes, nozzle wipers",
   "X/Y belts; lead-screw grease"
  ],
  "sources": [
   "https://reddit.com/r/FlashForge/comments/1vcp8yi/creator_5_pro_phantom_clogs",
   "https://reddit.com/r/FlashForge/comments/1vi7j92/toolhead_disassembly_for_creator_5",
   "https://printer-hub.com/posts/flashforge-creator-5-review",
   "https://printer-hub.com/posts/flashforge-creator-5-pro-review"
  ]
 },
 "notes": "2,440 zl at Botland (in stock). This is the open-frame four-toolhead machine; for 959 zl more the Creator 5 Pro adds the enclosure, 65 C active chamber heater, H13 HEPA + carbon filtration and 55 dB noise. No multicolor purge box - the four tools are the colour system. Budget for a filament dryer; there is no official one."
})

# ---------------------------------------------------------------- Creator 5 Pro
data.append({
 "model": "Flashforge Creator 5 Pro",
 "brand": "Flashforge",
 "price_pln": 3399,
 "price_url": [BOT + "flashforge/29171-drukarka-3d-flashforge-creator-5-pro.html"],
 "price_checked": "2026-12-20",
 "shop": "Botland.pl",
 "in_stock_pl": True,
 "specs": spec([256,256,256], "CoreXY with 4 independent FlashSwap toolheads (toolchanger)", True, 300, 30000, 120, 320,
   "4 independent direct-drive toolheads, one filament each; manual loading, no RFID, no AMS/dryer; small prime tower only", True, 55, 18.0, 850,
   "Wi-Fi 2.4/5 GHz, USB-A; local LAN mode; no Ethernet",
   "4-inch colour touchscreen (800x480)",
   "active, up to 65 C; H13 HEPA + activated-carbon filtration, managed intake/recirculation/exhaust"),
 "foss": {
  "score": 3,
  "klipper_or_firmware": "Closed Flash Studio firmware, no official source repo (FlashForge publishes only AD5M Klipper and Orca-Flashforge). Reforge (Klipper4FlashForge) installs mainline Klipper + Moonraker + Mainsail + HelixScreen, with chamber-heater support validated on the Pro; Z-Mod also supports Creator 5 Pro and adds Fluidd/Mainsail on stock.",
  "cloud_lockin": "Cloud optional; USB and LAN printing work offline, Orca-Flashforge/OrcaSlicer supported. Flash Maker remote access uses vendor cloud.",
  "repairability_openness": "Improving: four identical FlashSwap heads, replaceable nozzles/heater/sensors, HEPA/carbon cartridges and chamber heater are serviceable; but firmware and toolchanger calibration remain proprietary, and Reforge voids warranty.",
  "notes": "No official GPL firmware, yet the community has replaced the whole stack on real hardware. The heated chamber is now correctly driven by Reforge. If a buyer wants vanilla Klipper with support, this is not it; if they want an escape hatch, one exists.",
  "sources": [
   "https://github.com/Klipper4FlashForge/firmware",
   "https://github.com/ghzserg/zmod",
   "https://github.com/FlashForge-C5-Modding-Group/creator-5-pro-firmware-archive",
   "https://printer-hub.com/posts/flashforge-creator-5-pro-review"
  ]
 },
 "consensus": {
  "verdict": "The Creator 5 with the missing half: enclosed, actively heated to 65 C, HEPA/carbon filtered and 10 dB quieter. Notebookcheck calls it a very good printer, especially for complex multi-color or multi-material work, with top-tier print quality; the remaining complaints are workflow (four filaments max, manual loading, long prep, purge into the chamber, no dryer) rather than print results. The 65 C chamber is the reason to pay the 959 zl premium over the open Creator 5.",
  "strengths": [
   "Four-toolchanger with 65 C active chamber: ABS/ASA/PA-CF/PET-CF/PPA-CF print flat",
   "Excellent print quality across multi-material and fine-detail work; ~22 s full tool-change cycle with prime tower",
   "Enclosed with H13 HEPA + activated carbon and managed airflow; 55 dB quiet mode",
   "256 mm cube, 320 C, 120 C bed, 30,000 mm/s^2, 720p camera, power-loss recovery",
   "Much lower waste than single-nozzle purge systems; dedicated support material possible"
  ],
  "complaints": [
   "Maximum four filaments - no way to add a fifth without a second machine",
   "Manual filament loading; no RFID; no official filament dryer",
   "Long preparation: ~40-50 minutes initial calibration and chamber heat-up to 65 C",
   "High material loss during priming at default settings; purges into the build chamber",
   "No automatic nozzle cleaning; nozzle changes are manual",
   "Expensive relative to US price ($949 list, $749 sale); 3,399 zl in PL",
   "Glass door/window is plastic on some batches; tight lid tolerances"
  ],
  "rating": 5.0,
  "rating_count": 5,
  "sources": [
   "https://www.notebookcheck.net/Four-print-heads-less-waste-Creator-5-Pro-tested.1364964.0.html",
   "https://howtogeek.com/flashforge-creator-5-pro-review",
   "https://printer-hub.com/posts/flashforge-creator-5-pro-review",
   "https://botland.com.pl/drukarki-3d-flashforge/29171-drukarka-3d-flashforge-creator-5-pro.html"
  ]
 },
 "maintenance": {
  "level": "medium",
  "typical_issues": [
   "Recurring clog errors on individual tools (especially tool 4), often phantom; reload or park temperature fixes",
   "Nozzle standby temperature too low for late-start colours, causing clogs on long multi-material prints",
   "Chamber heat + PETG: heat creep/clogs unless the lid is vented (owners report >56 C cabinet)",
   "Nozzle offset drift and long recalibration after toolhead service",
   "Purge waste and plastic scrap inside the chamber",
   "HEPA/carbon filter and chamber heater/fan wear",
   "Toolhead cover and PTFE wear; manual nozzle changes"
  ],
  "consumables": [
   "0.4 mm FlashSwap nozzles (0.25/0.6/0.8 optional)",
   "H13 HEPA + activated-carbon filter",
   "PEI spring-steel plate",
   "toolhead heater/thermistor, cooling fans, chamber PTC heater/fan",
   "PTFE tubes, nozzle wipers, belts"
  ],
  "sources": [
   "https://reddit.com/r/FlashForge/comments/1vk7ixw/creator_5_pro_tool_4_keeps_clogging",
   "https://reddit.com/r/FlashForge/comments/1wqtxtn/creator_5_pro_nozzle_standby_temp_and_clogging",
   "https://www.notebookcheck.net/Four-print-heads-less-waste-Creator-5-Pro-tested.1364964.0.html",
   "https://printer-hub.com/posts/flashforge-creator-5-pro-review"
  ]
 },
 "notes": "3,399 zl at Botland (in stock); US list is $949 (~1,200 USD less than the PL price gap suggests). This is the only Flashforge here with an active heated chamber. No filament dryer and only four tools; for ABS/ASA/PA-CF work it is the machine in this set, for PLA/PETG the open Creator 5 saves 959 zl."
})

# ---------------------------------------------------------------- Neptune 4 Plus
data.append({
 "model": "Elegoo Neptune 4 Plus",
 "brand": "Elegoo",
 "price_pln": 1220,
 "price_url": [BOT + "elegoo-neptune/25513-drukarka-3d-elegoo-neptune-4-plus-6976021763580.html"],
 "price_checked": "2026-12-20",
 "shop": "Botland.pl",
 "in_stock_pl": True,
 "specs": spec([320,320,385], "Bed slinger (Cartesian, dual Z lead screws, dual Y rails)", False, 500, 12000, 100, 300, None, False, 48, 14.4, 400,
   "Wi-Fi 2.4 GHz, Ethernet RJ45, USB-A; Klipper/Moonraker with Fluidd web UI; LAN printing without cloud",
   "4.3-inch colour capacitive touchscreen", None),
 "foss": {
  "score": 4,
  "klipper_or_firmware": "Ships with Elegoo's Klipper fork on an ARM board, with Moonraker and Fluidd reachable at the printer's IP; root/SSH access is available. Elegoo publishes elegooofficial/Neptune4 (Klipper source plus Type-C Plus/Max system images, Dec 2025). OpenNept4une (GPL-3.0, ~690 stars) replaces the Elegoo stack with current Klipper + Mainsail/Fluidd and easy MCU flashing.",
  "cloud_lockin": "No cloud requirement: LAN web UI, USB and Wi-Fi printing all work offline; ElegooSlicer is an OrcaSlicer fork and Orca/Cura profiles exist. Elegoo's cloud/app is optional.",
  "repairability_openness": "Good: 400 W PSU, standard aluminium extrusion frame, replaceable hotend/nozzle and PEI plate; OpenNept4une community is active. Caveats: nozzles are custom length for Plus/Max, POM wheels wear, and firmware packages for Plus vs Max are not interchangeable (wrong flash bricks the board).",
  "notes": "One of the most open machines in this set: full Klipper, web UI and an official source repo. The shipped config has been reported to cap acceleration at 3,000 mm/s^2 despite the 12,000 rating, so check printer.cfg.",
  "sources": [
   "https://github.com/elegooofficial/Neptune4",
   "https://github.com/OpenNeptune3D/OpenNept4une",
   "https://printer-hub.com/posts/elegoo-neptune-klipper-guide",
   "https://printstock.io/printers/elegoo-neptune-4-plus"
  ]
 },
 "consensus": {
  "verdict": "Tom's Hardware and PCMag both gave it an Editor's Choice: a 320 mm bed-slinger with Klipper, input shaping, a 300 C hotend and 500 mm/s for around 1,220 zl. It is the cheapest credible large-format Klipper printer, but it is a moving-bed design with loud fans, custom-length nozzles, a chafing bed harness and firmware pitfalls. Buy it for volume and tinkering, not for set-and-forget.",
  "strengths": [
   "320 x 320 x 385 mm for ~1,220 zl; much cheaper per litre than any CoreXY here",
   "Klipper with input shaping, pressure advance and a 121-point mesh; Fluidd over LAN",
   "300 C direct-drive hotend, 100 C bed, 400 W PSU heats fast",
   "OpenNept4une + official Klipper source make it genuinely hackable",
   "Good print quality on large PLA/PETG parts; cheap spare parts"
  ],
  "complaints": [
   "Loud: rated 48 dB but owners measure ~58-70 dB with the auxiliary fan",
   "500 mm/s is optimistic on a large moving bed; shipped config caps acceleration at 3,000 mm/s^2",
   "Custom-length nozzles: generic V6/MK8 tips do not fit",
   "Bed mesh and first-layer variation; re-mesh at temperature",
   "Two hardware revisions (ribbon vs Type-C) with incompatible firmware; wrong package bricks the board",
   "Bed harness chafes the rear panel (official fix: new bed assembly)",
   "POM wheels wear in ~5 months; sensorless homing can grind or false-trigger",
   "No enclosure, camera or multicolor"
  ],
  "rating": 4.25,
  "rating_count": 8,
  "sources": [
   "https://printstock.io/printers/elegoo-neptune-4-plus",
   "https://www.tomshardware.com/3d-printing/elegoo-neptune-4-plus-3d-printer-review",
   "https://sfmth.github.io/3d_printing_info/printers/elegoo-neptune-4-plus.html",
   "https://botland.com.pl/drukarki-3d-elegoo-neptune/25513-drukarka-3d-elegoo-neptune-4-plus-6976021763580.html"
  ]
 },
 "maintenance": {
  "level": "medium",
  "typical_issues": [
   "Bed harness wears through insulation at the rear panel; lockups and one smoke report - check routing",
   "Bed mesh variation and first-layer drift; re-run mesh hot and set Z-offset per sheet",
   "Nozzle clogs and heat creep; custom-length nozzles only",
   "POM wheels and eccentrics wear; play appears on the hot bed",
   "Sensorless homing faults/grinding with loose belts",
   "Runout sensor false triggers (poor soldering on the cable)",
   "PSU fan runs constantly and is loud",
   "Flashing Plus firmware onto a Max (or wrong revision) bricks the board"
  ],
  "consumables": [
   "Neptune 4 Plus/Max custom-length 0.4 mm nozzle",
   "PEI spring-steel plate",
   "POM V-slot wheels, eccentric nuts",
   "X/Y belts, belt tensioner",
   "PSU fan, part-cooling fan, hotend heater/thermistor",
   "filament runout sensor"
  ],
  "sources": [
   "https://printstock.io/printers/elegoo-neptune-4-plus",
   "https://reddit.com/r/ElegooNeptune4/comments/1kuo0w8/neptune_4_plus_bed_mesh_problem",
   "https://www.tomshardware.com/3d-printing/elegoo-neptune-4-plus-3d-printer-review",
   "https://github.com/OpenNeptune3D/OpenNept4une"
  ]
 },
 "notes": "1,220 zl at Botland (in stock) - the cheapest large-format printer in the whole 12-model set. Print volume 39.4 L. No camera, enclosure or multicolor; budget for a firm table (moving bed), a nozzle kit and quiet-mode tuning. If ABS/ASA matters, this is the wrong machine."
})

# ---------------------------------------------------------------- Neptune 4 Max
data.append({
 "model": "Elegoo Neptune 4 Max",
 "brand": "Elegoo",
 "price_pln": 1699,
 "price_url": [BOT + "elegoo-neptune/25512-drukarka-3d-elegoo-neptune-4-max-6976021763597.html"],
 "price_checked": "2026-12-20",
 "shop": "Botland.pl",
 "in_stock_pl": True,
 "specs": spec([420,420,480], "Bed slinger (Cartesian, dual Z lead screws, dual Y rails)", False, 500, 8000, 80, 300, None, False, 55, 18.1, 500,
   "Wi-Fi 2.4 GHz, Ethernet RJ45, USB-A; Klipper/Moonraker with Fluidd web UI; LAN printing without cloud",
   "4.3-inch colour capacitive touchscreen", None),
 "foss": {
  "score": 4,
  "klipper_or_firmware": "Elegoo Klipper fork with Moonraker/Fluidd and SSH/root; elegooofficial/Neptune4 publishes Klipper source and Type-C Plus/Max images. OpenNept4une (GPL-3.0) supports the Max and replaces the Elegoo stack with current Klipper. Firmware is model-specific: Plus and Max packages must not be mixed.",
  "cloud_lockin": "No cloud requirement; LAN UI, USB and Wi-Fi work offline. ElegooSlicer/Orca/Cura profiles available; Elegoo app optional.",
  "repairability_openness": "Good: 500 W PSU, extruded frame, replaceable hotend/PEI, active community. Consumables are cheap except custom-length nozzles; POM wheels, belt tensioners and the runout sensor are known wear points.",
  "notes": "As open as the Plus, but the larger moving mass limits useful acceleration (8,000 mm/s^2 rated) and the 80 C bed is the hard material limit. OpenNept4une works; wrong firmware package can brick it.",
  "sources": [
   "https://github.com/elegooofficial/Neptune4",
   "https://github.com/OpenNeptune3D/OpenNept4une",
   "https://printstock.io/printers/elegoo-neptune-4-max"
  ]
 },
 "consensus": {
  "verdict": "The cheapest way to get a 420 mm square, 480 mm-tall build volume. Reviewers call it huge and affordable but quirky: Tom's Hardware criticised buggy Klipper firmware, difficult leveling and loud fans; TechRadar noted the Z-offset needs setting each run and material support is limited. The 430 mm bed is heavy, slow to heat and rarely perfectly flat, and the 80-85 C bed ceiling makes ABS/ASA marginal.",
  "strengths": [
   "420 x 420 x 480 mm (79 L) for ~1,699 zl - unmatched volume per zloty",
   "Klipper, input shaping, 121-point mesh; 300 C hotend, 500 W PSU",
   "OpenNept4une/SSH and official Klipper source; cheap spares",
   "Wi-Fi/LAN printing and power-loss recovery",
   "Good large PLA/PETG results once the bed is dialled in"
  ],
  "complaints": [
   "Uses only two middle bed screws - centre cannot be leveled; springs drift",
   "Bed warps and takes ~13 minutes to reach 85 C; leveling a cold bed is unreliable",
   "80-85 C bed limit makes ABS/ASA tear off; enclosure needed",
   "Heavy moving bed limits speed and causes wobble on tall prints",
   "Klipper firmware reported buggy; Z-offset often needs setting each run",
   "Loud fans (measured ~52-57 dB) and loud sensorless homing",
   "Custom-length nozzles; runout sensor wears through; belt tensioners crack",
   "Needs a very deep, rigid table (750 mm clearance)"
  ],
  "rating": 4.90,
  "rating_count": 10,
  "sources": [
   "https://printstock.io/printers/elegoo-neptune-4-max",
   "https://www.tomshardware.com/3d-printing/elegoo-neptune-4-max-3d-printer-review",
   "https://sfmth.github.io/3d_printing_info/printers/elegoo-neptune-4-max.html",
   "https://botland.com.pl/drukarki-3d-elegoo-neptune/25512-drukarka-3d-elegoo-neptune-4-max-6976021763597.html"
  ]
 },
 "maintenance": {
  "level": "medium-high",
  "typical_issues": [
   "Bed flatness/center-leveling; two middle screws and drifting springs",
   "Long heat-up (~13 min to 85 C) and slow thermal soak before leveling",
   "80-85 C bed ceiling: ABS/ASA adhesion failures",
   "Wrong firmware package bricks the board (Plus vs Max)",
   "Cracked belt tensioners and over-tight belts causing layer shifts/Y driver heat",
   "Runout sensor brass guide sawed through by angled filament",
   "POM wheel wear, loud sensorless homing, PSU fan noise",
   "Nozzle clogs; custom-length nozzles required"
  ],
  "consumables": [
   "Neptune 4 Max custom-length 0.4 mm nozzle",
   "PEI spring-steel plate",
   "POM V-slot wheels, eccentrics",
   "belts, belt tensioners",
   "runout sensor, PSU fan, hotend heater/thermistor"
  ],
  "sources": [
   "https://printstock.io/printers/elegoo-neptune-4-max",
   "https://www.tomshardware.com/3d-printing/elegoo-neptune-4-max-3d-printer-review",
   "https://sfmth.github.io/3d_printing_info/printers/elegoo-neptune-4-max.html",
   "https://botland.com.pl/drukarki-3d-elegoo-neptune/25512-drukarka-3d-elegoo-neptune-4-max-6976021763597.html"
  ]
 },
 "notes": "1,699 zl at Botland (in stock). 84.7 L of build volume. Bed listed at 80 C by Elegoo/Botland; reviewers cite 85 C. No enclosure, camera or multicolor. For ABS/ASA at this size, the Kobra S1 Max (heated chamber) is the alternative, at nearly twice the price."
})

# ---------------------------------------------------------------- Centauri 2 Combo
data.append({
 "model": "Elegoo Centauri 2 Combo",
 "brand": "Elegoo",
 "price_pln": 1299,
 "price_url": [
  ME + "drukarka-3d-elegoo-centauri-2-combo",
  BOT + "elegoo-centauri/30030-drukarka-3d-elegoo-centauri-2-combo-6932704931745.html"
 ],
 "price_checked": "2026-12-20",
 "shop": "Media Expert",
 "in_stock_pl": True,
 "specs": spec([256,256,256], "CoreXY (die-cast aluminium frame)", False, 500, 20000, 110, 350,
   "CANVAS 4-color system included: 4 spool holders on top, RFID recognition, auto-refill, tangle detection; TPU needs the printed adapter and CANVAS disconnected", False, None, 15.5, 1100,
   "Wi-Fi, USB-A; no Ethernet; LAN-only mode with access code; no local web UI on stock firmware",
   "5-inch colour capacitive touchscreen", None),
 "foss": {
  "score": 3,
  "klipper_or_firmware": "Elegoo OS on an Allwinner R528 (Klipper-derived, closed application layer). Centauri 2 runs its own firmware branch (early builds labelled 'lite' 01.03.02.xx), not interchangeable with Centauri Carbon 2. Elegoo's official GPL project (elegooofficial/CentauriCarbon2) covers CC2 hardware; OpenCentauri COSMOS now supports the full Centauri 2 range with Klipper/Kalico, and community projects add SSH/LAN coexistence.",
  "cloud_lockin": "Cloud optional: LAN-only mode and USB printing work, but stock firmware has no local web UI and the slicer/LAN discovery is finicky; ELEGOO Matrix app is the easy path.",
  "repairability_openness": "Moderate: open frame, standard hardened nozzle/PEI, 121-point leveling; but the camera, LED, filter, exhaust and aux fan are paid upgrades requiring firmware registration, and the firmware branch is signed with no rollback. CANVAS feeder parts are proprietary.",
  "notes": "The open-source path is COSMOS, not the stock UI. Centauri 2's 'lite' firmware is separate from CC2 - do not cross-flash. Cameras and filters are hardware the base machine does not ship with, not disabled features.",
  "sources": [
   "https://github.com/OpenCentauri/cosmos",
   "https://github.com/elegooofficial/CentauriCarbon2",
   "https://printer-hub.com/posts/elegoo-centauri-2-known-issues",
   "https://www.tomsguide.com/computing/3d-printers/elegoo-centauri-2-combo-review"
  ]
 },
 "consensus": {
  "verdict": "Tom's Guide's verdict: a lot of printer for the money - easy setup, solid print quality, 4-color CANVAS and a 350 C hardened nozzle for under 1,300 zl - with one major caveat, 'you might miss the enclosure'. It is the open-frame, no-camera, no-filter version of the CC2 platform; Tom's Hardware calls it a stripped-down CC2. Buy it for cheap multicolor PLA/PETG, not for ABS/ASA.",
  "strengths": [
   "4-color CANVAS included at 1,299 zl - the cheapest multicolor CoreXY here",
   "256 mm cube, CoreXY, 500 mm/s, 20,000 mm/s^2, 350 C hardened nozzle, 110 C bed",
   "121-point auto leveling, auto Z-offset, vibration compensation, pressure advance",
   "Easy setup and well-defined color changes; 5-inch touchscreen; RFID auto-recognition",
   "Quiet stepper drivers; 1,100 W PSU; 15.5 kg"
  ],
  "complaints": [
   "No enclosure: 'the one major downside' (Tom's Guide); ABS/ASA/PC not recommended",
   "No camera, LED lighting, air filter, exhaust grille or chamber thermistor - all paid upgrades",
   "TPU only via printed adapter and with CANVAS disconnected",
   "CANVAS false-clog loops and filament-load errors reported",
   "Model-specific 'lite' firmware branch; camera/filter upgrades need manual registration",
   "No local web UI; slicer LAN discovery is unreliable; no true offline mode",
   "Spool holders pop off more easily than CC2; no drying",
   "Purge waste on multi-color prints; single shared nozzle"
  ],
  "rating": None,
  "rating_count": None,
  "sources": [
   "https://www.tomsguide.com/computing/3d-printers/elegoo-centauri-2-combo-review",
   "https://www.tomshardware.com/3d-printing/elegoo-centauri-2-combo-review",
   "https://buildnreview.com/en/review/elegoo-centauri-2",
   "https://printer-hub.com/posts/elegoo-centauri-2-known-issues",
   "https://www.mediaexpert.pl/komputery-i-tablety/drukarki-i-urzadzenia-biurowe/drukarki-3d/drukarka-3d-elegoo-centauri-2-combo"
  ]
 },
 "maintenance": {
  "level": "medium",
  "typical_issues": [
   "CANVAS filament jams/false clogs; check 4-in-1 hub, PTFE tips and cutter",
   "Firmware branch confusion: Centauri 2 packages differ from CC2; no rollback",
   "Camera/filter/exhaust upgrades not detected until manually ticked in Settings > Upgrade",
   "Spool holders pop off; RFID needed for auto-detect on third-party spools",
   "Nozzle clogs; TPU requires adapter and CANVAS unplugged",
   "PSU/fan noise; spool holders exposed to humidity",
   "Bed mesh/first-layer variation; re-run 121-point mesh hot"
  ],
  "consumables": [
   "0.4 mm hardened-steel nozzle (brass body, hardened tip)",
   "PEI spring-steel plate (dual-sided)",
   "CANVAS feeder gears, PTFE tubes, cutter",
   "nozzle wiper, part-cooling fan",
   "optional camera/LED/filter/exhaust kit"
  ],
  "sources": [
   "https://printer-hub.com/posts/elegoo-centauri-2-known-issues",
   "https://www.tomsguide.com/computing/3d-printers/elegoo-centauri-2-combo-review",
   "https://buildnreview.com/en/review/elegoo-centauri-2"
  ]
 },
 "notes": "1,299 zl at Media Expert (in stock, delivery next day) - an 80 zl promo; Botland lists the same Combo at 1,590 zl on backorder. This is the open-frame Centauri 2 with CANVAS, not the enclosed Centauri Carbon 2 Combo (1,599 zl at Media Expert, already in the main dataset). No camera, filter or enclosure; Elegoo sells those as an upgrade kit."
})

# ---------------------------------------------------------------- Centauri Carbon 2
data.append({
 "model": "Elegoo Centauri Carbon 2",
 "brand": "Elegoo",
 "price_pln": 1399,
 "price_url": [
  XK + "1583238-drukarka-3d-elegoo-centauri-carbon-2.html",
  BOT + "elegoo-centauri/29598-drukarka-3d-elegoo-centauri-carbon-2-6932704931721.html"
 ],
 "price_checked": "2026-12-20",
 "shop": "x-kom",
 "in_stock_pl": True,
 "specs": spec([256,256,256], "CoreXY (die-cast aluminium frame)", True, 500, 20000, 110, 350,
   "None standard; CANVAS 4-color unit sold separately for CC2/Centauri 2", True, 45, 17.5, 1100,
   "Wi-Fi, USB-A; no Ethernet; LAN mode with access code; no local web UI on stock firmware",
   "5-inch colour capacitive touchscreen",
   "none (passive enclosed chamber with auto-controlled exhaust grille, glass door, HEPA + activated-carbon filter)"),
 "foss": {
  "score": 3,
  "klipper_or_firmware": "Elegoo OS (Klipper-derived, closed application layer) on an Allwinner R528. Elegoo publishes elegooofficial/CentauriCarbon2 under GPL-3.0 (application + MCU source, Mar 2026), but shipping firmware 02.00.02.00 removed SSH and blocks downgrades. Community firmware (Neme77/centauri-carbon-2-community, GPL-3.0, ~190 stars) restores SSH/root, LAN/WAN coexistence and object exclusion.",
  "cloud_lockin": "Cloud optional; local LAN mode with access code works with ElegooSlicer and community web UIs, and Tom's Hardware notes no cloud access is required. Stock machine has no local web interface (unlike CC1's Fluidd).",
  "repairability_openness": "Mechanically serviceable (hotend, wiper, PTFE, CANVAS modules, filters) and Elegoo publishes detailed error-code wiki pages; but electronics are signed/locked and the official repo has open build questions. A camera-service bug (port 8080 stops) and a 24 V toolhead USB-C design flaw are documented.",
  "notes": "Best openness in the Centauri line: official GPL source plus an active community firmware. Still not 'vanilla Klipper with SSH' out of the box, and downgrades are blocked. COSMOS/Centauri Carbon 2 community firmware is the escape hatch.",
  "sources": [
   "https://github.com/elegooofficial/CentauriCarbon2",
   "https://github.com/Neme77/centauri-carbon-2-community",
   "https://github.com/OpenCentauri/cosmos",
   "https://printer-hub.com/posts/elegoo-centauri-carbon-2-known-issues"
  ]
 },
 "consensus": {
  "verdict": "Tom's Hardware: like the first Centauri Carbon, a delightful Core XY that is easy on the budget; the four-color system looks awkward but performs reliably, with good TPU and no cloud requirement. The recurring criticisms are physical: no heated chamber, spool holders that fit few spools, a cold plate that is not sticky enough, plus the CANVAS feeder's purge waste and service awkwardness. For 1,399 zl as a single-color enclosed 350 C CoreXY, it is the value pick.",
  "strengths": [
   "Fully enclosed CoreXY, 256 mm cube, 500 mm/s, 20,000 mm/s^2, 350 C hardened nozzle, 110 C bed",
   "45 dB quiet mode; HEPA + activated-carbon filtration and automatic exhaust grille",
   "121-point auto leveling, 720p camera with AI detection, LED lighting, 5-inch touchscreen",
   "Modular: CANVAS 4-color unit can be added later; good TPU results with CANVAS",
   "No cloud account required; official GPL firmware source and active community"
  ],
  "complaints": [
   "No heated chamber - ABS/ASA/PC need the passive enclosure and care",
   "Cold plate side has weak adhesion; spool holders do not fit many spools (53-58 mm cores)",
   "CANVAS channel jams and colour-change waste; 4-in-1 hub is hard to service",
   "First-gen Centauri Carbon hotend is not compatible (different thermistor, error 1243)",
   "24 V on the toolhead USB-C connector: errors 801/803, hot cable, smoke reports; socket sometimes potted in glue",
   "Injection-moulded plastic base plate cracks near the front door",
   "Camera MJPEG service stops until power cycle (firmware/port 8080 bug)",
   "No local web UI, no SSH on current stock firmware; downgrades blocked"
  ],
 "rating": 4.7,
 "rating_count": 23,
 "sources": [
  "https://tomshardware.com/3d-printing/elegoo-centauri-carbon-2-review",
  "https://pcmag.com/reviews/elegoo-centauri-carbon-2-combo",
  "https://www.notebookcheck.net/Elegoo-Centauri-Carbon-2-3D-printer-review-Lot-of-features-for-not-a-lot-of-money.1239803.0.html",
  "https://printer-hub.com/posts/elegoo-centauri-carbon-2-known-issues",
  "https://www.x-kom.pl/p/1583238-drukarka-3d-elegoo-centauri-carbon-2.html"
 ]
 },
 "maintenance": {
  "level": "medium",
  "typical_issues": [
   "Toolhead USB-C carries 24 V: hot connector, errors 801/803, impossible nozzle readings, smoke; inspect/soften glue, reseat or replace cable/board",
   "First-gen CC hotend incompatible - wrong thermistor, ~30-40 C offset, error 1243",
   "Plastic base plate cracks near the front door (shipping or first days)",
   "CANVAS filament-load jams, colour-change waste and hard-to-release collets",
   "Camera service on port 8080 stops delivering frames until power cycle",
   "Screen ribbon works loose in transit (dark/frozen screen)",
   "Bed mesh/first-layer and cold-plate adhesion issues",
   "Firmware 02.00.02.00 has no rollback and no SSH"
  ],
  "consumables": [
   "Centauri Carbon 2-specific 0.4 mm hotend/nozzle (not CC1)",
   "PEI spring-steel plate (dual-sided)",
   "HEPA + activated-carbon filter",
   "CANVAS feeder gears, PTFE tubes, cutter, wiper",
   "toolhead USB-C cable, cooling fans"
  ],
  "sources": [
   "https://printer-hub.com/posts/elegoo-centauri-carbon-2-known-issues",
   "https://github.com/elegooofficial/CentauriCarbon2/issues/13",
   "https://tomshardware.com/3d-printing/elegoo-centauri-carbon-2-review",
   "https://www.x-kom.pl/p/1583238-drukarka-3d-elegoo-centauri-carbon-2.html"
  ]
 },
 "notes": "1,399 zl at x-kom (in stock); Skąpiec/Media Expert listings show the same price and Botland is on backorder at 1,399 zl. This is the non-Combo CC2: CANVAS is not included (the CC2 Combo is 1,599 zl at Media Expert and is already in data/printers.json). Enclosed, camera, 350 C, 45 dB - the best-equipped single-color machine under 1,500 zl here, but the 24 V toolhead connector and hotend-generation trap are real."
})

# ---------------------------------------------------------------- Kobra X Combo
data.append({
 "model": "Anycubic Kobra X Combo",
 "brand": "Anycubic",
 "price_pln": 1999,
 "price_url": [
  XK + "1581841-drukarka-3d-anycubic-kobra-x-combo.html",
  BOT + "anycubic/28889-drukarka-3d-anycubic-kobra-x-combo-6974662354020.html",
  "https://pl.anycubic3d.com/products/kobra-x-combo-3d-printer"
 ],
 "price_checked": "2026-12-20",
 "shop": "x-kom",
 "in_stock_pl": True,
 "specs": spec([260,260,260], "Bedslinger (Y-moving bed, milled aluminium gantry, single Z motor with twin guide rods)", False, 600, 20000, 100, 300,
   "ACE Gen 2 built into the toolhead: 4 colors natively; Combo adds an ACE 2 Pro feeder for 7 colors; expandable to 19 colors with more ACE 2 Pro units", True, 48, 13.2, 1450,
   "Wi-Fi 2.4/5 GHz, LAN mode, USB-A; no Ethernet port; Anycubic App/cloud optional",
   "3.5-inch capacitive touchscreen", None),
 "foss": {
  "score": 1,
  "klipper_or_firmware": "Kobra OS on the K4 / KlipperC++ platform; firmware updates are RSA-signed .swu packages and the SWU signature blocks custom firmware. Rinkhals explicitly does not support Kobra X. There is no official source repository; LAN mode exposes a local MQTT broker but no SSH and no documented G-code console.",
  "cloud_lockin": "Cloud/App optional with LAN mode, but the printer must join Wi-Fi once first, and LAN mode disables the mobile app. RFID filament recognition expects Anycubic spools.",
  "repairability_openness": "Moderate: hardened-steel nozzles, PEI plate and fans are standard; the ACE Gen 2 mechanism is inside the printhead and not designed for quick access. Anycubic spares are available via its PL store; aftermarket mods are limited to reverse-engineered LAN bridges.",
  "notes": "Least open machine in this set: signed firmware, no custom firmware path, no SSH. Community projects (MoonKobra, Kobralink, HA LAN integrations) only bridge the undocumented LAN protocol - they do not replace the firmware.",
  "sources": [
   "https://github.com/rinkhals-community/Rinkhals",
   "https://github.com/clevim/MoonKobra",
   "https://github.com/nathacks/Kobralink",
   "https://printer-hub.com/posts/anycubic-kobra-x-review"
  ]
 },
 "consensus": {
  "verdict": "Tom's Hardware calls the Kobra X an excellent entry-level four-color printer, and the ACE Gen 2 trick - colour switching inside the toolhead instead of an external box - genuinely works, with short swaps and less purge. The Combo adds an ACE 2 Pro for 7 colors. Reviewers still flag the open frame, no filament drying, stock purge values that bleed, false clog errors, and a complex printhead owners treat as a wear item.",
  "strengths": [
   "4 colors out of the box with no external box; Combo adds ACE 2 Pro for 7 (19 max)",
   "Color change inside the printhead: cutter ~10 mm from the nozzle, ~35 s swap, much less purge than ACE Pro",
   "600 mm/s, 20,000 mm/s^2, 300 C hardened nozzle, 100 C bed; 49-point LeviQ 3.0 leveling",
   "720p camera with AI spaghetti/foreign-object detection and object skipping; 3.5-inch touchscreen",
   "Quiet (48 dB, 45 dB quiet) and compact (9.5 kg printer, 260 mm cube)",
   "Orca-based Anycubic Slicer Next; power-loss recovery and filament tangle detection"
  ],
  "complaints": [
   "Open frame: ABS/ASA and engineering filaments need enclosure and luck",
   "No filament drying anywhere in the ACE Gen 2 path",
   "Default purge/flush values too low: colours and materials bleed unless raised",
   "False 'filament clog detected' errors after firmware updates; disabling detection is a common fix",
   "ACE Gen 2 channel jams (often slot 2); printhead assembly treated as a ~500 h consumable",
   "Spool holder/guide makes loading awkward; RFID sticker needed for third-party spools",
   "Locked firmware: no custom firmware, no SSH, no OctoPrint; LAN protocol undocumented",
   "Combo's 7-color claim depends on adding an ACE 2 Pro; the base machine is 4 colors"
  ],
 "rating": None,
 "rating_count": None,
 "sources": [
  "https://www.tomshardware.com/3d-printing/anycubic-kobra-x-review",
  "https://printer-hub.com/posts/anycubic-kobra-x-review",
  "https://theprinterreview.com/reviews/anycubic-kobra-x-review",
  "https://printstock.io/printers/anycubic-kobra-x",
  "https://www.x-kom.pl/p/1581841-drukarka-3d-anycubic-kobra-x-combo.html"
 ]
 },
 "maintenance": {
  "level": "medium-high",
  "typical_issues": [
   "ACE Gen 2 channel jams inside the printhead (slot 2 reported most)",
   "False clog errors (11518) after firmware 1.2.0.2; rollback or disable detection",
   "Printhead/ACE assembly wear - owners report ~500 h lifespan for the mechanism",
   "Spool holder guide awkward; RFID sticker required for third-party filament",
   "Under-purge causing colour bleed on light colours",
   "Nozzle wear from PLA-CF/PETG-CF; hardened nozzle is replaceable tool-free",
   "Firmware update regressions and locked bootloader"
  ],
  "consumables": [
   "0.4 mm hardened-steel nozzle (0.25/0.6/0.8 optional)",
   "PEI/PEO double-sided spring-steel plate",
   "printhead ACE Gen 2 assembly / filament cutter",
   "PTFE tubes and filament guide",
   "part-cooling fan, spool holders"
  ],
  "sources": [
   "https://printer-hub.com/posts/anycubic-kobra-x-review",
   "https://printer-hub.com/posts/anycubic-kobra-x-known-issues",
   "https://printstock.io/printers/anycubic-kobra-x",
   "https://www.tomshardware.com/3d-printing/anycubic-kobra-x-review"
  ]
 },
 "notes": "1,999 zl at x-kom (in stock) vs 2,499 zl at Botland (out of stock) and 2,119 zl at Anycubic PL for the 7-color Combo. The base Kobra X (4 colors) is 1,049 zl at x-kom. Weight is 9.5 kg printer + 3.7 kg ACE 2 Pro. No enclosure or dryer; the in-head ACE Gen 2 is brilliant but is the wear item."
})

# ---------------------------------------------------------------- Kobra S1 Max
data.append({
 "model": "Anycubic Kobra S1 Max",
 "brand": "Anycubic",
 "price_pln": 2699,
 "price_url": [
  "https://pl.anycubic3d.com/products/kobra-s1-max",
  BOT + "anycubic/29014-drukarka-3d-anycubic-kobra-s1-max-6974662353726.html"
 ],
 "price_checked": "2026-12-20",
 "shop": "Anycubic PL (official store)",
 "in_stock_pl": True,
 "specs": spec([350,350,350], "CoreXY (enclosed)", True, 600, 20000, 120, 350,
   "None standard; ACE 2 Pro feeder optional (4 colors, drying to 65 C), up to 16 colors with four units", True, 48, 25.7, 2200,
   "Wi-Fi 2.4/5 GHz, Ethernet, USB-A, LAN mode; Anycubic Slicer Next/OrcaSlicer; local MQTT",
   "4.3-inch touchscreen",
   "active, up to 65 C; activated-carbon filter"),
 "foss": {
  "score": 3,
  "klipper_or_firmware": "Kobra OS (Klipper-derived) on GoKlipper/K3-family hardware. Rinkhals supports Kobra S1 Max (+Combo) on firmware 2.6.6/2.6.9.3, adding Mainsail/Fluidd, Moonraker, SSH as root, USB cameras and OTA updates while keeping the stock UI. No vanilla Klipper and no official source repository for this model.",
  "cloud_lockin": "Cloud/App optional; LAN mode, Anycubic Slicer Next/OrcaSlicer and local MQTT work. Rinkhals removes the remaining friction for local control.",
  "repairability_openness": "Moderate-high: hardened 0.4 mm nozzle plus spare 0.6 mm, PEI plate, filters and ACE 2 Pro parts are sold through Anycubic PL; toolhead cover and clog issues are known. Community firmware, Home Assistant and Orca bridges exist.",
  "notes": "Same platform as the Rinkhals-supported S1 family, so this is the most open Anycubic here (unlike the signed Kobra X). Expect to rely on Rinkhals for SSH/Mainsail; stock firmware remains proprietary.",
  "sources": [
   "https://github.com/rinkhals-community/Rinkhals",
   "https://github.com/ANYCUBIC-3D/Klipper-go",
   "https://printer-hub.com/posts/anycubic-kobra-s1-max-review",
   "https://pl.anycubic3d.com/products/kobra-s1-max"
  ]
 },
 "consensus": {
  "verdict": "A 350 mm enclosed CoreXY with a 65 C active chamber and 350 C hotend at a price no other large-format heated-chamber machine matches. Reviewers rate the hardware highly and call it the cheapest way to a 350 mm cube with a heated chamber, but report recurring nozzle clogs, a toolhead cover that pops off mid-print, rough software and noisy 55 dB chamber heating. ACE 2 Pro is optional - the base machine is single-color.",
  "strengths": [
   "350 x 350 x 350 mm enclosed CoreXY with active 65 C chamber and 350 C hotend",
   "120 C bed, 600 mm/s, 20,000 mm/s^2; prints ABS/ASA/PC/PA-CF/PET-CF",
   "720p AI camera (spaghetti/foreign-object detection, object skip), timelapse, 4.3-inch touchscreen",
   "LeviQ 3.0 49-point leveling, input shaping, power-loss recovery",
   "Ethernet + Wi-Fi 6, OrcaSlicer support, Rinkhals firmware available",
   "2,699 zl is the lowest verified price for any 350 mm heated-chamber printer in PL"
  ],
  "complaints": [
   "Recurring nozzle clogs, especially switching PLA to ASA/PETG; heat creep with the chamber closed",
   "Toolhead cover pops off mid-print on some units",
   "Software/firmware is rough: presets for ASA/ABS are generic, long wait for early orders",
   "55 dB with chamber heating, 48 dB standard",
   "Base machine is single-color; ACE 2 Pro is a 3.7 kg, 330 W add-on",
   "Heavy 25.7 kg and 583 x 560 x 693 mm boxed; needs a deep bench",
   "Purge waste and slow colour changes once ACE 2 Pro is fitted"
  ],
  "rating": 4.4,
  "rating_count": 19,
  "sources": [
   "https://printer-hub.com/posts/anycubic-kobra-s1-max-review",
   "https://pl.anycubic3d.com/products/kobra-s1-max",
   "https://github.com/rinkhals-community/Rinkhals",
   "https://botland.com.pl/drukarki-3d-anycubic/29014-drukarka-3d-anycubic-kobra-s1-max-6974662353726.html"
  ]
 },
 "maintenance": {
  "level": "medium",
  "typical_issues": [
   "Nozzle clogs / heat creep, worse with chamber closed; venting the lid helps PETG",
   "Toolhead cover pops off mid-print",
   "ACE 2 Pro feed jams, gear wear and PTFE friction (Combo)",
   "Firmware bugs and rough material presets",
   "Bed mesh/first-layer on a 350 mm plate",
   "Chamber heater/fan and activated-carbon filter wear",
   "Purge waste and long colour changes with ACE 2 Pro"
  ],
  "consumables": [
   "0.4 mm hardened-steel nozzle (0.6 mm spare included; 0.25/0.8 optional)",
   "PEI spring-steel plate",
   "activated-carbon filter",
   "ACE 2 Pro feeder gears, PTFE, hub",
   "part-cooling fans, chamber heater/fan"
  ],
  "sources": [
   "https://wiki.anycubic.com/en/fdm-3d-printer/kobra-s1-max-combo/printhead-clogging-troubleshooting",
   "https://printer-hub.com/posts/anycubic-kobra-s1-max-review",
   "https://reddit.com/r/AnycubicKobraS1Max/comments/1umknuh/new_firmware_causing_issues",
   "https://botland.com.pl/drukarki-3d-anycubic/29014-drukarka-3d-anycubic-kobra-s1-max-6974662353726.html"
  ]
 },
 "notes": "2,699 zl at Anycubic PL (in stock) vs 3,190 zl at Botland (out of stock). Base = single color; the ACE 2 Pro is separate. Botland lists 3,190 zl on backorder, so Anycubic PL is 491 zl cheaper. For multicolor the Combo at 3,289 zl is 590 zl more and includes the ACE 2 Pro."
})

# ---------------------------------------------------------------- Kobra S1 Max Combo
data.append({
 "model": "Anycubic Kobra S1 Max Combo",
 "brand": "Anycubic",
 "price_pln": 3289,
 "price_url": [
  XK + "1583375-drukarka-3d-anycubic-kobra-s1-max-combo.html",
  ME + "drukarka-3d-anycubic-kobra-s1-max-combo",
  BOT + "anycubic/29015-drukarka-3d-anycubic-kobra-s1-max-combo-6974662353931.html"
 ],
 "price_checked": "2026-12-20",
 "shop": "x-kom / Media Expert (same price)",
 "in_stock_pl": True,
 "specs": spec([350,350,350], "CoreXY (enclosed)", True, 600, 20000, 120, 350,
   "ACE 2 Pro included: 4 colors, filament drying to 65 C, up to 16 colors with four ACE 2 Pro units", True, 48, 29.4, 2200,
   "Wi-Fi 2.4/5 GHz, Ethernet, USB-A, LAN mode; Anycubic Slicer Next/OrcaSlicer; local MQTT",
   "4.3-inch touchscreen",
   "active, up to 65 C; activated-carbon filter"),
 "foss": {
  "score": 3,
  "klipper_or_firmware": "Kobra OS on the S1 Max platform; Rinkhals supports the Combo on firmware 2.6.6/2.6.9.3, adding Mainsail/Fluidd, Moonraker, root SSH and OTA updates. ACE 2 Pro is driven through Anycubic's closed feeder protocol; Rinkhals exposes it to Orca, but there is no official source repository.",
  "cloud_lockin": "Cloud optional; LAN mode, OrcaSlicer and the local MQTT broker work, and Rinkhals makes local control first-class. Anycubic App needed only for cloud features.",
  "repairability_openness": "Moderate-high: ACE 2 Pro feeder/PTFE/gears and printer hotend/filters are available from Anycubic PL; the ACE 2 Pro is a separate 3.7 kg module (330 W) that can be removed. Community firmware and Orca bridges exist.",
  "notes": "Same open path as the base S1 Max: Rinkhals is the practical route to SSH/Mainsail. The ACE 2 Pro's drying and feed mechanism is proprietary and is the main service item.",
  "sources": [
   "https://github.com/rinkhals-community/Rinkhals",
   "https://github.com/ANYCUBIC-3D/Klipper-go",
   "https://printer-hub.com/posts/anycubic-kobra-s1-max-review",
   "https://pl.anycubic3d.com/products/kobra-s1-max-combo"
  ]
 },
 "consensus": {
  "verdict": "The same 350 mm heated-chamber CoreXY with the ACE 2 Pro added: four colors, filament drying to 65 C and up to 16 colors. Printer-hub calls it the cheapest route to a 350 mm cube with a heated chamber and multicolor, versus roughly $1,499 for a K2 Plus Combo. Owners and reviewers still report frequent nozzle clogs, a popping toolhead cover, rough ASA/ABS presets and 55 dB with the chamber heater on.",
  "strengths": [
   "350 mm enclosed CoreXY, 65 C active chamber, 350 C hotend, 120 C bed",
   "ACE 2 Pro included: 4 colors, active drying to 65 C, expands to 16 colors",
   "600 mm/s, 20,000 mm/s^2, 720p AI camera, object skipping, 4.3-inch touchscreen",
   "Ethernet + Wi-Fi 6; Rinkhals custom firmware supports the Combo",
   "Full 350 mm cube with multicolor for 3,289 zl - far below other 350 mm combos"
  ],
  "complaints": [
   "Nozzle clogs/heat creep, especially with the chamber closed and when switching to ASA/PETG",
   "Toolhead cover pops off mid-print",
   "ACE 2 Pro feed jams and gears are the recurring feeder failure",
   "Rough firmware/material presets; generic ASA/ABS profiles",
   "55 dB with chamber heating or ACE drying",
   "Purge waste and slow colour swaps on long multicolor jobs",
   "Very heavy: 29.4 kg combined, 35 kg boxed"
  ],
  "rating": 4.1,
  "rating_count": 134,
  "sources": [
   "https://printer-hub.com/posts/anycubic-kobra-s1-max-review",
   "https://pl.anycubic3d.com/products/kobra-s1-max-combo",
   "https://www.x-kom.pl/p/1583375-drukarka-3d-anycubic-kobra-s1-max-combo.html",
   "https://www.mediaexpert.pl/komputery-i-tablety/drukarki-i-urzadzenia-biurowe/drukarki-3d/drukarka-3d-anycubic-kobra-s1-max-combo"
  ]
 },
 "maintenance": {
  "level": "medium",
  "typical_issues": [
   "Nozzle clogs/heat creep; vent the lid for PETG and check heatbreak fan",
   "Toolhead cover pops off mid-print",
   "ACE 2 Pro jams, feeder gear wear and PTFE friction",
   "Purge waste and slow colour changes",
   "Firmware bugs and weak ASA/ABS presets",
   "Chamber heater/fan, activated-carbon filter and drying heater wear",
   "Bed mesh on a 350 mm plate"
  ],
  "consumables": [
   "0.4 mm hardened-steel nozzle (0.6 mm spare included)",
   "PEI spring-steel plate",
   "ACE 2 Pro feeder gears, hub, PTFE tubes",
   "activated-carbon filter",
   "part-cooling fans, chamber heater/fan"
  ],
  "sources": [
   "https://wiki.anycubic.com/en/fdm-3d-printer/kobra-s1-max-combo/printhead-clogging-troubleshooting",
   "https://printer-hub.com/posts/anycubic-kobra-s1-max-review",
   "https://www.x-kom.pl/p/1583375-drukarka-3d-anycubic-kobra-s1-max-combo.html"
  ]
 },
 "notes": "3,289 zl at both x-kom and Media Expert (in stock); Botland lists 3,799 zl. 1,010 zl cheaper than Botland's 3,799 zl. ACE 2 Pro is a separate 368 x 291.5 x 236.5 mm, 3.7 kg, 330 W module; weight 29.4 kg combined. The 350 mm plate is the key advantage - check bench depth (583 mm box)."
})

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "research2", "flashforge_others.json")
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print(f"wrote {len(data)} models -> {os.path.normpath(out)}")
for d in data:
    print(f"  {d['model']:34s} {d['price_pln']:>5} zl  {d['shop']:28s} stock={d['in_stock_pl']}")
