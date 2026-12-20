import json, copy, os

OUT = "/home/hermes/projects/3d-printer-report/data/research2/creality_k.json"
DATE = "2026-12-20"

# ---------- shared blocks ----------
k1_foss_open = {
    "score": 4,
    "klipper_or_firmware": "Runs Creality OS, a Klipper fork. GPL-3.0 source is published at CrealityOfficial/K1_Series_Klipper (a clone of upstream Klipper; releases through V1.3.3.5, last push Dec 2025). K1_Series_Annex publishes the root guide, pinout and official Fluidd/Mainsail install/uninstall scripts. On pre-2025 K1/K1C/K1 Max/K1 SE hardware root is enabled from the touchscreen after accepting Creality's risk disclaimer. Creality has not published the Creality OS print server, touch-UI or cloud bridge, so the machine is 'rootable and mostly open' rather than fully mainline. Community: Guilouz helper scripts, vanilla-Klipper ports and a 1080p camera-unlock Klipper macro.",
    "cloud_lockin": "Creality Cloud is optional. LAN and USB printing work offline with no account and no subscription; Creality Print 6/7 is an AGPLv3 OrcaSlicer fork and slices locally. Cloud slicing/remote monitoring is Creality-hosted but not required. No filament lock-in.",
    "repairability_openness": "High. Quick-swap tri-metal/Unicorn nozzle, hotend, extruder kit, fans, belts and PEI plate are sold as spares; Botland is Creality's official PL distributor and runs in-country service. Enclosure panels must come off for hotend/extruder work. The K1-series CFS upgrade kit fits pre-2025 integrated-nozzle machines only and is not compatible with 2025 K1C/K1 Max hardware.",
    "notes": "Best FOSS picture in the Creality range: official root, GPL Klipper source and official Fluidd/Mainsail scripts. The ceiling is the closed Creality OS print server/touch UI.",
    "sources": [
        "https://github.com/CrealityOfficial/K1_Series_Klipper",
        "https://github.com/CrealityOfficial/K1_Series_Annex",
        "https://makers101.com/creality-root-disclaimer-explained",
        "https://github.com/CrealityOfficial/CrealityPrint",
    ],
}

k1_maint = {
    "level": "medium",
    "typical_issues": [
        "Heat creep and clogs, especially PLA/PETG in the enclosed chamber: Creality says keep the enclosure fan on and PLA bed at or below 50 C; owners often open the lid/door for PLA",
        "Throat-tube/hotend clog after CF filament; cold-pull or full hotend removal is a separate procedure from a nozzle swap",
        "K1C/K1 Max plate needs glue stick for reliable adhesion (Tom's Hardware)",
        "Awkward filament path (reverse-Bowden/PTFE routing) is the most-cited hardware annoyance; friction and wear at the couplings",
        "Extruder gear/hotend wear; K1 Max owners report extruder, hotend and sensor failures",
        "Manual belt tension and rail lubrication; keep rails clean of filament dust",
    ],
    "consumables": [
        "0.4 mm tri-metal / Unicorn quick-swap nozzle",
        "Hotend assembly and extruder kit",
        "PEI or epoxy-resin build plate plus glue stick",
        "Belts, fans, PTFE tubing and pneumatic couplings",
        "AI camera (standard on K1C/K1 Max, optional on K1 SE)",
    ],
    "sources": [
        "https://wiki.creality.com/en/k1-flagship-series/k1c/maintenance-tips",
        "https://spoolandspoke.com/troubleshooting/creality-k1c-clogged-nozzle",
        "https://wiki.creality.com/en/k1-flagship-series/k1-max/maintenance",
        "https://www.tomshardware.com/3d-printing/creality-k1c-review",
    ],
}

k2_foss = {
    "score": 3,
    "klipper_or_firmware": "Runs a fork of Klipper (Creality OS on Tina Linux, Allwinner Cortex-A7). Source is published under GPL-3.0 at CrealityOfficial/K2_Series_Klipper (created Sep 2025, last push Mar 2026), but Creality's own modules ship as compiled .so blobs - prtouch_v3 probe, CFS driver, closed-loop stepper bus - with the C source missing, and the repo lags released firmware. Root is officially supported: Settings > 'Root account information' shows a root SSH password. Community: k2-reverse-engineering documents the stack; K2-OpenKlipper (alpha) replaces Creality's stack with mainline Klipper + Mainsail on a K2/K2 Combo and lists K2 Pro/K2 Plus as untested.",
    "cloud_lockin": "Optional, not required. Creality Cloud and Creality Print are push-button but the printer works offline over LAN/USB with no account and no subscription. Reviewers report cloud binding can be flaky and firmware updates have caused false AI object-detection pauses. Root access is gated behind a 30-second on-screen disclaimer.",
    "repairability_openness": "Good but CFS-bound when fitted. Steel nozzle, quick-swap hotend, step-servo XY; Botland is the official PL distributor and runs service with spare parts. The CFS is the wear item: feed modules, 5-way hub, buffer, PTFE tubes and filament-sensor boards are user-replaceable but consumable.",
    "notes": "Partially published Klipper with binary blobs, official root and a community-only mainline path. K2 Pro/K2 Plus are not validated in K2-OpenKlipper.",
    "sources": [
        "https://github.com/CrealityOfficial/K2_Series_Klipper",
        "https://github.com/grant0013/K2-OpenKlipper",
        "https://github.com/grant0013/k2-reverse-engineering",
        "https://forum.creality.com/t/creality-open-source-3d-printer-firmware-is-here/47218",
        "https://helixscreen.org/dev/printers/creality-k2/",
    ],
}

k2_maint = {
    "level": "medium",
    "typical_issues": [
        "CFS feeding jams / filament chewing at the 5-way hub and feed gears (dirt, grease loss, spring tension)",
        "PTFE guide tubes wear through inside the CFS and along the cable chain",
        "Buffer / filament-sensor failures",
        "Extruder, heating block and hotend wear at high hours (~1500 h reported)",
        "False jam/filament errors after firmware updates; community workaround is rolling back firmware",
        "Chamber heat creep on PLA/PETG with the door shut",
    ],
    "consumables": [
        "PTFE tubing kit for CFS + cable chain",
        "CFS feed gears / 5-way hub / buffer",
        "Filament-runout sensor board",
        "0.4 mm steel nozzle and hotend assembly",
        "PEI spring-steel plate",
        "Humidity desiccant for CFS",
    ],
    "sources": [
        "https://reddit.com/r/Creality_k2/comments/1uhdqno/high_hour_maintenance",
        "https://reddit.com/r/Creality_k2/comments/1v0f2mf/well_that_explains_it",
        "https://reddit.com/r/Creality_k2/comments/1j7ltjp/cfs_crunching_filament_constantly_jamming",
        "https://reddit.com/r/Creality_k2/comments/1w8a84d/creality_k2_combo_fr2836_error_at_my_wits_end",
    ],
}

