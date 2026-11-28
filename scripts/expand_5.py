
import json, re

EXTRA_5 = [
    ("Samsung", "Xpress M2020W", "Monochrome Laser", "MLT-D111S (Standard) / MLT-D111L (High-Yield)", "Integrated Drum & Toner", 1800, "Massive US home-office installed base; MLT-D111L high-yield prints 1,800 pages vs 1,000 on D111S."),
    ("Samsung", "Xpress M2070FW", "Monochrome Laser", "MLT-D111S (Standard) / MLT-D111L (High-Yield)", "Integrated Drum & Toner", 1800, "Wireless laser AIO; compatible MLT-D111L cartridges come pre-chipped and work reliably."),
    ("Samsung", "Xpress M2835DW", "Monochrome Laser", "MLT-D116L (High-Yield) / MLT-D116S", "MLT-R116 Imaging Drum", 3000, "Duplex wireless laser; uses separate MLT-R116 drum unit (9,000 pages) and MLT-D116L toner."),
    ("Samsung", "Xpress M2885FW", "Monochrome Laser", "MLT-D116L (High-Yield) / MLT-D116S", "MLT-R116 Imaging Drum", 3000, "Office MFP; MLT-D116L delivers 3,000 pages (2.5x more than standard MLT-D116S)."),
    ("Samsung", "Xpress C430W", "Color Laser", "CLT-K404S / C404S / M404S / Y404S", "CLT-R406 Imaging Unit", 1500, "Compact color laser; compatible 404S 4-pack includes pre-installed chips for instant setup."),
    ("Samsung", "Xpress C480FW", "Color Laser", "CLT-K404S / C404S / M404S / Y404S", "CLT-R406 Imaging Unit", 1500, "Color laser AIO; replace CLT-R406 imaging unit after roughly 16,000 black / 4,000 color pages."),
    ("Kyocera", "ECOSYS P2235dw", "Monochrome Laser", "TK-1152 Toner Kit", "Long-Life Ceramic Drum (100K)", 3000, "Permanent ceramic drum unit; only the TK-1152 toner hopper needs periodic replacement."),
    ("Kyocera", "ECOSYS M2135dn", "Monochrome Laser", "TK-1152 Toner Kit", "Long-Life Ceramic Drum (100K)", 3000, "Durable office MFP; TK-1152 yields 3,000 pages at 5% ISO coverage."),
    ("Kyocera", "ECOSYS M2635dw", "Monochrome Laser", "TK-1152 Toner Kit", "Long-Life Ceramic Drum (100K)", 3000, "Wireless ECOSYS MFP; compatible TK-1152 kits work cleanly with no firmware lockouts."),
    ("Kyocera", "ECOSYS P2040dw", "Monochrome Laser", "TK-1172 High-Yield Toner Kit", "Long-Life Ceramic Drum (100K)", 7200, "42 ppm workhorse; TK-1172 yields 7,200 pages with no separate drum replacement required."),
    ("Kyocera", "ECOSYS M2640idw", "Monochrome Laser", "TK-1172 High-Yield Toner Kit", "Long-Life Ceramic Drum (100K)", 7200, "Touchscreen office MFP; TK-1172 delivers ultra-low cost per page over 100,000-page drum life."),
    ("Kyocera", "ECOSYS P5026cdw", "Color Laser", "TK-5242K / TK-5242C / TK-5242M / TK-5242Y", "Long-Life Ceramic Drums (100K)", 4000, "SMB color laser; TK-5242K yields 4,000 black pages and CMY kits yield 3,000 color pages each."),
    ("Kyocera", "ECOSYS M5526cdw", "Color Laser", "TK-5242K / TK-5242C / TK-5242M / TK-5242Y", "Long-Life Ceramic Drums (100K)", 4000, "Color laser AIO; chipped third-party TK-5242 sets run reliably without drum swaps."),
    ("Dell", "B1160w", "Monochrome Laser", "331-7335 / HF442 High-Yield Toner", "Integrated Drum & Toner", 1500, "Popular compact Dell laser; third-party HF442 cartridges are widely available and chip-ready."),
    ("Dell", "B1165nfw", "Monochrome Laser", "331-7335 / HF442 High-Yield Toner", "Integrated Drum & Toner", 1500, "Wireless Dell MFP; uses identical HF442 / 331-7335 cartridges as B1160w."),
    ("Dell", "E310dw", "Monochrome Laser", "593-BBKD / P7RMX High-Yield Toner", "593-BBKE / PVTHG Drum Unit", 2600, "Shares mechanical engine with Brother TN660; accepts chipped P7RMX toner and PVTHG drum units."),
    ("Dell", "E514dw", "Monochrome Laser", "593-BBKD / P7RMX High-Yield Toner", "593-BBKE / PVTHG Drum Unit", 2600, "Duplex Dell AIO; separate 593-BBKE imaging drum is rated for 12,000 pages."),
    ("Dell", "E515dw", "Monochrome Laser", "593-BBKD / P7RMX High-Yield Toner", "593-BBKE / PVTHG Drum Unit", 2600, "ADF + fax office laser; P7RMX high-yield more than doubles standard 1,200-page starter capacity."),
    ("Dell", "C1760nw", "Color Laser", "331-0778 Black + 331-0777/0779/0780 CMY", "Permanent Imaging Drum", 2000, "Compact LED color laser; high-yield cartridges print 2,000 black and 1,400 color pages."),
    ("Dell", "C1765nfw", "Color Laser", "331-0778 Black + 331-0777/0779/0780 CMY", "Permanent Imaging Drum", 2000, "Color laser MFP; compatible 4-packs come pre-chipped for immediate plug-and-play use."),
    ("HP", "LaserJet Pro 3001dw", "Monochrome Laser", "138X (W1380X High-Yield) / 138A (W1380A)", "Integrated Imaging Drum", 4000, "Avoid dwe HP+ models if using third-party toner; standard 3001dw accepts chipped 138X."),
    ("HP", "LaserJet Pro MFP 3101fdw", "Monochrome Laser", "138X (W1380X High-Yield) / 138A (W1380A)", "Integrated Imaging Drum", 4000, "High-speed SMB MFP; 138X delivers 4,000 pages vs 1,500 on standard 138A."),
    ("HP", "Color LaserJet Pro M454dw", "Color Laser", "414X (W2020X High-Yield) / 414A", "Integrated Imaging Drum", 7500, "Disable auto-firmware updates before installing chipped 414X replacements (7,500 black / 6,000 color)."),
    ("HP", "Color LaserJet Pro MFP M479fdw", "Color Laser", "414X (W2020X High-Yield) / 414A", "Integrated Imaging Drum", 7500, "Flagship SMB color MFP; choose With Chip 414X sets to avoid manual OEM chip transfer.")
]

with open("data/ink_master.json", "r", encoding="utf-8") as f:
    records = json.load(f)

seen = {r["slug"] for r in records}
for brand, model, tech, oem_code, drum_note, page_yield, advisory in EXTRA_5:
    slug = re.sub(r"[^a-z0-9]+", "-", f"{brand}-{model}-toner-ink-replacement".lower()).strip("-")
    if slug in seen: continue
    seen.add(slug)
    clean_code = oem_code.split("(")[0].strip()
    records.append({"slug": slug, "brand": brand, "model": model, "full_name": f"{brand} {model}", "tech": tech, "oem_code": oem_code, "clean_code": clean_code, "drum_note": drum_note, "page_yield": page_yield, "advisory": advisory, "amazon_query": f"{brand} {clean_code} {model} replacement"})

with open("data/ink_master.json", "w", encoding="utf-8") as f:
    json.dump(records, f, indent=2)
print(f"Potongan 3 selesai. Total stok lengkap: {len(records)} model!")
