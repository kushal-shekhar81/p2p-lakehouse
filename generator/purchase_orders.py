import random
from generator.master_data import COMPANY_CODES, CLIENT, generate_vendors, generate_plants, generate_materials
from datetime import date, timedelta
import re

PO_HEADER_FIELDS = ["MANDT", "EBELN", "BUKRS", "LIFNR", "BEDAT", "WAERS"]
PO_ITEM_FIELDS = ["MANDT", "EBELN", "EBELP", "MATNR", "WERKS", "MENGE", "MEINS", "NETPR"]

FIRST_PO_NUMBER = 4500000000
FIRST_LINEITEM_NUMBER = 10

CURRENCY = "EUR"

def generate_po_headers(n: int, vendors: list[dict], rng: random.Random) -> list[dict]:
    """Generate n PO headers that reference only the given vendors."""

    header_list = []
    lifnr_list = [vendor["LIFNR"] for vendor in vendors] # Stores list of all vendor keys (of LIFNR) as list here, to get further picked up.
    for i in range(n):
        header = {
            "MANDT": CLIENT,
            "EBELN": f"{(FIRST_PO_NUMBER+i) :010d}",
            "BUKRS": rng.choice(COMPANY_CODES),
            "LIFNR": rng.choice(lifnr_list),
            "BEDAT": ((date(2025, 1, 1) + timedelta(days=rng.randint(0,364))).strftime("%Y%m%d")),
            "WAERS": CURRENCY
        }
        header_list.append(header)

    return header_list

def generate_po_items(headers: list[dict], materials: list[dict], plants: list[dict], rng: random.Random) -> list[dict]:
    """Generate 1 to 5 items per header, all referencing existing materials and plants."""
    po_items = []
    plants_by_company = {}

    for plant in plants:
        plants_by_company.setdefault(plant["BUKRS"],[]).append(plant["WERKS"])

    for header in headers:

        for line in range(1, rng.randint(1,5)+1):
            material = rng.choice(materials)
            item = {
                'MANDT': CLIENT,
                'EBELN': header['EBELN'],
                'EBELP': f"{FIRST_LINEITEM_NUMBER+(line-1)*10:05d}",
                'MATNR': material["MATNR"],
                'WERKS': rng.choice(plants_by_company[header["BUKRS"]]),
                'MENGE': rng.randint(1, 100),
                'MEINS': material["MEINS"],
                'NETPR': f"{rng.randint(100, 50000)/100:.2f}"
            }
            po_items.append(item)
    
    return po_items

if __name__ == "__main__":
    vendors = generate_vendors(20, random.Random(42))
    headers = generate_po_headers(100, vendors, random.Random(42))
    print(headers[0])

    print(len({h["EBELN"] for h in headers}))
    print(len({h["LIFNR"] for h in headers}))
    print({h["LIFNR"] for h in headers} - {v["LIFNR"] for v in vendors})

    plants = generate_plants(6, random.Random(42))
    materials = generate_materials(20, random.Random(42))
    po_items = generate_po_items(headers, materials, plants, random.Random(42))

    print("")
    print(len(po_items))
    
    print({i["EBELN"] for i in po_items} - {h["EBELN"] for h in headers})

    plant_company = {p["WERKS"]: p["BUKRS"] for p in plants}     # plant -> its company code
    po_company = {h["EBELN"]: h["BUKRS"] for h in headers}       # PO number -> its company code

    # 1. each item's plant belongs to its header's company (a per-item comparison)
    print(all(plant_company[i["WERKS"]] == po_company[i["EBELN"]] for i in po_items))

    # 2. PO numbers: exactly 10 digits
    print(all(re.fullmatch(r"\d{10}", h["EBELN"]) for h in headers))

    # 3. item numbers: exactly 5 digits, smallest is 00010, all end in 0
    print(all(re.fullmatch(r"\d{5}", i["EBELP"]) for i in po_items))
    print(min(i["EBELP"] for i in po_items), all(i["EBELP"].endswith("0") for i in po_items))

    # 4. price range
    prices = [float(i["NETPR"]) for i in po_items]
    print(min(prices), max(prices))