k2_pro_maint = copy.deepcopy(k2_maint)
k2_pro_maint["typical_issues"] = [
    "Same CFS wear as the K2 when a CFS is fitted: PTFE tubes, 5-way hub, feed gears and buffer",
    "Filament-sensor board and extruder replacements reported around 600-1500 h",
    "TPU printing is the weak point - under-extrusion that slicer flow tweaks did not fix (Tom's Hardware)",
    "Purge chute / nozzle wiper clogging; chamber heater warm-up is slow",
    "Firmware regressions causing false jam or detection errors",
]
k2_pro_maint["sources"] = [
    "https://reddit.com/r/Creality_k2/comments/1uhdqno/high_hour_maintenance",
    "https://reddit.com/r/Creality_k2/comments/1v0f2mf/well_that_explains_it",
    "https://tomshardware.com/3d-printing/creality-k2-pro-combo-review",
]

k2_plus_maint = copy.deepcopy(k2_maint)
k2_plus_maint["typical_issues"] = [
    "CFS jams on feed and retract (most common K2 Plus Combo complaint)",
    "Heat-break clog: extruder clicks, flow drops to zero",
    "Error TE2762 - check the nozzle strain gauge and nozzle wiper",
    "Warped 370 x 370 mm PEI plate out of the box",
    "Chamber will not reach 60 C; AI false positives pause prints",
    "Filament-cutter jam (TC2841/TC2856); nozzle camera can fail flow calibration",
]
k2_plus_maint["consumables"] = [
    "PTFE tubing for CFS",
    "CFS feed gears / 5-way hub / buffer",
    "Filament cutter blade (inspect each CF roll)",
    "0.4 mm steel nozzle and hotend",
    "370 x 370 mm PEI plate",
    "Filament-runout sensor board and nozzle wiper",
]
k2_plus_maint["sources"] = [
    "https://wiki.creality.com/en/k2-flagship-series/k2-plus/maintenance-tips",
    "https://printer-hub.com/posts/creality-k2-plus-known-issues",
    "https://reddit.com/r/Creality_k2/comments/1uhdqno/high_hour_maintenance",
    "https://forum.creality.com/t/creality-k2-plus-suddenly-nozzle-clogs-regularly/51901",
]

k1c_consensus = {
    "verdict": "Tom's Hardware scored it 4.5/5 and an Editor's Choice: 'Creality's K1C offers what we expected from the original K1 when it was launched in 2023', fixing the tool head and making the AI camera standard. An enclosed 220 x 220 x 250 mm CoreXY at 600 mm/s with a 300 C tri-metal nozzle for PLA-CF/PA-CF, but the 100 C bed, small volume and lack of an active chamber heater limit it mostly to PLA/PETG/CF work.",
    "strengths": [
        "Enclosed CoreXY, 600 mm/s / 20 000 mm/s2, 300 C tri-metal quick-swap nozzle",
        "AI camera with failure/foreign-object detection and timelapse now standard",
        "Klipper firmware with official root on pre-2025 units",
        "Carbon filter and hardened nozzle make PLA-CF/PA-CF practical",
        "Cheapest genuine enclosed CoreXY in the K range; official PL service via Botland",
    ],
    "complaints": [
        "Terrible filament path (Tom's Hardware)",
        "Requires glue stick for reliable bed adhesion",
        "Small 220 x 220 x 250 mm build volume and 100 C bed - no ABS/ASA chamber heat",
        "No CFS in the box; multicolour needs a separate CFS plus upgrade kit (pre-2025 hardware)",
        "Official root access was removed on the 2025 K1C revision",
    ],
    "rating": 5.0,
    "rating_count": 9,
    "sources": [
        "https://www.tomshardware.com/3d-printing/creality-k1c-review",
        "https://ceneo.pl/164997778",
        "https://makers101.com/creality-root-disclaimer-explained",
        "https://3dboma.com/en/printers/creality-k1c",
    ],
}

k2_consensus = {
    "verdict": "The value pick of the K2 range: an enclosed 260 mm CoreXY with a 720p AI camera for ~1699 zl in non-Combo form. WhatPrinter? rates it 8.4/10; Notebookcheck found the K2 Combo beginner-friendly with good print quality and a 'very robust' build, while Fabbaloo scored it 10/10 for beginners. The K2 has no active chamber heater - that is the main thing that separates it from the K2 Pro/K2 Plus. Non-Combo ships without the CFS.",
    "strengths": [
        "Enclosed 260 x 260 x 260 mm CoreXY, 600 mm/s / 20 000 mm/s2, 300 C nozzle",
        "720p AI camera with spaghetti detection and timelapse",
        "Full-auto levelling, step-servo XY and extruder, 8 GB eMMC",
        "Sturdy, beginner-friendly build with simple setup (Notebookcheck)",
        "Klipper with official root; LAN/offline usable",
    ],
    "complaints": [
        "No active chamber heater - ABS/ASA warping risk rises vs K2 Pro",
        "CFS is an extra; non-Combo has no multicolour out of the box",
        "CFS jams, PTFE wear, 5-way hub and feed-gear problems (when fitted)",
        "Setup more fiddly than it should be (CGMagazine); no purge-waste catcher (Fabbaloo)",
        "Some owners report hardware wear after ~1500 h and false FR2836 jam errors after firmware updates",
    ],
    "rating": 5.0,
    "rating_count": 3,
    "sources": [
        "https://whatprinter.co.uk/reviews/creality-k2",
        "https://www.notebookcheck.net/3D-printer-with-multicolor-support-The-Creality-K2-Combo-prints-well-and-is-easy-to-use.1339559.0.html",
        "https://www.cgmagonline.com/review/hardware/creality-k2-combo-3d-printer/",
        "https://botland.com.pl/drukarki-3d-creality-k/27129-drukarka-3d-creality-k2.html",
    ],
}

