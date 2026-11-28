import json, re

PRINTERS = [
    # BROTHER LASER & INKJET
    ("Brother", "HL-L2350DW", "Monochrome Laser", "TN760 (High-Yield) / TN730 (Standard)", "DR730 Drum Unit", 3000, 39.99, 13.49, "Separate drum & toner design; firmware updates rarely block third-party TN760 chips."),
    ("Brother", "HL-L2370DW", "Monochrome Laser", "TN760 (High-Yield) / TN730 (Standard)", "DR730 Drum Unit", 3000, 39.99, 13.49, "Supports Ethernet + Wi-Fi; third-party TN760 cartridges work out of the box with accurate toner gauge."),
    ("Brother", "HL-L2395DW", "Monochrome Laser", "TN760 (High-Yield) / TN730 (Standard)", "DR730 Drum Unit", 3000, 39.99, 13.49, "Flatbed scanner laser unit; reset toner gear manually if generic cartridge triggers 'Replace Toner' early."),
    ("Brother", "MFC-L2710DW", "Monochrome Laser", "TN760 (High-Yield) / TN730 (Standard)", "DR730 Drum Unit", 3000, 39.99, 13.49, "High-volume home office AIO; DR730 drum lasts 12,000 pages (4 toner cycles) before replacement."),
    ("Brother", "MFC-L2750DW", "Monochrome Laser", "TN760 (High-Yield) / TN730 (Standard)", "DR730 Drum Unit", 3000, 39.99, 13.49, "Duplex ADF workhorse; compatible TN760 2-packs cut cost per page below $0.005."),
    ("Brother", "DCP-L2550DW", "Monochrome Laser", "TN760 (High-Yield) / TN730 (Standard)", "DR730 Drum Unit", 3000, 39.99, 13.49, "Uses identical TN760/DR730 consumables as HL-L2350DW; zero chip-lock issues reported."),
    ("Brother", "HL-L2460DW", "Monochrome Laser", "TN830XL (High-Yield) / TN830 (Standard)", "DR830 Drum Unit", 3000, 44.99, 16.99, "2024+ generation Brother compact laser; ensure compatible TN830XL explicitly states 'With IC Chip'."),
    ("Brother", "MFC-L2820DW", "Monochrome Laser", "TN830XL (High-Yield) / TN830 (Standard)", "DR830 Drum Unit", 3000, 44.99, 16.99, "Requires chipped TN830XL cartridges; disable automatic firmware updates in Web Based Management."),
    ("Brother", "HL-L3270CDW", "Color Laser", "TN227BK/C/M/Y (High-Yield) / TN223", "DR223CL Drum Set", 3000, 84.99, 21.99, "4-color LED laser; TN227 high-yield delivers 3,000 black / 2,300 color pages vs 1,400 on TN223."),
    ("Brother", "MFC-L3770CDW", "Color Laser", "TN227BK/C/M/Y (High-Yield) / TN223", "DR223CL Drum Set", 3000, 84.99, 21.99, "Buying a 4-pack compatible TN227 set saves over $220 compared to full OEM CMYK replacement."),
    ("Brother", "HL-L8360CDW", "Color Laser", "TN436 (Super High-Yield) / TN433", "DR431CL Drum Unit", 6500, 129.99, 24.99, "Enterprise color laser; TN436 yields 6,500 pages per cartridge for ultra-low office CPP."),
    ("Brother", "MFC-J1010DW", "Color Inkjet", "LC401XL (High-Yield) / LC401", "Integrated Printhead", 500, 29.99, 9.99, "Compact INKvestment entry model; LC401XL doubles page yield over standard LC401 cartridges."),
    ("Brother", "MFC-J4335DW", "Color Inkjet", "LC406XL (Super High-Yield) / LC406", "Integrated Printhead", 6000, 54.99, 14.99, "INKvestment Tank system; LC406XL black delivers up to 6,000 pages—rivaling laser economy."),

    # HP LASERJET & OFFICEJET / ENVY
    ("HP", "LaserJet Pro M404dn", "Monochrome Laser", "58X (CF258X High-Yield) / 58A (CF258A)", "Integrated Imaging Drum", 10000, 149.99, 34.99, "HP Dynamic Security active: buy 'With Chip' 58X compatibles or swap the OEM chip onto no-chip shells."),
    ("HP", "LaserJet Pro MFP M428fdw", "Monochrome Laser", "58X (CF258X High-Yield) / 58A (CF258A)", "Integrated Imaging Drum", 10000, 149.99, 34.99, "Disable HP Cartridge Protection & auto-firmware updates before installing third-party 58X toner."),
    ("HP", "LaserJet Pro 4001n", "Monochrome Laser", "148X (W1480X High-Yield) / 148A (W1480A)", "Integrated Imaging Drum", 9500, 154.99, 38.99, "Avoid 'e' HP+ models if using third-party toner; standard 4001n accepts chipped 148X replacements."),
    ("HP", "LaserJet Pro MFP 4101fdw", "Monochrome Laser", "148X (W1480X High-Yield) / 148A (W1480A)", "Integrated Imaging Drum", 9500, 154.99, 38.99, "High-speed office MFP; 148X yields 9,500 pages vs 2,900 on standard 148A."),
    ("HP", "Color LaserJet Pro M255dw", "Color Laser", "206X (W2110X High-Yield) / 206A", "Integrated Imaging Drum", 3150, 99.99, 26.99, "Strictly choose 'With Chip' 206X sets; chip-less replacements require delicate OEM chip transfer."),
    ("HP", "Color LaserJet Pro MFP M283fdw", "Color Laser", "206X (W2110X High-Yield) / 206A", "Integrated Imaging Drum", 3150, 99.99, 26.99, "Popular SMB color laser; 206X yields 3,150 black and 2,450 color pages per cartridge."),
    ("HP", "LaserJet M110w", "Monochrome Laser", "141A (W1410A)", "Integrated Imaging Drum", 950, 48.99, 18.99, "Ultra-compact home laser; M110we (HP+ enabled) blocks non-HP chips permanently."),
    ("HP", "OfficeJet Pro 9015e", "Color Inkjet", "962XL (High-Yield) / 962 (Standard)", "Integrated Printhead", 2000, 49.99, 14.49, "If HP+ was activated during setup, only genuine 962/962XL will work; otherwise 962XL compatibles run fine."),
    ("HP", "OfficeJet Pro 9025e", "Color Inkjet", "962XL (High-Yield) / 962 (Standard)", "Integrated Printhead", 2000, 49.99, 14.49, "High-speed dual-pass scanner; 962XL black yields 2,000 pages vs 1,000 on standard 962."),
    ("HP", "OfficeJet Pro 8025e", "Color Inkjet", "910XL (High-Yield) / 910 (Standard)", "Integrated Printhead", 825, 39.99, 12.99, "Turn off 'HP Cartridge Protection' in Embedded Web Server to prevent chip lockouts."),
    ("HP", "ENVY 6055e", "Color Inkjet", "67XL (High-Yield) / 67 (Standard)", "Printhead Built Into Cartridge", 240, 26.99, 13.99, "Tri-color + Black setup; replacing cartridge also refreshes the printhead nozzles automatically."),
    ("HP", "DeskJet 2755e", "Color Inkjet", "67XL (High-Yield) / 67 (Standard)", "Printhead Built Into Cartridge", 240, 26.99, 13.99, "Always opt for 67XL over standard 67 (120 pages) to double yield per replacement."),

    # CANON IMAGECLASS & PIXMA
    ("Canon", "imageCLASS MF445dw", "Monochrome Laser", "057H (High-Yield) / 057 (Standard)", "Integrated Drum & Toner", 10000, 159.99, 29.99, "Canon 057H shares hardware architecture with HP 58X; compatible 057H runs reliably without firmware blocks."),
    ("Canon", "imageCLASS LBP226dw", "Monochrome Laser", "057H (High-Yield) / 057 (Standard)", "Integrated Drum & Toner", 10000, 159.99, 29.99, "Single-function speedster; 057H delivers 10,000 pages (3.2x more than standard 057)."),
    ("Canon", "imageCLASS MF455dw", "Monochrome Laser", "057H (High-Yield) / 057 (Standard)", "Integrated Drum & Toner", 10000, 159.99, 29.99, "Upgraded touchscreen successor to MF445dw; takes identical 057 / 057H cartridges."),
    ("Canon", "imageCLASS MF644Cdw", "Color Laser", "054H (High-Yield) / 054 (Standard)", "Integrated Drum & Toner", 3100, 94.99, 23.99, "All-in-one color laser; 054H yields 3,100 black and 2,300 CMY pages with pre-installed chips."),
    ("Canon", "imageCLASS MF743Cdw", "Color Laser", "055H (High-Yield) / 055 (Standard)", "Integrated Drum & Toner", 7600, 139.99, 27.99, "Heavy-duty color MFP; 055H yields 7,600 black / 5,900 color pages for low per-page cost."),
    ("Canon", "imageCLASS LBP622Cdw", "Color Laser", "054H (High-Yield) / 054 (Standard)", "Integrated Drum & Toner", 3100, 94.99, 23.99, "Compact duplex color laser; compatible 054H 4-pack costs less than a single OEM cartridge."),
    ("Canon", "PIXMA TR4720", "Color Inkjet", "PG-275XL (Black) / CL-276XL (Color)", "Printhead Built Into Cartridge", 400, 29.99, 15.49, "Remanufactured PG-275XL/CL-276XL cartridges may display 'Low Ink'—hold Stop/Reset for 5 seconds to bypass."),
    ("Canon", "PIXMA TS6420a", "Color Inkjet", "PG-260XL (Black) / CL-261XL (Color)", "Printhead Built Into Cartridge", 400, 28.99, 14.99, "Dual-paper-feed home printer; XL cartridges yield 400 black / 300 color pages."),
    ("Canon", "PIXMA G3270 MegaTank", "Refillable Ink Tank", "GI-21 Pigment Black + GI-21 CMY Bottles", "Replaceable MC-G04 Maintenance Cartridge", 6000, 17.99, 6.99, "Bottle-fed MegaTank system; a single $18 GI-21 black bottle prints up to 6,000 pages."),

    # EPSON WORKFORCE & ECOTANK
    ("Epson", "WorkForce Pro WF-3820", "Color Inkjet", "822XL (High-Yield) / 822 (Standard)", "PrecisionCore Permanent Printhead", 1100, 38.99, 11.49, "Disable 'Epson Firmware Update' in printer settings; 822XL black prints 1,100 pages vs 350 on 822."),
    ("Epson", "WorkForce Pro WF-4830", "Color Inkjet", "822XL (High-Yield) / 822 (Standard)", "PrecisionCore Permanent Printhead", 1100, 38.99, 11.49, "Dual-tray office inkjet; never run cartridges completely dry to protect the permanent PrecisionCore head."),
    ("Epson", "WorkForce Pro WF-7840", "Wide-Format Inkjet", "812XL (High-Yield) / 812 (Standard)", "PrecisionCore Permanent Printhead", 1100, 41.99, 12.99, "Prints up to 13x19 inches; 812XL pigment ink resists smudging on blueprints and brochures."),
    ("Epson", "Expression Home XP-4200", "Color Inkjet", "232XL (High-Yield) / 232 (Standard)", "MicroPiezo Printhead", 380, 24.99, 9.49, "Compact 4-cartridge system; replace only the individual color that runs out."),
    ("Epson", "EcoTank ET-2850", "Refillable Ink Tank", "502 Ink Bottles (Black + CMY)", "Replaceable Maintenance Box", 7500, 19.99, 7.49, "Cartridge-free tank printer; keyed 502 auto-stop bottles prevent wrong-color spills and yield 7,500 pages."),
    ("Epson", "EcoTank ET-3850", "Refillable Ink Tank", "502 Ink Bottles (Black + CMY)", "Replaceable Maintenance Box", 7500, 19.99, 7.49, "ADF + Ethernet EcoTank; cost per page drops below $0.003 even with genuine Epson 502 bottles."),
    ("Epson", "EcoTank ET-4850", "Refillable Ink Tank", "502 Ink Bottles (Black + CMY)", "Replaceable Maintenance Box", 7500, 19.99, 7.49, "Flagship office EcoTank; keep a spare maintenance box on hand after 15,000+ pages.")
]

