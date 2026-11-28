import json, re

EXTRA_2 = [
    ("Canon", "imageCLASS MF465dw", "Monochrome Laser", "070H (High-Yield) / 070 (Standard)", "Integrated Drum & Toner", 10200, "2024+ Canon office laser MFP; 070H delivers 10,200 pages vs 3,000 on standard 070."),
    ("Canon", "imageCLASS LBP246dw", "Monochrome Laser", "070H (High-Yield) / 070 (Standard)", "Integrated Drum & Toner", 10200, "42 ppm single-function laser; choose chipped 070H replacements for seamless toner level tracking."),
    ("Canon", "imageCLASS MF273dw", "Monochrome Laser", "071H (High-Yield) / 071 (Standard)", "Integrated Drum & Toner", 2500, "Compact home-office laser AIO; 071H more than doubles the 1,200-page capacity of standard 071."),
    ("Canon", "imageCLASS MF275dw", "Monochrome Laser", "071H (High-Yield) / 071 (Standard)", "Integrated Drum & Toner", 2500, "ADF + fax compact laser; compatible 071H cartridges require pre-installed IC chips."),
    ("Canon", "imageCLASS LBP122dw", "Monochrome Laser", "071H (High-Yield) / 071 (Standard)", "Integrated Drum & Toner", 2500, "Entry wireless Canon laser; uses 071 / 071H all-in-one drum-and-toner cartridges."),
    ("Canon", "imageCLASS MF264dw II", "Monochrome Laser", "051H (High-Yield) / 051 (Standard)", "051 Drum Unit", 4100, "Uses separate 051 Drum Unit (23,000 pages) and 051H toner (4,100 pages)."),
    ("Canon", "imageCLASS MF267dw II", "Monochrome Laser", "051H (High-Yield) / 051 (Standard)", "051 Drum Unit", 4100, "Separate drum and toner architecture; compatible 051H works reliably without chip blocks."),
    ("Canon", "imageCLASS MF656Cdw", "Color Laser", "067H (High-Yield) / 067 (Standard)", "Integrated Drum & Toner", 3130, "Popular color laser MFP; 067H yields 3,130 black and 2,350 color pages with chipped replacements."),
    ("Canon", "imageCLASS MF654Cdw", "Color Laser", "067H (High-Yield) / 067 (Standard)", "Integrated Drum & Toner", 3130, "Simplex-ADF sibling to MF656Cdw; takes identical 067 / 067H cartridges."),
    ("Canon", "imageCLASS LBP632Cdw", "Color Laser", "067H (High-Yield) / 067 (Standard)", "Integrated Drum & Toner", 3130, "Single-function color laser; 067H more than doubles black yield over standard 067 (1,350 pages)."),
    ("Canon", "imageCLASS MF753Cdw", "Color Laser", "069H (High-Yield) / 069 (Standard)", "Integrated Drum & Toner", 7600, "35 ppm color laser MFP; 069H yields 7,600 black and 5,500 color pages."),
    ("Canon", "imageCLASS MF751Cdw", "Color Laser", "069H (High-Yield) / 069 (Standard)", "Integrated Drum & Toner", 7600, "High-volume color MFP; ensure third-party 069H cartridges include pre-installed smart chips."),
    ("Canon", "PIXMA TS3520", "Color Inkjet", "PG-275XL (Black) / CL-276XL (Color)", "Printhead Built Into Cartridge", 400, "Entry wireless PIXMA; hold Stop/Reset button for 5 seconds if remanufactured XL cartridges show low ink."),
    ("Canon", "PIXMA TS3720", "Color Inkjet", "PG-275XL (Black) / CL-276XL (Color)", "Printhead Built Into Cartridge", 400, "2024+ entry PIXMA; PG-275XL delivers 400 pages vs 180 on standard PG-275."),
    ("Canon", "PIXMA TR8620a", "Color Inkjet", "PGI-280XXL / CLI-281XXL (5-Color)", "Permanent Printhead", 600, "5-ink home office & photo AIO; XXL tanks provide highest capacity per slot."),
    ("Canon", "PIXMA G6020 MegaTank", "Refillable Ink Tank", "GI-20 Pigment Black + GI-20 CMY Bottles", "Integrated Printheads", 6000, "Auto-duplex MegaTank; GI-20 black bottle prints up to 6,000 pages (8,300 in Economy mode)."),
    ("Canon", "MAXIFY GX2020 MegaTank", "Refillable Ink Tank", "GI-25 Pigment Black + GI-25 CMY Bottles", "Replaceable MC-G05 Maintenance Cartridge", 3000, "4-color all-pigment business MegaTank; water-resistant text on plain paper."),
    ("Epson", "EcoTank ET-2800", "Refillable Ink Tank", "522 Ink Bottles (Black + CMY)", "Integrated EcoTank Head", 4500, "Entry wireless EcoTank; keyed 522 bottles yield 4,500 black and 7,500 color pages."),
    ("Epson", "EcoTank ET-2803", "Refillable Ink Tank", "522 Ink Bottles (Black + CMY)", "Integrated EcoTank Head", 4500, "Retail variant of ET-2800; takes identical Epson 522 auto-stop ink bottles."),
    ("Epson", "EcoTank ET-2400", "Refillable Ink Tank", "522 Ink Bottles (Black + CMY)", "Integrated EcoTank Head", 4500, "Button-panel EcoTank; uses 522 ink bottles with zero cartridge chip restrictions."),
    ("Epson", "EcoTank ET-4800", "Refillable Ink Tank", "522 Ink Bottles (Black + CMY)", "Integrated EcoTank Head", 4500, "ADF + Ethernet entry EcoTank; uses 522 ink bottles (4,500 black / 7,500 color yield)."),
    ("Epson", "EcoTank ET-2980", "Refillable Ink Tank", "502 Ink Bottles (Black + CMY)", "Replaceable Maintenance Box", 7500, "2025+ auto-duplex EcoTank; upgraded 502 bottle system delivers 7,500 black pages per fill."),
    ("Epson", "EcoTank ET-3950", "Refillable Ink Tank", "502 Ink Bottles (Black + CMY)", "Replaceable Maintenance Box", 7500, "Next-gen office EcoTank; features user-replaceable maintenance box and 502 high-yield bottles."),
    ("Epson", "EcoTank ET-4950", "Refillable Ink Tank", "502 Ink Bottles (Black + CMY)", "Replaceable Maintenance Box", 7500, "Flagship home-office EcoTank; uses keyed 502 ink bottles for ultra-low per-page printing."),
    ("Epson", "EcoTank ET-5850", "Refillable Ink Tank", "542 Pigment Ink Bottles (Black + CMY)", "Replaceable Maintenance Box", 7500, "All-pigment Pro EcoTank; 542 bottles yield 7,500 black and 6,000 color smudge-proof pages."),
    ("Epson", "EcoTank ET-8550", "Refillable Ink Tank", "552 6-Color Ink Bottles (BK/PB/C/M/Y/GY)", "Replaceable Maintenance Box", 6200, "13x19 wide-format 6-color photo EcoTank; uses dedicated 552 dye/pigment bottle set."),
    ("Epson", "WorkForce Pro WF-4820", "Color Inkjet", "822XL (High-Yield) / 822 (Standard)", "PrecisionCore Permanent Printhead", 1100, "Single-tray sibling to WF-4830; disable Epson firmware updates before using third-party 822XL."),
    ("Epson", "WorkForce Pro WF-7820", "Wide-Format Inkjet", "812XL (High-Yield) / 812 (Standard)", "PrecisionCore Permanent Printhead", 1100, "Single-tray 13x19 wide-format AIO; 812XL pigment cartridges deliver sharp CAD and graphics."),
    ("Epson", "WorkForce WF-2930", "Color Inkjet", "232XL (High-Yield) / 232 (Standard)", "MicroPiezo Printhead", 380, "Compact home-office AIO; 232XL black yields 380 pages vs 150 on standard 232."),
    ("Epson", "WorkForce WF-2950", "Color Inkjet", "232XL (High-Yield) / 232 (Standard)", "MicroPiezo Printhead", 380, "Auto-duplex compact WorkForce; turn off automatic firmware updates to keep 232XL compatibles working."),
    ("Epson", "Expression Home XP-5200", "Color Inkjet", "222XL (High-Yield) / 222 (Standard)", "MicroPiezo Printhead", 550, "Auto-duplex home inkjet; 222XL black prints 550 pages vs 210 on standard 222."),
    ("Epson", "Expression Photo XP-8700", "Color Inkjet", "312XL 6-Color Cartridges", "MicroPiezo Photo Printhead", 500, "6-color Claria Photo HD printer; replace individual color cartridges as each depletes."),
    ("Epson", "WorkForce Pro WF-C5890", "Color Inkjet", "T11A / T11B High-Capacity Ink Packs", "Replaceable Maintenance Box", 5000, "Replaceable Ink Pack System (RIPS); T11B packs deliver up to 10,000 black pages per pack.")
]

with open("data/ink_master.json", "r", encoding="utf-8") as f:
    records = json.load(f)

seen = {r["slug"] for r in records}
for brand, model, tech, oem_code, drum_note, page_yield, advisory in EXTRA_2:
    slug = re.sub(r'[^a-z0-9]+', '-', f"{brand}-{model}-toner-ink-replacement".lower()).strip('-')
    if slug in seen: continue
    seen.add(slug)
    clean_code = oem_code.split('(')[0].strip()
    records.append({"slug": slug, "brand": brand, "model": model, "full_name": f"{brand} {model}", "tech": tech, "oem_code": oem_code, "clean_code": clean_code, "drum_note": drum_note, "page_yield": page_yield, "advisory": advisory, "amazon_query": f"{brand} {clean_code} {model} replacement"})

with open("data/ink_master.json", "w", encoding="utf-8") as f:
    json.dump(records, f, indent=2)
print(f"Bagian 2 selesai. Total stok lengkap: {len(records)} model.")