k2_pro_consensus = {
    "verdict": "TechRadar scored the K2 Pro 4.5/5 ('excellent speed, high-quality build, easy to use') and Tom's Hardware called the Combo 'a polished performer' with a long run of perfect prints, heated chamber and step-servos, let down mainly by TPU handling and purge waste; PCMag scored the Combo 4.0. Non-Combo is the same 300 mm machine without the CFS. TechRadar notes it matches and surpasses the K1C; the quirks are mostly multicolour waste and slow multicolour printing.",
    "strengths": [
        "300 x 300 x 300 mm build with active 60 C chamber - ABS/ASA/PA-CF/PPA-CF capable",
        "600 mm/s, 20 000 mm/s2, 300 C hotend, 110 C bed, 1300 W",
        "Dual AI cameras (720p chamber + nozzle camera) for flow calibration and detection",
        "Full-auto levelling, input shaping, RFID, 32 GB eMMC",
        "Very high print consistency in 100+ h review runs (Tom's Hardware)",
    ],
    "complaints": [
        "TPU prints under-extrude and slicer flow tweaks did not fix it (Tom's Hardware)",
        "High-flow hotend purges a lot per colour change; multicolour is slow and wasteful",
        "CFS cables are too short, so the CFS must sit on top of the printer",
        "CFS cannot dry filament; laggy touchscreen; noisy fans (~46 dB measured)",
        "Chamber takes a long time to reach 60 C; highest price in the K2 range",
    ],
    "rating": None,
    "rating_count": None,
    "sources": [
        "https://www.techradar.com/pro/creality-k2-pro-3d-printer-review",
        "https://tomshardware.com/3d-printing/creality-k2-pro-combo-review",
        "https://pcmag.com/reviews/creality-k2-pro-combo",
        "https://www.3djake.pl/drukarki-3d-i-akcesoria-od-creality/k2-pro-combo",
    ],
}

k2_pro_combo_consensus = {
    "verdict": "The polished middle of the K2 line: Tom's Hardware called it 'a polished performer' with a long run of perfect prints, heated chamber and step-servos, only let down by TPU handling and purge waste; PCMag scored it 4.0 ('flawless multi-color prints'); TechRadar scored 28/30 and called it one of the most refined printers on the market. Best all-round machine here if 300 mm3 and 60 C chamber matter.",
    "strengths": [
        "300 x 300 x 300 mm build volume with active 60 C chamber - ABS/ASA/PA-CF/PPA-CF-capable",
        "600 mm/s, 20 000 mm/s2, 300 C hotend, 110 C bed",
        "Dual AI cameras (chamber 720p + nozzle camera for flow calibration and spaghetti detection)",
        "Full-auto levelling, input shaping, auto flow calibration, RFID, 32 GB eMMC",
        "Very high print consistency and reliability in reviews (100+ h test runs)",
    ],
    "complaints": [
        "TPU printing is the weak point - under-extrusion that slicer flow tweaks did not fix (Tom's)",
        "High-flow hotend purges a lot per colour change; multicolour is slow and wasteful",
        "CFS cables are too short, so the CFS must sit on top of the printer; lid access means powering down",
        "CFS cannot dry filament; laggy touchscreen; noisy fans (~46 dB measured by one reviewer)",
        "Chamber takes a long time to reach 60 C; price is the highest of the K2 range",
    ],
    "rating": 4.92,
    "rating_count": 13,
    "sources": [
        "https://tomshardware.com/3d-printing/creality-k2-pro-combo-review",
        "https://pcmag.com/reviews/creality-k2-pro-combo",
        "https://www.techradar.com/pro/creality-k2-pro-3d-printer-review",
        "https://www.3djake.pl/drukarki-3d-i-akcesoria-od-creality/k2-pro-combo",
    ],
}

k2_plus_consensus = {
    "verdict": "Tom's Hardware 4.5/5: 'Creality's K2 Plus 3D printer isn't a mere clone of the Bambu Lab X1C - it's better. It's a larger machine with a heated chamber, an easier-to-use multi-spool holder, and higher acceleration rates.' TechRadar also scored it 4.5/5 ('outstanding machine... well-built, packed with features'). It is a 350 mm cube with a 60 C chamber, 350 C nozzle and 120 C bed; non-Combo ships without the CFS, and most reviews cover the Combo.",
    "strengths": [
        "350 x 350 x 350 mm build volume with active 60 C chamber",
        "600 mm/s, 30 000 mm/s2, 350 C nozzle, 120 C bed - PA-CF/PPA-CF capable",
        "1080p chamber camera plus AI nozzle camera for flow calibration",
        "Auto belt tensioning, RFID, 32 GB eMMC, 4.3-inch touchscreen",
        "Top print quality and speed; Tom's preferred it to the X1C",
    ],
    "complaints": [
        "Long preheat required for some prints (Tom's Hardware)",
        "CFS colour unit wastes more filament than the competition (Tom's Hardware)",
        "Very heavy (35 kg) and a large footprint; takes up a lot of space",
        "Early units had inconsistent reliability reports (nadinmacht)",
        "CFS jams, heat-break clogs, warped PEI plate, TE2762 and chamber-heating faults reported (Printer Hub)",
    ],
    "rating": 5.0,
    "rating_count": 1,
    "sources": [
        "https://tomshardware.com/3d-printing/creality-k2-plus-review",
        "https://www.techradar.com/pro/creality-k2-plus-review",
        "https://wiki.nadinmacht.de/en/3d-printing/printers/creality-k2-plus",
        "https://printer-hub.com/posts/creality-k2-plus-known-issues",
    ],
}

k2_plus_combo_consensus = copy.deepcopy(k2_plus_consensus)
k2_plus_combo_consensus["verdict"] = (
    "Tom's Hardware 4.5/5: 'Creality's K2 Plus 3D printer isn't a mere clone of the Bambu Lab X1C - it's better. It's a larger machine with a heated chamber, an easier-to-use multi-spool holder, and higher acceleration rates.' TechRadar also scored it 4.5/5. The Combo adds the 4-slot CFS (up to 16 colours with four units); Tom's notes a long preheat and more colour-change waste than the competition."
)
k2_plus_combo_consensus["rating"] = 4.92
k2_plus_combo_consensus["rating_count"] = 12
k2_plus_combo_consensus["sources"] = [
    "https://tomshardware.com/3d-printing/creality-k2-plus-review",
    "https://www.techradar.com/pro/creality-k2-plus-review",
    "https://wiki.nadinmacht.de/en/3d-printing/printers/creality-k2-plus",
    "https://botland.com.pl/drukarki-3d-creality-k/25252-drukarka-3d-creality-k2-plus-combo-6971636405719.html",
]

