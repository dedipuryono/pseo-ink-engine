import json, re

EXTRA_1 = [
    ("Brother", "DCP-L2640DW", "Monochrome Laser", "TN830XL (High-Yield) / TN830 (Standard)", "DR830 Drum Unit", 3000, "2024+ Brother AIO laser; select TN830XL replacements with pre-installed IC chips for instant recognition."),
    ("Brother", "HL-L2405W", "Monochrome Laser", "TN830XL (High-Yield) / TN830 (Standard)", "DR830 Drum Unit", 3000, "Single-function wireless compact laser; compatible TN830XL requires an updated IC chip."),
    ("Brother", "HL-L2465DW", "Monochrome Laser", "TN830XL (High-Yield) / TN830 (Standard)", "DR830 Drum Unit", 3000, "Refresh model using TN830/TN830XL cartridges; DR830 drum is rated for 15,000 pages."),
    ("Brother", "MFC-L2807DW", "Monochrome Laser", "TN830XL (High-Yield) / TN830 (Standard)", "DR830 Drum Unit", 3000, "Office AIO laser; disable automatic firmware updates in Web Based Management to protect chip compatibility."),
    ("Brother", "HL-L2300D", "Monochrome Laser", "TN660 (High-Yield) / TN630 (Standard)", "DR630 Drum Unit", 2600, "Classic USB-only workhorse; uses mechanical flag-gear detection with zero electronic chip blocks."),
    ("Brother", "HL-L2340DW", "Monochrome Laser", "TN660 (High-Yield) / TN630 (Standard)", "DR630 Drum Unit", 2600, "Wireless compact laser; TN660 high-yield more than doubles the 1,200-page yield of TN630."),
    ("Brother", "HL-L2380DW", "Monochrome Laser", "TN660 (High-Yield) / TN630 (Standard)", "DR630 Drum Unit", 2600, "Touchscreen flatbed laser; compatible TN660 cartridges work reliably without firmware interference."),
    ("Brother", "MFC-L2700DW", "Monochrome Laser", "TN660 (High-Yield) / TN630 (Standard)", "DR630 Drum Unit", 2600, "Popular small-office AIO; DR630 drum unit is separate and lasts roughly 12,000 pages."),
    ("Brother", "MFC-L2740DW", "Monochrome Laser", "TN660 (High-Yield) / TN630 (Standard)", "DR630 Drum Unit", 2600, "Single-pass duplex scanner MFP; accepts all third-party TN660 cartridges seamlessly."),
    ("Brother", "HL-2270DW", "Monochrome Laser", "TN450 (High-Yield) / TN420 (Standard)", "DR420 Drum Unit", 2600, "Legacy Brother best-seller; uses physical reset gear on TN450 cartridges with no chip restrictions."),
    ("Brother", "HL-2280DW", "Monochrome Laser", "TN450 (High-Yield) / TN420 (Standard)", "DR420 Drum Unit", 2600, "Flatbed legacy laser; pair TN450 high-yield toner with DR420 drum unit every 4-5 toner cycles."),
    ("Brother", "MFC-7360N", "Monochrome Laser", "TN450 (High-Yield) / TN420 (Standard)", "DR420 Drum Unit", 2600, "Networked office MFP; TN450 delivers 2,600 pages at 5% ISO coverage."),
    ("Brother", "MFC-7860DW", "Monochrome Laser", "TN450 (High-Yield) / TN420 (Standard)", "DR420 Drum Unit", 2600, "Duplex wireless legacy MFP; completely immune to modern chip-lockout firmware."),
    ("Brother", "HL-L3220CDW", "Color Laser", "TN229XL (High-Yield) / TN229 (Standard)", "DR229CL Drum Unit", 3000, "New-generation Brother color LED printer; buy TN229XL cartridges explicitly labeled 'With Chip'."),
    ("Brother", "HL-L3280CDW", "Color Laser", "TN229XL (High-Yield) / TN229 (Standard)", "DR229CL Drum Unit", 3000, "Color duplex printer; TN229XL yields 3,000 black and 2,300 color pages vs 1,500/1,200 on TN229."),
    ("Brother", "MFC-L3720CDW", "Color Laser", "TN229XL (High-Yield) / TN229 (Standard)", "DR229CL Drum Unit", 3000, "Compact color laser AIO; ensure compatible TN229XL replacements include pre-installed smart chips."),
    ("Brother", "MFC-L3780CDW", "Color Laser", "TN229XL (High-Yield) / TN229 (Standard)", "DR229CL Drum Unit", 3000, "High-speed color MFP; also accepts ultra-high-yield TN229V black (4,500 pages)."),
    ("Brother", "HL-L3210CW", "Color Laser", "TN227BK/C/M/Y (High-Yield) / TN223", "DR223CL Drum Set", 3000, "Wireless color LED printer; TN227 cartridges fit identically to starter TN223 units."),
    ("Brother", "HL-L3230CDW", "Color Laser", "TN227BK/C/M/Y (High-Yield) / TN223", "DR223CL Drum Set", 3000, "Auto-duplex color laser; compatible TN227 sets come pre-chipped for plug-and-play installation."),
    ("Brother", "MFC-L3710CW", "Color Laser", "TN227BK/C/M/Y (High-Yield) / TN223", "DR223CL Drum Set", 3000, "Home-office color AIO; DR223CL drum set is rated at 18,000 pages."),
    ("Brother", "MFC-L3750CDW", "Color Laser", "TN227BK/C/M/Y (High-Yield) / TN223", "DR223CL Drum Set", 3000, "ADF color laser MFP; always choose TN227 over TN223 for over 2x black page capacity."),
    ("Brother", "HL-L6200DW", "Monochrome Laser", "TN880 (Super High-Yield) / TN850 / TN820", "DR820 Drum Unit", 12000, "Workgroup laser powerhouse; TN880 super high-yield prints 12,000 pages per cartridge."),
    ("Brother", "MFC-L5850DW", "Monochrome Laser", "TN880 (Super High-Yield) / TN850 / TN820", "DR820 Drum Unit", 12000, "Enterprise MFP; accepts TN820 (3K), TN850 (8K), and TN880 (12K) interchangeably."),
    ("Brother", "MFC-J4535DW", "Color Inkjet", "LC406XL (Super High-Yield) / LC406", "Integrated Printhead", 6000, "Dual-tray INKvestment Tank AIO; LC406XL yields 6,000 black and 5,000 color pages."),
    ("Brother", "MFC-J5855DW", "Color Inkjet", "LC406XL (Super High-Yield) / LC406", "Integrated Printhead", 6000, "11x17 tabloid-capable INKvestment Tank; uses LC406 / LC406XL high-capacity cartridges."),
    ("Brother", "MFC-J6555DW", "Color Inkjet", "LC406XL (Super High-Yield) / LC406", "Integrated Printhead", 6000, "Full 11x17 print/scan INKvestment AIO; LC406XL minimizes cartridge swaps for heavy color printing."),
    ("HP", "OfficeJet Pro 9125e", "Color Inkjet", "936e (EvoMore High-Yield) / 936 (Standard)", "Integrated Printhead", 2500, "2024+ OfficeJet Pro; if HP+ was activated at setup, only genuine HP 936/936e cartridges are accepted."),
    ("HP", "OfficeJet Pro 9135e", "Color Inkjet", "936e (EvoMore High-Yield) / 936 (Standard)", "Integrated Printhead", 2500, "Dual-tray flagship OfficeJet; 936e yields 2,500 black and 1,650 color pages vs 1,250/800 on 936."),
    ("HP", "OfficeJet Pro 9730e", "Wide-Format Inkjet", "936e (EvoMore High-Yield) / 936 (Standard)", "Integrated Printhead", 2500, "11x17 wide-format OfficeJet; requires chipped 936/936e cartridges with HP+ disabled for third-party use."),
    ("HP", "OfficeJet Pro 8125e", "Color Inkjet", "923e (EvoMore High-Yield) / 923 (Standard)", "Integrated Printhead", 1000, "Mid-range OfficeJet Pro; 923e doubles the 500-page yield of standard 923 cartridges."),
    ("HP", "OfficeJet Pro 8135e", "Color Inkjet", "923e (EvoMore High-Yield) / 923 (Standard)", "Integrated Printhead", 1000, "Turn off auto-firmware updates in the printer EWS panel to preserve third-party 923e compatibility."),
    ("HP", "ENVY 6155e", "Color Inkjet", "68e (High-Yield) / 68 (Standard)", "Printhead Built Into Cartridge", 320, "2024+ ENVY series using HP 68/68e; avoid activating HP+ if you plan to use remanufactured cartridges."),
    ("HP", "ENVY 6555e", "Color Inkjet", "68e (High-Yield) / 68 (Standard)", "Printhead Built Into Cartridge", 320, "ADF home inkjet using HP 68/68e; 68e yields 320 black pages vs 160 on standard 68."),
    ("HP", "DeskJet 2855e", "Color Inkjet", "67XL (High-Yield) / 67 (Standard)", "Printhead Built Into Cartridge", 240, "Entry wireless DeskJet; 67XL black prints 240 pages and refreshes the integrated printhead."),
    ("HP", "DeskJet 4155e", "Color Inkjet", "67XL (High-Yield) / 67 (Standard)", "Printhead Built Into Cartridge", 240, "Budget ADF home printer; skip HP+ during initial app setup to keep third-party 67XL unlocked."),
    ("HP", "DeskJet 4255e", "Color Inkjet", "67XL (High-Yield) / 67 (Standard)", "Printhead Built Into Cartridge", 240, "Updated DeskJet AIO; uses identical HP 67 / 67XL tri-color and black cartridges."),
    ("HP", "ENVY 6455e", "Color Inkjet", "67XL (High-Yield) / 67 (Standard)", "Printhead Built Into Cartridge", 240, "Auto-duplex home AIO; 67XL black and tri-color XL cartridges cut frequent replacements in half."),
    ("HP", "ENVY Inspire 7255e", "Color Inkjet", "64XL (High-Yield) / 64 (Standard)", "Printhead Built Into Cartridge", 600, "Photo-centric home inkjet; 64XL black delivers 600 pages vs 200 on standard 64."),
    ("HP", "ENVY Inspire 7955e", "Color Inkjet", "64XL (High-Yield) / 64 (Standard)", "Printhead Built Into Cartridge", 600, "Dedicated photo tray + ADF; compatible 64XL remanufactured cartridges work if HP+ is inactive."),
    ("HP", "OfficeJet Pro 6978", "Color Inkjet", "902XL (High-Yield) / 902 (Standard)", "Integrated Printhead", 825, "Pre-HP+ OfficeJet workhorse; widely supported by chipped 902XL third-party multipacks."),
    ("HP", "OfficeJet Pro 8710", "Color Inkjet", "952XL (High-Yield) / 952 (Standard)", "Integrated Printhead", 2000, "High-capacity office inkjet; 952XL black prints 2,000 pages and color XL yields 1,600 pages."),
    ("HP", "OfficeJet Pro 8720", "Color Inkjet", "952XL (High-Yield) / 952 (Standard)", "Integrated Printhead", 2000, "Disable 'HP Cartridge Protection' in Web Services to prevent cartridge locking."),
    ("HP", "LaserJet MFP M234sdw", "Monochrome Laser", "134X (W1340X High-Yield) / 134A (W1340A)", "Integrated Imaging Drum", 2400, "Note: 'sdwe' HP+ models block non-HP chips; standard 'sdw' works with chipped 134X replacements."),
    ("HP", "LaserJet M209dw", "Monochrome Laser", "134X (W1340X High-Yield) / 134A (W1340A)", "Integrated Imaging Drum", 2400, "Fast duplex compact laser; 134X more than doubles the 1,100-page yield of standard 134A."),
    ("HP", "LaserJet MFP M140w", "Monochrome Laser", "141A (W1410A)", "Integrated Imaging Drum", 950, "World's smallest laser MFP in class; non-'e' M140w accepts chipped 141A compatible cartridges."),
    ("HP", "LaserJet Pro M402n", "Monochrome Laser", "26X (CF226X High-Yield) / 26A (CF226A)", "Integrated Imaging Drum", 9000, "Pre-Dynamic Security workhorse; 26X delivers 9,000 pages with mature third-party chip support."),
    ("HP", "LaserJet Pro MFP M426fdw", "Monochrome Laser", "26X (CF226X High-Yield) / 26A (CF226A)", "Integrated Imaging Drum", 9000, "Reliable SMB laser MFP; 26X high-yield fits identically to 26A standard cartridges."),
    ("HP", "Color LaserJet Pro 3201dw", "Color Laser", "218X (W2180X High-Yield) / 218A", "Integrated Imaging Drum", 3200, "2024+ Color LaserJet; verify third-party 218X cartridges explicitly include updated IC chips."),
    ("HP", "Color LaserJet Pro MFP 3301fdw", "Color Laser", "218X (W2180X High-Yield) / 218A", "Integrated Imaging Drum", 3200, "Color laser AIO; 218X yields 3,200 black and 2,500 color pages vs 1,300/1,200 on 218A."),
    ("HP", "Color LaserJet Pro 4201dn", "Color Laser", "210X (W2100X High-Yield) / 210A", "Integrated Imaging Drum", 7500, "Enterprise-grade color laser; 210X delivers 7,500 black and 5,500 color pages."),
    ("HP", "Color LaserJet Pro MFP 4301fdw", "Color Laser", "210X (W2100X High-Yield) / 210A", "Integrated Imaging Drum", 7500, "High-speed office color MFP; disable automatic firmware updates before using chipped 210X sets."),
    ("HP", "Smart Tank 5101", "Refillable Ink Tank", "32XL Black + 31 CMY Ink Bottles", "Replaceable Printheads", 6000, "Cartridge-free tank printer; spill-free 32XL black bottle yields up to 6,000 pages.")
]

with open("data/ink_master.json", "r", encoding="utf-8") as f:
    records = json.load(f)

seen = {r["slug"] for r in records}
for brand, model, tech, oem_code, drum_note, page_yield, advisory in EXTRA_1:
    slug = re.sub(r'[^a-z0-9]+', '-', f"{brand}-{model}-toner-ink-replacement".lower()).strip('-')
    if slug in seen: continue
    seen.add(slug)
    clean_code = oem_code.split('(')[0].strip()
    records.append({"slug": slug, "brand": brand, "model": model, "full_name": f"{brand} {model}", "tech": tech, "oem_code": oem_code, "clean_code": clean_code, "drum_note": drum_note, "page_yield": page_yield, "advisory": advisory, "amazon_query": f"{brand} {clean_code} {model} replacement"})

with open("data/ink_master.json", "w", encoding="utf-8") as f:
    json.dump(records, f, indent=2)
print(f"Bagian 1 selesai. Total stok: {len(records)} model.")