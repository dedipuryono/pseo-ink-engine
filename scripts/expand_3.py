
import json, re

EXTRA_3 = [
    ("DYMO", "LabelWriter 450", "Direct Thermal Label", "30252 Address / 30336 Multi-Purpose Labels", "Permanent Thermal Printhead", 350, "Pre-DRM model; works seamlessly with third-party 30252 and 4x6 thermal label rolls without chip checks."),
    ("DYMO", "LabelWriter 4XL", "Direct Thermal Label", "1744907 4x6 Shipping Labels", "Permanent Thermal Printhead", 220, "Industry-standard 4x6 e-commerce labeler; accepts all generic 1744907 direct thermal rolls."),
    ("DYMO", "LabelWriter 550", "Direct Thermal Label", "LW 30252 RFID-Chipped Labels", "Permanent Thermal Printhead", 350, "Strict RFID chip lock: only genuine DYMO LW rolls with built-in RFID tags will feed."),
    ("DYMO", "LabelWriter 5XL", "Direct Thermal Label", "LW 1744907 4x6 RFID Labels", "Permanent Thermal Printhead", 220, "4x6 shipping labeler with mandatory RFID detection; standard non-RFID rolls will be rejected."),
    ("Rollo", "USB Label Printer X1038", "Direct Thermal Label", "4x6 Direct Thermal Fanfold or Roll Labels", "Permanent Thermal Printhead", 500, "Zero chip or brand lock; compatible with any standard 4x6 direct thermal labels."),
    ("Rollo", "Wireless Label Printer X1040", "Direct Thermal Label", "4x6 Direct Thermal Fanfold or Roll Labels", "Permanent Thermal Printhead", 500, "AirPrint & Wi-Fi 4x6 labeler; accepts Rollo branded or third-party 4x6 thermal labels freely."),
    ("Zebra", "ZD421", "Direct Thermal Label", "4x6 Direct Thermal Labels (1-inch Core)", "Replaceable Thermal Printhead", 450, "Enterprise desktop labeler; supports standard 4x6 direct thermal rolls without proprietary DRM."),
    ("Zebra", "GK420d", "Direct Thermal Label", "4x6 Direct Thermal Labels (1-inch Core)", "Replaceable Thermal Printhead", 450, "Workhorse shipping label printer; uses ink-free direct thermal 4x6 rolls."),
    ("Zebra", "GX430t", "Thermal Transfer Label", "4x6 Labels + Wax/Resin Thermal Ribbon", "Replaceable Thermal Printhead", 900, "300 dpi thermal transfer printer; requires wax or resin ribbon when printing on non-thermal stock."),
    ("Zebra", "LP2844", "Direct Thermal Label", "4x6 Direct Thermal Labels (1-inch Core)", "Replaceable Thermal Printhead", 450, "Classic warehouse label printer; works with any generic 4x6 direct thermal roll."),
    ("MUNBYN", "ITPP941", "Direct Thermal Label", "4x6 Direct Thermal Shipping Labels", "Permanent Thermal Printhead", 500, "Amazon/Shopify seller favorite; ink-free and compatible with any 4x6 thermal label stack."),
    ("Brother", "QL-800", "Direct Thermal Label", "DK-2205 Continuous / DK-1201 Address", "Permanent Thermal Printhead", 400, "Drop-in spool guide system; third-party DK-2205 rolls must include the plastic spool frame."),
    ("Brother", "QL-820NWB", "Direct Thermal Label", "DK-2205 Continuous / DK-2251 Red-Black", "Permanent Thermal Printhead", 400, "Networked labeler; supports two-color red/black printing exclusively with genuine DK-2251 rolls."),
    ("Brother", "QL-1100", "Direct Thermal Label", "DK-1241 4x6 Shipping Labels", "Permanent Thermal Printhead", 200, "Wide-format FBA/shipping labeler; buy compatible DK-1241 rolls pre-mounted on refillable cartridges."),
    ("Brother", "QL-1110NWB", "Direct Thermal Label", "DK-1241 4x6 Shipping Labels", "Permanent Thermal Printhead", 200, "Wireless 4-inch label printer; uses drop-in DK-1241 or DK-2243 continuous tape spools."),
    ("Canon", "SELPHY CP1500", "Dye-Sublimation Photo", "KP-108IN / RP-108 Color Ink & 4x6 Paper", "Permanent Thermal Dye Head", 108, "Proprietary dye-sublimation cassette; each KP-108IN box includes exact ribbon + 108 4x6 sheets."),
    ("Canon", "SELPHY CP1300", "Dye-Sublimation Photo", "KP-108IN / RP-108 Color Ink & 4x6 Paper", "Permanent Thermal Dye Head", 108, "Portable photo printer; uses identical KP-108IN or high-capacity RP-108 ink/paper sets."),
    ("Canon", "PIXMA PRO-200", "Color Photo Inkjet", "CLI-65 8-Color ChromaLife100+ Tanks", "Replaceable QY6-0090 Printhead", 850, "13x19 studio photo printer; uses 8 individual CLI-65 dye tanks including Gray and Light Gray."),
    ("Canon", "PIXMA iX6820", "Wide-Format Inkjet", "PGI-250XL Pigment Black + CLI-251XL CMYK", "Replaceable Printhead", 500, "13x19 wireless wide-format inkjet; chipped third-party PGI-250XL/CLI-251XL sets run reliably."),
    ("Epson", "EcoTank Pro ET-16650", "Wide-Format Ink Tank", "542 Pigment Ink Bottles (Black + CMY)", "Replaceable Maintenance Box", 7500, "13x19 wide-format Pro EcoTank; keyed 542 pigment bottles yield 7,500 black and 6,000 color pages."),
    ("Epson", "SureColor P700", "Color Photo Inkjet", "T46S 10-Color UltraChrome PRO10 Cartridges", "Permanent MicroPiezo AMC Head", 600, "13-inch gallery photo printer; uses 10 dedicated T46S pigment cartridges with no black-ink switching."),
    ("Brother", "HL-L5100DN", "Monochrome Laser", "TN880 (Super High-Yield) / TN850 / TN820", "DR820 Drum Unit", 12000, "Enterprise workgroup laser; TN880 prints 12,000 pages while DR820 drum lasts 30,000 pages."),
    ("Brother", "HL-L5210DN", "Monochrome Laser", "TN920XXL (Super High-Yield) / TN920XL / TN920", "DR920 Drum Unit", 11000, "2024+ enterprise laser; select chipped TN920XL (6K) or TN920XXL (11K) replacements."),
    ("Brother", "MFC-L5710DW", "Monochrome Laser", "TN920XXL (Super High-Yield) / TN920XL / TN920", "DR920 Drum Unit", 11000, "High-speed enterprise MFP; disable auto-firmware updates when running chipped TN920XXL toner."),
    ("Brother", "HL-L8260CDW", "Color Laser", "TN436 (Super High-Yield) / TN433 / TN431", "DR431CL Drum Unit", 6500, "Business color laser; TN436 yields 6,500 pages per color vs 1,800 on starter TN431.")
]

with open("data/ink_master.json", "r", encoding="utf-8") as f:
    records = json.load(f)

seen = {r["slug"] for r in records}
for brand, model, tech, oem_code, drum_note, page_yield, advisory in EXTRA_3:
    slug = re.sub(r"[^a-z0-9]+", "-", f"{brand}-{model}-toner-ink-replacement".lower()).strip("-")
    if slug in seen: continue
    seen.add(slug)
    clean_code = oem_code.split("(")[0].strip()
    records.append({"slug": slug, "brand": brand, "model": model, "full_name": f"{brand} {model}", "tech": tech, "oem_code": oem_code, "clean_code": clean_code, "drum_note": drum_note, "page_yield": page_yield, "advisory": advisory, "amazon_query": f"{brand} {clean_code} {model} replacement"})

with open("data/ink_master.json", "w", encoding="utf-8") as f:
    json.dump(records, f, indent=2)
print(f"Potongan 1 selesai. Total stok: {len(records)} model.")