k3_foss = {
    "score": 3,
    "klipper_or_firmware": "Klipper-based Creality OS. Creality's K3 FAQ says the Klipper firmware 'will be released in phases' and root access is available out of the box. As of 20 Dec 2026 the CrealityOfficial GitHub org has no K3 repository - only K1_Series_Klipper and K2_Series_Klipper for K-series - so no K3 source is published yet. The KliTek tool-changer control, CFS Nano driver and touchscreen stay closed. Creality Print 7 (AGPLv3 OrcaSlicer fork) supports K3 multi-nozzle/multi-diameter printing.",
    "cloud_lockin": "Creality Cloud is optional; Wi-Fi 2.4 GHz, USB and local slicing work without an account. No subscription and no filament lock-in. Klipper root is native, but there is no official Mainsail/Fluidd package for K3 yet.",
    "repairability_openness": "Good hardware access: four 0.4 mm KliTek nozzle assemblies swap in about 5 s; wipers, belts, PEI plate and CFS Nano feed module are serviceable, and Creality's wiki has K3 nozzle/clog/CFS-Nano guides. Botland is the official PL distributor. The top cover/enclosure and TPU kit were not available at launch.",
    "notes": "Native root from day one is better than 2025 K1C/K1 Max, but the phased open-source release means the K3 source is still unpublished in Dec 2026. No Mainsail/Fluidd package yet.",
    "sources": [
        "https://creality.com/blog/k3-questions-answered",
        "https://store.creality.com/products/k3-multi-material-multicolor-3d-printer",
        "https://github.com/CrealityOfficial/CrealityPrint",
        "https://github.com/orgs/CrealityOfficial/repositories",
        "https://www.creality.com/support/k3",
    ],
}

k3_consensus = {
    "verdict": "Tom's Hardware 4.0/5 (Nov 2026): 'a solid entry into the swelling tool changer market', but 'without the lid and TPU Kit ready at launch, we're left wondering what else this machine is capable of doing', and 'the overly large spool holders impose a frustrating limit on the brands of filament you can use.' It is a four-nozzle KliTek tool changer with almost no colour-change waste, 500 mm/s, 260 mm cube, 720p camera and 3.97-inch touchscreen for 3499 zl.",
    "strengths": [
        "4-nozzle KliTek tool changer included - about 5 s nozzle swap and very little purge waste",
        "260 x 260 x 260 mm, 500 mm/s, 20 000 mm/s2, 300 C nozzle on all four toolheads",
        "720p AI camera, 3.97-inch touchscreen, automatic nozzle offset and flow calibration",
        "Four 0.4 mm hardened nozzles and 4-spool CFS Nano feeding included",
        "Native root access out of the box",
    ],
    "complaints": [
        "Only four colours; no 16-colour CFS expansion like the K2 line",
        "Loud in Tom's Hardware testing",
        "Top hat/enclosure and TPU printing kit were not available at launch",
        "Spool holders are too large for many third-party spools",
        "500 mm/s and open frame - slower and less enclosed than a K2/K2 Pro; ABS/ASA need the optional top cover",
        "Firmware source only promised 'in phases'; no K3 repo yet",
    ],
    "rating": None,
    "rating_count": None,
    "sources": [
        "https://www.tomshardware.com/3d-printing/creality-k3-review",
        "https://wiki.nadinmacht.de/en/3d-printing/printers/creality-k3",
        "https://creality.com/blog/k3-questions-answered",
        "https://3dprinting.com/news/creality-k3-launch/",
    ],
}

k3_maint = {
    "level": "medium",
    "typical_issues": [
        "Per-nozzle clogs/jams - Creality publishes a K3 jammed-filament guide for each KliTek nozzle",
        "CFS Nano feed rollers/guide channels collect filament debris; Creality has a cleaning guide",
        "Nozzle-swap calibration drift; 25 um XYZ repeatability is claimed but offset/flow calibration must be run",
        "Spool holders too large for many third-party spools (Tom's Hardware)",
        "Open frame lets dust in and needs the optional top cover for ABS/ASA",
        "Loud operation; fan inspection/maintenance is a documented K3 procedure",
    ],
    "consumables": [
        "KliTek 0.4 mm nozzle assemblies (x4) and wipers",
        "CFS Nano feed rollers / PTFE tubing",
        "PEI spring-steel plate",
        "Belts and fans",
        "Filament cutter / nozzle cleaning needles",
    ],
    "sources": [
        "https://wiki.creality.com/en/k3-flagship-series/k3/clogged-nozzle",
        "https://wiki.creality.com/en/k3-flagship-series/k3/cfs-nano-cleaning-and-maintenance",
        "https://wiki.creality.com/en/k3-flagship-series/k3/nozzle-replacement-operation-guide",
        "https://www.tomshardware.com/3d-printing/creality-k3-review",
    ],
}

# ---------- helper ----------
def row(model, price, urls, shop, in_stock, specs, foss, consensus, maintenance, notes):
    return {
        "model": model,
        "brand": "Creality",
        "price_pln": price,
        "price_url": urls,
        "price_checked": DATE,
        "shop": shop,
        "in_stock_pl": in_stock,
        "specs": specs,
        "foss": foss,
        "consensus": consensus,
        "maintenance": maintenance,
        "notes": notes,
    }

data = []

# 1. K1C (original)
specs = {
    "build_mm": [220, 220, 250],
    "kinematics": "CoreXY",
    "enclosed": True,
    "max_speed_mm_s": 600,
    "max_accel": 20000,
    "bed_temp_c": 100,
    "nozzle_temp_c": 300,
    "nozzle_mm": 0.4,
    "multicolor": "optional CFS + K1-series upgrade kit (both sold separately); kit fits pre-2025 integrated-nozzle hardware",
    "camera": True,
    "auto_leveling": True,
    "noise_db": None,
    "weight_kg": 12.4,
    "power_w": 350,
    "connectivity": "Wi-Fi 2.4 GHz, USB drive; no Ethernet",
    "screen": "4.3\" colour touchscreen",
    "chamber_heating": "none - enclosed chamber, passive heat only",
}
foss = copy.deepcopy(k1_foss_open)
cons = copy.deepcopy(k1c_consensus)
maint = copy.deepcopy(k1_maint)
notes = ("2023/2024 K1C. Botland lists it as withdrawn ('Produkt wycofany'); Morele 1734.95 zl and x-kom 2199 zl are out of stock. Empik still has stock at 1569 zl (marketplace seller). "
         "The K1C 2025 revision is cheaper at 1490 zl. The original K1 (2023) is no longer sold new in PL (Botland and 3DJake discontinued, x-kom 'wycofany'), so it is excluded from this set.")
