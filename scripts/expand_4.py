
import json, re

EXTRA_4 = [
    ("Xerox", "B230", "Monochrome Laser", "006R04400 (High-Yield) / 006R04399 (Standard)", "013R00691 Drum Unit", 3000, "Compact Xerox laser; verify third-party 006R04400 toner includes an updated smart chip."),
    ("Xerox", "B225", "Monochrome Laser", "006R04400 (High-Yield) / 006R04399 (Standard)", "013R00691 Drum Unit", 3000, "Wireless laser AIO; 006R04400 high-yield delivers 3,000 pages vs 1,200 on standard 006R04399."),
    ("Xerox", "B235", "Monochrome Laser", "006R04400 (High-Yield) / 006R04399 (Standard)", "013R00691 Drum Unit", 3000, "Duplex ADF MFP; separate 013R00691 imaging drum is rated for 12,000 pages."),
    ("Xerox", "C230", "Color Laser", "006R04391-04394 (High-Yield CMYK)", "013R00691 Imaging Kit", 3000, "Compact color laser; high-yield CMYK set delivers 3,000 black and 2,500 color pages."),
    ("Xerox", "C235", "Color Laser", "006R04391-04394 (High-Yield CMYK)", "013R00691 Imaging Kit", 3000, "Color laser MFP; choose chipped high-yield replacements over low-capacity standard cartridges."),
    ("Xerox", "VersaLink B400", "Monochrome Laser", "106R03584 (Extra High-Yield) / 106R03582", "101R00554 Drum Cartridge", 24600, "Departmental workhorse; 106R03584 extra-high-yield prints up to 24,600 pages."),
    ("Xerox", "VersaLink B405", "Monochrome Laser", "106R03584 (Extra High-Yield) / 106R03582", "101R00554 Drum Cartridge", 24600, "High-volume office MFP; 101R00554 drum cartridge lasts 65,000 pages."),
    ("Xerox", "VersaLink C400", "Color Laser", "106R03524-03527 (Extra High-Yield CMYK)", "108R01121 Imaging Unit", 10500, "Office color laser; extra-high-yield cartridges deliver 10,500 black and 8,000 color pages."),
    ("Xerox", "VersaLink C405", "Color Laser", "106R03524-03527 (Extra High-Yield CMYK)", "108R01121 Imaging Unit", 10500, "Enterprise color MFP; compatible chipped sets offer dramatic savings over OEM bundles."),
    ("Xerox", "Phaser 6510", "Color Laser", "106R03480 Black + 106R03690-03692 CMY", "108R01420 Drum Cartridge", 5500, "Popular SMB color printer; high-capacity black yields 5,500 pages and color yields 4,300 pages."),
    ("Xerox", "WorkCentre 6515", "Color Laser", "106R03480 Black + 106R03690-03692 CMY", "108R01420 Drum Cartridge", 5500, "All-in-one color laser; mature third-party chip support makes compatible sets reliable."),
    ("Xerox", "WorkCentre 3215", "Monochrome Laser", "106R02777 (Standard) / 106R02778 (Dual)", "101R00474 Drum Cartridge", 3000, "Compact SMB laser; uses separate 101R00474 drum rated at 10,000 pages."),
    ("Xerox", "WorkCentre 3225", "Monochrome Laser", "106R02777 (Standard) / 106R02778 (Dual)", "101R00474 Drum Cartridge", 3000, "Duplex wireless MFP; accepts chipped 106R02777 replacements cleanly."),
    ("Lexmark", "MS331dn", "Monochrome Laser", "55B1H00 (High-Yield) / 55B1000 (Standard)", "55B0ZA0 Imaging Unit", 15000, "SMB laser printer; 55B1H00 yields 15,000 pages vs 3,000 on standard 55B1000."),
    ("Lexmark", "MX331adn", "Monochrome Laser", "55B1H00 (High-Yield) / 55B1000 (Standard)", "55B0ZA0 Imaging Unit", 15000, "Compact office MFP; ensure compatible 55B1H00 cartridges include pre-installed smart chips."),
    ("Lexmark", "MS431dn", "Monochrome Laser", "55B1X00 (Extra High-Yield) / 55B1H00", "55B0ZA0 Imaging Unit", 20000, "High-speed office laser; 55B1X00 prints 20,000 pages while 55B0ZA0 imaging unit lasts 40,000."),
    ("Lexmark", "MX431adn", "Monochrome Laser", "55B1X00 (Extra High-Yield) / 55B1H00", "55B0ZA0 Imaging Unit", 20000, "Heavy-duty MFP; accepts 55B1000 (3K), 55B1H00 (15K), and 55B1X00 (20K) interchangeably."),
    ("Lexmark", "B2236dw", "Monochrome Laser", "B221H00 (High-Yield) / B221X00 (Extra)", "B220Z00 Imaging Unit", 6000, "Compact wireless laser; B221X00 extra-high-yield delivers 6,000 pages."),
    ("Lexmark", "MB2236adw", "Monochrome Laser", "B221H00 (High-Yield) / B221X00 (Extra)", "B220Z00 Imaging Unit", 6000, "Small-office AIO; separate B220Z00 imaging unit is rated for 12,000 pages."),
    ("Lexmark", "CS331dw", "Color Laser", "20N1HK0/C/M/Y (High-Yield CMYK)", "Integrated Imaging System", 4500, "Compact color laser; high-yield cartridges deliver 4,500 black and 4,500 color pages."),
    ("Lexmark", "CX331adwe", "Color Laser", "20N1HK0/C/M/Y (High-Yield CMYK)", "Integrated Imaging System", 4500, "Touchscreen color AIO; verify compatible 20N1H sets explicitly state pre-installed chips."),
    ("Lexmark", "C3224dw", "Color Laser", "C321HK0/C/M/Y (High-Yield CMYK)", "Integrated Imaging System", 3000, "Entry color laser; high-yield cartridges double the 1,500-page capacity of standard C3210 series."),
    ("Lexmark", "MC3224dwe", "Color Laser", "C321HK0/C/M/Y (High-Yield CMYK)", "Integrated Imaging System", 3000, "Color laser MFP; choose chipped C321H multipacks for plug-and-play installation."),
    ("Lexmark", "MS521dn", "Monochrome Laser", "56F1H00 (High-Yield) / 56F1X00 (Extra)", "56F0Z00 Imaging Unit", 20000, "Enterprise laser; 56F1X00 yields 20,000 pages and 56F0Z00 imaging unit lasts 60,000 pages."),
    ("Lexmark", "MX521ade", "Monochrome Laser", "56F1H00 (High-Yield) / 56F1X00 (Extra)", "56F0Z00 Imaging Unit", 20000, "Departmental MFP; supports 56F1000 (6K), 56F1H00 (15K), and 56F1X00 (20K) cartridges.")
]

with open("data/ink_master.json", "r", encoding="utf-8") as f:
    records = json.load(f)

seen = {r["slug"] for r in records}
for brand, model, tech, oem_code, drum_note, page_yield, advisory in EXTRA_4:
    slug = re.sub(r"[^a-z0-9]+", "-", f"{brand}-{model}-toner-ink-replacement".lower()).strip("-")
    if slug in seen: continue
    seen.add(slug)
    clean_code = oem_code.split("(")[0].strip()
    records.append({"slug": slug, "brand": brand, "model": model, "full_name": f"{brand} {model}", "tech": tech, "oem_code": oem_code, "clean_code": clean_code, "drum_note": drum_note, "page_yield": page_yield, "advisory": advisory, "amazon_query": f"{brand} {clean_code} {model} replacement"})

with open("data/ink_master.json", "w", encoding="utf-8") as f:
    json.dump(records, f, indent=2)
print(f"Potongan 2 selesai. Total stok: {len(records)} model.")
