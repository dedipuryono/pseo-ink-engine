import json, os

MASTER = "data/ink_master.json"
LIVE = "web-app/src/data/ink_catalog.json"
BATCH = 30

with open(MASTER, "r", encoding="utf-8") as f:
    master = json.load(f)

live = []
if os.path.exists(LIVE):
    with open(LIVE, "r", encoding="utf-8") as f:
        live = json.load(f)

existing_slugs = {item["slug"] for item in live}
pending = [item for item in master if item["slug"] not in existing_slugs]

if not pending:
    print("All master entries already published.")
else:
    to_add = pending[:BATCH]
    live.extend(to_add)
    with open(LIVE, "w", encoding="utf-8") as f:
        json.dump(live, f, indent=2)
    print(f"Published {len(to_add)} new pages. Total live: {len(live)}/{len(master)}")