data.append(row("Creality K1C", 1569, [
    "https://www.empik.com/drukarka-3d-creality-k1c-creality,p1473141317,elektronika-p",
    "https://botland.com.pl/produkty-wycofane/24247-drukarka-3d-creality-k1c-6971636401735.html",
    "https://www.x-kom.pl/p/1221381-drukarka-3d-creality-k1c.html",
], "Empik.com (marketplace)", True, specs, foss, cons, maint, notes))

# 2. K1C 2025
specs = {
    "build_mm": [220, 220, 250],
    "kinematics": "CoreXY",
    "enclosed": True,
    "max_speed_mm_s": 600,
    "max_accel": 20000,
    "bed_temp_c": 100,
    "nozzle_temp_c": 300,
    "nozzle_mm": 0.4,
    "multicolor": "CFS-compatible (CFS sold separately); the 2024 K1-series upgrade kit is not compatible with 2025 hardware",
    "camera": True,
    "auto_leveling": True,
    "noise_db": None,
    "weight_kg": 12.4,
    "power_w": 350,
    "connectivity": "Wi-Fi 2.4 GHz, USB drive; no Ethernet",
    "screen": "4.3\" colour touchscreen",
    "chamber_heating": "none - enclosed chamber, passive heat only",
}
foss = copy.deepcopy(k1_foss_open)
foss["score"] = 3
foss["klipper_or_firmware"] = (
    "Same Creality OS/Klipper platform and GPL-3.0 K1_Series_Klipper source as the 2024 K1C, but the 2025 hardware revision removes the official on-screen root option: Creality's Root Disclaimer and Risk Warning lists 2025 K1C/K1 Max as not supported, with no official root password. K1_Series_Annex still documents the K1-series root/Fluidd procedure for older units. Creality OS print server, touch UI and cloud bridge remain closed. Community Klipper/root work is possible only via unsupported methods."
)
foss["repairability_openness"] = (
    "High for hardware: same tri-metal quick-swap nozzle, hotend, extruder, fans, belts and PEI plate as the K1C; Botland is the official PL distributor with service. "
    "The 2025 revision is CFS-ready but the 2024 K1-series CFS upgrade kit is explicitly not compatible (integrated-nozzle requirement). Losing official root makes software ownership worse than the 2024 model."
)
foss["notes"] = "2025 revision: CFS-ready, same mechanics, but official root removed. The Klipper source is still published; the lock-out is at the Creality OS/root layer."
cons = copy.deepcopy(k1c_consensus)
cons["strengths"] = [
    "Enclosed CoreXY, 600 mm/s / 20 000 mm/s2, 300 C tri-metal quick-swap nozzle",
    "AI camera with failure/foreign-object detection and timelapse standard",
    "Klipper firmware with GPL-3.0 source still published (official root not available on 2025 hardware)",
    "Carbon filter and hardened nozzle make PLA-CF/PA-CF practical",
    "CFS-ready out of the box; cheapest genuine enclosed CoreXY in the K range",
]
cons["complaints"] = [
    "Terrible filament path (Tom's Hardware)",
    "Requires glue stick for reliable bed adhesion",
    "Small 220 x 220 x 250 mm build volume and 100 C bed - no ABS/ASA chamber heat",
    "CFS is sold separately; the 2024 K1-series upgrade kit is not compatible with 2025 hardware",
    "Official root access was removed on the 2025 K1C revision",
]
cons["verdict"] = (
    "The 2025 K1C is mechanically the same 4.5/5 Tom's Hardware machine - enclosed 220 x 220 x 250 mm CoreXY at 600 mm/s, 300 C tri-metal nozzle and AI camera - now CFS-ready. "
    "Tom's praised the speed, enclosure, Klipper and price while criticising the terrible filament path, glue-stick requirement and small 100 C bed. The 2025 revision's own penalty is software: Creality removed official root access."
)
cons["sources"] = [
    "https://www.tomshardware.com/3d-printing/creality-k1c-review",
    "https://store.creality.com/eu/products/k1c-3d-printer",
    "https://makers101.com/creality-root-disclaimer-explained",
    "https://filament24.pl/en/home/4069-drukarka-3d-creality-k1c-2025-6977726811729.html",
]
cons["rating"] = None
cons["rating_count"] = None
maint = copy.deepcopy(k1_maint)
maint["typical_issues"].append("2025 revision: no official root password; CFS upgrade is via the new CFS, not the 2024 K1-series kit")
notes = ("2025 revision: CFS-ready, same 220 x 220 x 250 mechanics, official root removed. "
         "Cheapest fetched offer 1490 zl at Filament24 (in stock); e-media 1499 zl (139 pcs in stock); x-kom/al.to 1599 zl. "
         "The 2024 K1C is still at Empik for 1569 zl, so the 2025 is both cheaper and newer - but only the 2024 has official root.")
data.append(row("Creality K1C 2025", 1490, [
    "https://filament24.pl/en/home/4069-drukarka-3d-creality-k1c-2025-6977726811729.html",
    "https://e-media.com.pl/Drukarka-3D-Creality-K1C-2025-p53507",
    "https://www.x-kom.pl/p/1502207-drukarka-3d-creality-k1c-2025.html",
    "https://store.creality.com/eu/products/k1c-3d-printer",
], "Filament24.pl", True, specs, foss, cons, maint, notes))

