import random
import re

COUNTRIES = ["DE", "FR", "NL", "IT"]
CITIES = {
    "DE": ["Berlin", "Hamburg", "Munich"],
    "FR": ["Paris", "Lyon", "Marseille"],
    "NL": ["Amsterdam", "Rotterdam", "The Hague"],
    "IT": ["Rome", "Milan", "Naples"]
}
ZTERMS = ["Z030", "Z045", "Z060"]

YEARS = [2020, 2021, 2022, 2023, 2024]

FIRST_VENDOR_NUMBER = 1000
FIRST_MATERIAL_NUMBER = 1000
FIRST_PLANT_CODE = 1000
CLIENTS = "100"

MATERIAL_TYPES = ["ROH","HALB","FERT"]
UNITS_OF_MEASURE = ["EA","KG","L"]
COMPANY_CODES = ["1000","2000","3000"]
MATERIAL_GROUPS = ["M001","M002","M003","M004","M005"]
####
# ROH - Raw Material
# HALB - Semi-Finished Product
# FERT - Finished Product
####

VENDOR_FIELDS = ["MANDT", "LIFNR", "NAME1", "LAND1", "ORT01", "ZTERM", "ERDAT"]
def generate_vendors(n: int, rng: random.Random) -> list[dict]:
    """Generate a list of vendors."""
    vendors = []
    for i in range(n):
        
        country = rng.choice(COUNTRIES)
        vendor = {
            "MANDT": CLIENTS,
            "LIFNR": f"{FIRST_VENDOR_NUMBER + i:010d}",
            "NAME1": f"Vendor {i}",
            "LAND1": country,
            "ORT01": rng.choice(CITIES[country]),
            "ZTERM": rng.choice(ZTERMS),
            "ERDAT": f"{rng.choice(YEARS)}{rng.randint(1, 12):02d}{rng.randint(1, 28):02d}"
        }
        vendors.append(vendor)
    return vendors

MATERIAL_FIELDS = ["MANDT", "MATNR", "MAKTX", "MTART", "MEINS", "MATKL"]
def generate_materials(n: int, rng: random.Random) -> list[dict]:
    
    """Generate a list of materials."""
    materials = []

    for i in range(n):
        material = {
            "MANDT": CLIENTS,
            "MATNR": f"{FIRST_MATERIAL_NUMBER + i:018d}",
            "MAKTX": "Material " + str(i),
            "MTART": rng.choice(MATERIAL_TYPES),
            "MEINS": rng.choice(UNITS_OF_MEASURE),
            "MATKL": rng.choice(MATERIAL_GROUPS)
        }

        materials.append(material)
    
    return materials

PLANT_FIELDS = ["MANDT", "WERKS", "NAME1", "LAND1", "ORT01", "BUKRS"]
def generate_plants(n: int, rng:random.Random) -> list[dict]:
    """Generate a list of plants."""
    plants = []

    for i in range(n):
        country = rng.choice(COUNTRIES)
        plant_code = f"{FIRST_PLANT_CODE + (i*100):04d}"
        plant = {
            "MANDT": CLIENTS,
            "WERKS": plant_code,
            "NAME1": f"Plant {plant_code}",
            "LAND1": country,
            "ORT01": rng.choice(CITIES[country]),
            "BUKRS": COMPANY_CODES[i%len(COMPANY_CODES)]
        }
        plants.append(plant)
    return plants

if __name__ == "__main__":
    first = generate_vendors(2000, random.Random(42))
    second = generate_vendors(2000, random.Random(42))
    print(first is second)
    print(len(first), len(second))
    print(first == second)
    print(len({v["LIFNR"] for v in first}))
    print(first[0]["LIFNR"])
    print("")


    materials = generate_materials(500, random.Random(42))
    plants = generate_plants(6, random.Random(42))
    print(len({m["MATNR"] for m in materials}), len(materials[0]["MATNR"]))
    print(len({p["WERKS"] for p in plants}), sorted({p["BUKRS"] for p in plants}))

    print(all(re.fullmatch(r"\d{10}", v["LIFNR"]) for v in first))
    print(all(re.fullmatch(r"\d{18}", m["MATNR"]) for m in materials))
    print(all(re.fullmatch(r"\d{4}", p["WERKS"]) for p in plants))
    print(generate_materials(500, random.Random(42)) == materials)
    print(generate_plants(6, random.Random(42)) == plants)
    print(generate_materials(500, random.Random(43)) == materials)