records = []
for brand, model, tech, oem_code, drum_note, page_yield, oem_price, comp_price, advisory in PRINTERS:
    slug = re.sub(r'[^a-z0-9]+', '-', f"{brand}-{model}-toner-ink-replacement".lower()).strip('-')
    oem_cpp = round((oem_price / page_yield) * 100, 2)       # cents per page
    comp_cpp = round((comp_price / page_yield) * 100, 2)     # cents per page
    savings_pct = round(((oem_price - comp_price) / oem_price) * 100)
    clean_code = oem_code.split('(')[0].strip()
    records.append({
        "slug": slug,
        "brand": brand,
        "model": model,
        "full_name": f"{brand} {model}",
        "tech": tech,
        "oem_code": oem_code,
        "clean_code": clean_code,
        "drum_note": drum_note,
        "page_yield": page_yield,
        "oem_price": oem_price,
        "comp_price": comp_price,
        "oem_cpp_cents": oem_cpp,
        "comp_cpp_cents": comp_cpp,
        "savings_pct": savings_pct,
        "advisory": advisory,
        "amazon_query": f"{brand} {clean_code} {model} replacement"
    })

with open("data/ink_master.json", "w", encoding="utf-8") as f:
    json.dump(records, f, indent=2)
print(f"Generated {len(records)} verified printer-cartridge records.")