# 3. K1 Max
specs = {
    "build_mm": [300, 300, 300],
    "kinematics": "CoreXY",
    "enclosed": True,
    "max_speed_mm_s": 600,
    "max_accel": 20000,
    "bed_temp_c": 100,
    "nozzle_temp_c": 300,
    "nozzle_mm": 0.4,
    "multicolor": "optional CFS + K1-series upgrade kit (not included; fits 2024 integrated-nozzle hardware)",
    "camera": True,
    "auto_leveling": True,
    "noise_db": None,
    "weight_kg": 18.0,
    "power_w": 1000,
    "connectivity": "Wi-Fi, Ethernet RJ45, USB drive",
    "screen": "4.3\" colour touchscreen",
    "chamber_heating": "none - enclosed chamber, passive heat only",
}
foss = copy.deepcopy(k1_foss_open)
cons = {
    "verdict": "Tom's Hardware 4.5/5: 'a fantastic Core XY speed demon with a big 300 x 300 x 300 mm build area and AI sensors to prevent failed prints'; TechRadar 4.6/5: 'an impressive blend of innovation, speed, and quality, although not all features are yet firing at their full potential.' It adds a 300 mm cube, LiDAR first-layer sensing and Ethernet over the K1C, but has no active chamber heater and review units drew criticism for the filament path and clumsy use of Klipper.",
    "strengths": [
        "300 x 300 x 300 mm enclosed CoreXY, 600 mm/s / 20 000 mm/s2, 300 C nozzle",
        "AI camera plus LiDAR first-layer sensing; failure/foreign-object detection",
        "Wi-Fi and Ethernet; 4.3-inch touchscreen; camera standard",
        "Klipper firmware with official root on pre-2025 hardware",
        "Cheaper than the K2 Pro while offering the same 300 mm cube (but no chamber heater)",
    ],
    "complaints": [
        "Terrible filament path (Tom's Hardware)",
        "Clumsy use of Klipper (Tom's Hardware)",
        "Requires glue stick (Tom's Hardware)",
        "No active chamber heater - ABS/ASA warp risk",
        "Heavy at 18 kg; extruder, hotend and sensor failures reported by owners/retailer reviews",
        "2025 revision loses official root",
    ],
    "rating": 4.95,
    "rating_count": 22,
    "sources": [
        "https://www.tomshardware.com/reviews/creality-k1-max",
        "https://techradar.com/reviews/creality-k1-max",
        "https://wiki.nadinmacht.de/en/3d-printing/printers/creality-k1-max",
        "https://botland.com.pl/drukarki-3d-creality-k/23141-drukarka-3d-creality-k1-max-6971636403128.html",
    ],
}
maint = copy.deepcopy(k1_maint)
maint["typical_issues"].extend([
    "LiDAR/first-layer sensor failures; keep the bed and lens clean",
    "Enclosed top/door heat soak on PLA: open the lid and keep the enclosure fan on",
])
notes = ("Botland sells the pre-2025 K1 Max at 2549 zl in stock. The K1 Max 2025 revision (CFS-ready, official root removed) was seen at 2079 zl "
         "(centrumpapieru.pl, 3-day availability) and 2329.53 zl (Media Expert, in stock); the pre-2025 Media Expert listing is 2049 zl. "
         "K1 Max has no active chamber heater - a K2 Pro at 2799 zl is the cheapest new machine with a 60 C chamber.")
data.append(row("Creality K1 Max", 2549, [
    "https://botland.com.pl/drukarki-3d-creality-k/23141-drukarka-3d-creality-k1-max-6971636403128.html",
    "https://centrumpapieru.pl/produkt/26053/drukarka-3d-creality-k1-max-2025",
    "https://www.mediaexpert.pl/komputery-i-tablety/drukarki-i-urzadzenia-biurowe/drukarki-3d/drukarka-3d-creality-k1-max-2025",
], "Botland.pl", True, specs, foss, cons, maint, notes))

# 4. K1 SE
specs = {
    "build_mm": [220, 220, 250],
    "kinematics": "CoreXY",
    "enclosed": False,
    "max_speed_mm_s": 600,
    "max_accel": 20000,
    "bed_temp_c": 100,
    "nozzle_temp_c": 300,
    "nozzle_mm": 0.4,
    "multicolor": "optional CFS + K1-series upgrade kit (not included)",
    "camera": False,
    "auto_leveling": True,
    "noise_db": None,
    "weight_kg": 10.24,
    "power_w": 350,
    "connectivity": "Wi-Fi 2.4 GHz, USB drive; no Ethernet",
    "screen": "4.3\" colour touchscreen",
    "chamber_heating": None,
}
foss = copy.deepcopy(k1_foss_open)
foss["sources"].append("https://printer-hub.com/posts/creality-k1-se-known-issues")
foss["repairability_openness"] = (
    "High: open frame gives easy access to the extruder and hotend; tri-metal quick-swap nozzle, belts, fans and PEI plate are standard K1-series spares. "
    "Botland is the official PL distributor. CFS upgrade kit fits K1 SE with integrated nozzle. No enclosure panels, door or lid to remove."
)
cons = {
    "verdict": "3DWithUs scored the K1 SE 4.7/5: 'a vastly improved version of the original K1 minus the exclusion items' - same 600 mm/s CoreXY motion, improved extruder and quick-swap tri-metal nozzle, but no side panels, door, lid, side/rear fans or AI camera. The reviewer calls it a prominent budget contender for PLA, PETG and TPU; the omissions make it unsuitable for ABS/ASA out of the box.",
    "strengths": [
        "Fast 600 mm/s / 20 000 mm/s2 CoreXY motion at the bottom of the K1 price range",
        "Excellent print quality and improved extruder (3DWithUs)",
        "Quick-swap tri-metal nozzle and easy-open frame",
        "Light at 10.24 kg; straightforward 3-minute assembly and touch UI",
        "Optional AI camera and optional enclosure panels can be added",
    ],
    "complaints": [
        "No full enclosure - ABS/ASA warp; side and rear fans are omitted",
        "AI camera is not included (optional add-on)",
        "Discontinued by Creality; remaining stock is clearance",
        "K1-series heat creep/clog reports apply, though the open frame runs cooler",
        "No camera means no spaghetti detection or timelapse out of the box",
    ],
    "rating": None,
    "rating_count": None,
    "sources": [
        "https://3dwithus.com/creality-k1-se-review-3d-printer-testing",
        "https://www.creality.com/products/creality-k1-se-3d-printer",
        "https://makers101.com/creality-root-disclaimer-explained",
        "https://printer-hub.com/posts/creality-k1-se-known-issues",
        "https://tagdip.pl/p/425998/drukarka-3d-creality-k1-se-wi-fi",
    ],
}
maint = copy.deepcopy(k1_maint)
maint["level"] = "low"
maint["typical_issues"] = [
    "Nozzle clogs / heat creep on long PLA prints; open frame runs cooler than K1C but the hotend is the same family",
    "Dust and drafts on the open frame; print a lid/door/enclosure if you need ABS/ASA",
    "Filament path friction and PTFE coupling wear",
    "Manual belt tension; rail lubrication",
    "Camera must be added separately if you want monitoring",
]
notes = ("Creality's product page marks the K1 SE discontinued; Media Expert still lists it at 1788.41 zl (TagDip tracks it in stock, 1 of 2 shops) and Ceneo at 1795.20 zl. "
         "It is more expensive than the newer, enclosed K1C 2025 at 1490 zl, so only buy it if you specifically want the open frame/light weight. "
         "K1 (2023) is gone from new retail in PL.")
