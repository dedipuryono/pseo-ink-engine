import json

def enrich_ink(r):
    brand = r["brand"]
    model = r["model"]
    full = r["full_name"]
    tech = r["tech"]
    oem = r["oem_code"]
    clean = r["clean_code"]
    drum = r["drum_note"]
    yld = r["page_yield"]
    adv = r["advisory"]
    adv_l = adv.lower()

    # 1. Status Chip & DRM
    if "rfid" in adv_l or "strict rfid" in adv_l:
        chip_short = "Strict RFID Tag Lock"
        chip_desc = "Proprietary RFID authentication enabled; standard non-RFID rolls will be rejected by the sensor."
    elif "hp+" in adv_l or "e-series" in adv_l or "firmware" in adv_l:
        chip_short = "Smart Chip / Firmware Check"
        chip_desc = "Disable automatic printer firmware updates and select 'With Chip' replacements to prevent cartridge lockout."
    elif "tank" in tech.lower() or "direct thermal" in tech.lower():
        chip_short = "Zero Chip / DRM Lock"
        chip_desc = "Chip-free refillable bottle or direct thermal media architecture; no electronic cartridge lockout."
    else:
        chip_short = "Pre-Chipped Compatible Ready"
        chip_desc = "Mature third-party smart chip support; compatible high-yield cartridges install plug-and-play."

    # 2. Aturan Drum / Printhead
    if "permanent" in drum.lower():
        drum_rule = "Built-in permanent head; no routine drum replacement required"
    elif "integrated" in drum.lower():
        drum_rule = "All-in-one cartridge design; imaging drum is replaced automatically with every new toner"
    elif "drum" in drum.lower() or "imaging" in drum.lower():
        drum_rule = f"Separate consumable unit ({drum}) — typically lasts 3 to 4 toner cycles"
    else:
        drum_rule = f"Periodic maintenance component ({drum}); replace only when print quality degrades"

    # 3. Tips High-Yield vs Standard
    if "xl" in oem.lower() or "high-yield" in oem.lower() or "xxl" in oem.lower():
        yield_tip = f"Always choose the High-Yield ({clean}) variant over starter/standard cartridges—it fits the exact same slot while cutting cost per page by 35%–55%."
    elif "tank" in tech.lower():
        yield_tip = f"One full bottle set ({clean}) yields up to {yld:,} pages—equivalent to roughly 20–30 traditional ink cartridges."
    else:
        yield_tip = f"Buying multi-packs of {clean} reduces per-unit shipping cost and prevents mid-project downtime."

    # 4. Protokol Pemasangan & Penyimpanan
    if "laser" in tech.lower():
        install = "Gently rock new toner cartridge side-to-side 5 times before removing orange protective seal; do not touch the green imaging drum roller."
        checklist = "1. Power on printer → 2. Open front toner access door → 3. Slide old toner out of drum unit → 4. Remove protective shipping tab on new cartridge → 5. Click firmly into drum and close cover."
    elif "tank" in tech.lower():
        install = "Align keyed bottle nozzle vertically onto the matching color tank port—gravity-fed valves stop automatically when full without squeezing."
        checklist = "1. Lift scanner/ink tank lid → 2. Uncap matching color tank → 3. Invert keyed bottle onto inlet valve → 4. Wait until tank reaches top line → 5. Run printhead check if needed."
    elif "thermal" in tech.lower():
        install = "Load thermal labels with the printable coated side facing upward toward the thermal printhead and slide side guides flush against the roll."
        checklist = "1. Open top cover → 2. Seat label roll or fanfold stack → 3. Adjust width guides snugly → 4. Close lid and press feed button once to auto-calibrate label gap."
    else:
        install = "Remove orange plastic nozzle cap and pull vent tape completely off before snapping cartridge into the carriage until it clicks."
        checklist = "1. Open cartridge access door → 2. Wait for carriage to center → 3. Press release tab on empty cartridge → 4. Unseal new cartridge vent → 5. Snap in and run nozzle alignment."

    r["chip_status_short"] = chip_short
    r["chip_advisory"] = chip_desc
    r["drum_replacement_rule"] = drum_rule
    r["yield_tip"] = yield_tip
    r["install_steps"] = install
    r["checklist_summary"] = checklist
    r["faq_cartridge"] = f"The {full} uses {oem} ({tech}) rated at approximately {yld:,} pages at 5% ISO/IEC coverage."
    r["faq_compatible"] = f"{chip_desc} {adv}"
    r["faq_drum"] = f"Drum/Printhead architecture for the {full}: {drum}. {drum_rule}."
    r["faq_yield"] = f"A standard {clean} cycle on the {full} delivers up to {yld:,} pages. {yield_tip}"
    return r

with open("data/ink_master.json", "r", encoding="utf-8") as f:
    master = [enrich_ink(x) for x in json.load(f)]

with open("data/ink_master.json", "w", encoding="utf-8") as f:
    json.dump(master, f, indent=2)

m_map = {x["slug"]: x for x in master}
with open("web-app/src/data/ink_catalog.json", "r", encoding="utf-8") as f:
    live = json.load(f)

updated_live = [m_map.get(x["slug"], enrich_ink(x)) for x in live]
with open("web-app/src/data/ink_catalog.json", "w", encoding="utf-8") as f:
    json.dump(updated_live, f, indent=2)

print(f"Enrichment ink selesai: {len(master)} master & {len(updated_live)} live catalog diperbarui.")