data.append(row("Creality K1 SE", 1788.41, [
    "https://tagdip.pl/p/425998/drukarka-3d-creality-k1-se-wi-fi",
    "https://www.mediaexpert.pl/komputery-i-tablety/drukarki-i-urzadzenia-biurowe/drukarki-3d/drukarka-3d-creality-k1-se-wi-fi",
    "https://www.ceneo.pl/173931576",
], "Media Expert", True, specs, foss, cons, maint, notes))

# 5. K2
specs = {
    "build_mm": [260, 260, 260],
    "kinematics": "CoreXY (step-servo motors on X/Y and extruder)",
    "enclosed": True,
    "max_speed_mm_s": 600,
    "max_accel": 20000,
    "bed_temp_c": 100,
    "nozzle_temp_c": 300,
    "nozzle_mm": 0.4,
    "multicolor": "optional CFS (not included); 4 slots per CFS, up to 4 units / 16 colours",
    "camera": True,
    "auto_leveling": True,
    "noise_db": 45,
    "weight_kg": 18.3,
    "power_w": 1350,
    "connectivity": "Wi-Fi 2.4 GHz, USB drive, Creality 485 (CFS); no Ethernet",
    "screen": "4\" colour touchscreen",
    "chamber_heating": "none - enclosed chamber, no active heater (bed heat only)",
}
foss = copy.deepcopy(k2_foss)
cons = copy.deepcopy(k2_consensus)
maint = copy.deepcopy(k2_maint)
maint["typical_issues"] = [x for x in maint["typical_issues"] if "CFS" not in x and "Buffer" not in x and "filament-sensor" not in x] + [
    "CFS wear applies if a CFS is added later: PTFE tubes, 5-way hub, feed gears and buffer",
]
maint["consumables"] = [x for x in maint["consumables"] if "CFS" not in x and "desiccant" not in x] + ["CFS consumables if added later"]
notes = ("Non-Combo: printer only, CFS not included (optional). K2 has no active chamber heater - Polish shop descriptions sometimes wrongly claim one; "
         "only K2 Pro / K2 Plus heat the chamber. Botland 1699 zl in stock (19 units). K2 Combo (with CFS) is already in the main dataset at 2139 zl.")
data.append(row("Creality K2", 1699, [
    "https://botland.com.pl/drukarki-3d-creality-k/27129-drukarka-3d-creality-k2.html",
], "Botland.pl", True, specs, foss, cons, maint, notes))

# 6. K2 Pro
specs = {
    "build_mm": [300, 300, 300],
    "kinematics": "CoreXY (step-servo motors on X/Y and extruder)",
    "enclosed": True,
    "max_speed_mm_s": 600,
    "max_accel": 20000,
    "bed_temp_c": 110,
    "nozzle_temp_c": 300,
    "nozzle_mm": 0.4,
    "multicolor": "optional CFS (not included); 4 slots per CFS, up to 4 units / 16 colours",
    "camera": True,
    "auto_leveling": True,
    "noise_db": None,
    "weight_kg": 23.7,
    "power_w": 1300,
    "connectivity": "Wi-Fi 2.4 GHz, RJ45 Ethernet, USB drive, Creality 485 (CFS)",
    "screen": "4\" colour touchscreen",
    "chamber_heating": "active, up to 60 °C",
}
foss = copy.deepcopy(k2_foss)
cons = copy.deepcopy(k2_pro_consensus)
maint = copy.deepcopy(k2_pro_maint)
notes = ("Non-Combo: printer only, CFS not included. Botland 2799 zl in stock. Same 300 mm platform as the K2 Pro Combo (3289 zl) which adds a 4-slot CFS - "
         "at these prices the Combo is only 490 zl more, so it is better value if you want multicolour. K2 Plus (350 mm) is 4459 zl.")
data.append(row("Creality K2 Pro", 2799, [
    "https://botland.com.pl/drukarki-3d-creality-k/27131-drukarka-3d-creality-k2-pro-6977726810197.html",
], "Botland.pl", True, specs, foss, cons, maint, notes))

# 7. K2 Pro Combo
specs = {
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
    "chamber_heating": "active, up to 60 °C",
}
foss = copy.deepcopy(k2_foss)
foss["klipper_or_firmware"] = (
    "Runs Klipper (Creality OS). GPL-3.0 source at CrealityOfficial/K2_Series_Klipper, but again with compiled binary modules for the nozzle probe, CFS and closed-loop stepper bus and a lagging release cadence. "
    "Root SSH is officially exposed from the touchscreen (Settings > Root account information); HelixScreen reports K2 Pro confirmed running a custom screen build. "
    "K2-OpenKlipper's mainline-Klipper port is developed on the K2/K2 Combo and lists K2 Pro (F012) as untested - the installer refuses it without force."
)
foss["repairability_openness"] = (
    "Good. Steel nozzle, quick-swap hotend, replaceable CFS modules/hub/buffer, dual cameras, easy-access toolhead; Botland keeps PL stock and service. "
    "Mainboard and chamber heater access needs panel removal on the enclosed body."
)
cons = copy.deepcopy(k2_pro_combo_consensus)
maint = copy.deepcopy(k2_pro_maint)
notes = ("Price verified 20 Dec 2026: al.to 3289 zl in stock; Botland 3349 zl on backorder (schema BackOrder); 3DJake 3510 zl in stock. "
         "The main dataset already has this model at 3289 zl; it is repeated here because the brief asks to verify the Botland 3349 vs 3289 elsewhere. "
         "K2 Plus (4459 zl) is now inside the 5000 zl budget, so the Combo is no longer the top of the range.")
data.append(row("Creality K2 Pro Combo", 3289, [
    "http://www.al.to/p/1502205-drukarka-3d-creality-k2-pro-combo.html",
    "https://botland.com.pl/drukarki-3d-creality-k/27132-drukarka-3d-creality-k2-pro-combo-6977726810272.html",
    "https://www.3djake.pl/drukarki-3d-i-akcesoria-od-creality/k2-pro-combo",
], "al.to (x-kom group)", True, specs, foss, cons, maint, notes))

# 8. K2 Plus
specs = {
    "build_mm": [350, 350, 350],
    "kinematics": "CoreXY (step-servo motors on X/Y/Z and extruder)",
    "enclosed": True,
    "max_speed_mm_s": 600,
    "max_accel": 30000,
    "bed_temp_c": 120,
    "nozzle_temp_c": 350,
    "nozzle_mm": 0.4,
    "multicolor": "optional CFS (not included); 4 slots per CFS, up to 4 units / 16 colours",
    "camera": True,
    "auto_leveling": True,
    "noise_db": None,
    "weight_kg": 35.0,
    "power_w": 1200,
    "connectivity": "Wi-Fi 2.4/5 GHz, RJ45 Ethernet, USB drive, Creality 485 (CFS)",
    "screen": "4.3\" colour touchscreen",
    "chamber_heating": "active, up to 60 °C",
}
foss = copy.deepcopy(k2_foss)
cons = copy.deepcopy(k2_plus_consensus)
maint = copy.deepcopy(k2_plus_maint)
maint["typical_issues"] = [x for x in maint["typical_issues"] if "CFS" not in x and "Filament-cutter" not in x]
maint["consumables"] = [x for x in maint["consumables"] if "CFS" not in x and "cutter" not in x]
notes = ("Non-Combo: printer only, no CFS. Botland 4459 zl in stock. 350 x 350 x 350 mm, 35 kg, 60 C chamber, 350 C nozzle, 120 C bed - "
         "the largest K-series under 5000 zl. Most published reviews are of the Combo; the non-Combo is the same printer with CFS optional.")
data.append(row("Creality K2 Plus", 4459, [
    "https://botland.com.pl/drukarki-3d-creality-k/27170-drukarka-3d-creality-k2-plus-6971636403371.html",
], "Botland.pl", True, specs, foss, cons, maint, notes))

# 9. K2 Plus Combo
specs = {
    "build_mm": [350, 350, 350],
    "kinematics": "CoreXY (step-servo motors on X/Y/Z and extruder)",
    "enclosed": True,
    "max_speed_mm_s": 600,
    "max_accel": 30000,
    "bed_temp_c": 120,
    "nozzle_temp_c": 350,
    "nozzle_mm": 0.4,
    "multicolor": "CFS: 4 slots included, up to 4 units / 16 colours; RFID, no active drying",
    "camera": True,
    "auto_leveling": True,
    "noise_db": None,
    "weight_kg": 35.0,
    "power_w": 1200,
    "connectivity": "Wi-Fi 2.4/5 GHz, RJ45 Ethernet, USB drive, Creality 485 (CFS)",
    "screen": "4.3\" colour touchscreen",
    "chamber_heating": "active, up to 60 °C",
}
foss = copy.deepcopy(k2_foss)
cons = copy.deepcopy(k2_plus_combo_consensus)
maint = copy.deepcopy(k2_plus_maint)
notes = ("Botland 4579 zl is a backorder price (schema.org/BackOrder); Media Expert lists 4699 zl and Neonet 4599 zl as in stock. "
         "Filament24's apparent 4532.52 zl is the net-of-VAT figure - the gross price on the page is 5575 zl. "
         "CFS included (4 slots, up to 16 colours with four units).")
data.append(row("Creality K2 Plus Combo", 4579, [
    "https://botland.com.pl/drukarki-3d-creality-k/25252-drukarka-3d-creality-k2-plus-combo-6971636405719.html",
    "https://www.mediaexpert.pl/komputery-i-tablety/drukarki-i-urzadzenia-biurowe/drukarki-3d/drukarka-3d-creality-k2-plus-combo-wi-fi",
], "Botland.pl", False, specs, foss, cons, maint, notes))

# 10. K3
specs = {
    "build_mm": [260, 260, 260],
    "kinematics": "CoreXY with KliTek 4-nozzle tool changer (nozzle swap, not filament swap)",
    "enclosed": False,
    "max_speed_mm_s": 500,
    "max_accel": 20000,
    "bed_temp_c": 100,
    "nozzle_temp_c": 300,
    "nozzle_mm": 0.4,
    "multicolor": "4-colour/4-material via KliTek 4-nozzle changer and CFS Nano; 4 spools and four 0.4 mm nozzles included; no 16-colour expansion",
    "camera": True,
    "auto_leveling": True,
    "noise_db": None,
    "weight_kg": 22.0,
    "power_w": 950,
    "connectivity": "Wi-Fi 2.4 GHz, USB drive, Creality Cloud; no Ethernet",
    "screen": "3.97\" LCD touchscreen",
    "chamber_heating": None,
}
foss = copy.deepcopy(k3_foss)
cons = copy.deepcopy(k3_consensus)
maint = copy.deepcopy(k3_maint)
notes = ("New KliTek four-nozzle tool changer (shipping 2026). Botland 3499 zl in stock. 260 mm cube, open frame (top cover optional), 500 mm/s, "
         "4 x 0.4 mm nozzles and CFS Nano included. Tom's Hardware reviewed it in Nov 2026 at 4.0/5 and criticised the launch-time absence of the top hat/enclosure and TPU kit. "
         "It is the only K-series here that is not enclosed and not 600 mm/s.")
data.append(row("Creality K3", 3499, [
    "https://botland.com.pl/drukarki-3d-creality-k/29694-drukarka-3d-creality-k3.html",
    "https://www.creality.com/products/k3",
], "Botland.pl", True, specs, foss, cons, maint, notes))

os.makedirs(os.path.dirname(OUT), exist_ok=True)
json.dump(data, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", OUT, len(data), "models")
for d in data:
    print(f"  {d['model']:<24} {d['price_pln']:>7} zl  {d['shop']:<26} stock={d['in_stock_pl']}")
