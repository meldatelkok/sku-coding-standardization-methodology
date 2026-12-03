"""
Synthetic Industrial Legacy SKU Dataset Generator (540 Records).

Creates an anonymized, realistic legacy ERP material master table simulating
common supply chain master-data issues found across industrial manufacturing
inventories:
  - Ad-hoc, inconsistent legacy SKU codes
  - Duplicate items registered under different codes/descriptions
  - Missing material grades, dimensions, or units of measure (UoM)
  - Inconsistent casing, whitespace, and punctuation
"""

from __future__ import annotations

import csv
import random
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_CSV = BASE_DIR / "data" / "legacy_sku_raw.csv"

SEED = 42

CATALOG_SPEC = [
    ("Fasteners", "Bolt", ["SS304", "CS88", "SS316", "GALV"], ["M6X20", "M8X30", "M10X40", "M12X50", "M16X60"], "PCS"),
    ("Fasteners", "Nut", ["SS304", "CS88", "GALV"], ["M6", "M8", "M10", "M12", "M16"], "PCS"),
    ("Fasteners", "Washer", ["SS304", "CS88", "NYLON"], ["M6", "M8", "M10", "M12", "M16"], "PCS"),
    ("Bearings", "Ball Bearing", ["CHROME", "SS440"], ["6202", "6204", "6205", "6306", "6308"], "PCS"),
    ("Bearings", "Roller Bearing", ["CHROME", "ALLOY"], ["NU204", "NU206", "30205", "32208"], "PCS"),
    ("Hydraulics", "Valve", ["BRASS", "SS316", "STEEL"], ["DN15", "DN20", "DN25", "DN32", "DN40"], "PCS"),
    ("Hydraulics", "Hose", ["NBR", "PTFE", "EPDM"], ["1/4IN-1M", "3/8IN-2M", "1/2IN-2M", "3/4IN-3M"], "MTR"),
    ("Pneumatics", "Cylinder", ["ALUM", "SS304"], ["D25X50", "D32X100", "D40X150", "D50X200"], "PCS"),
    ("Pneumatics", "Fitting", ["BRASS", "NICKEL", "PTFE"], ["G1/8-6MM", "G1/4-8MM", "G3/8-10MM", "G1/2-12MM"], "PCS"),
    ("Electrical", "Cable", ["COPPER", "PVC"], ["3X1.5MM2", "3X2.5MM2", "4X4MM2", "5X6MM2"], "MTR"),
    ("Electrical", "Sensor", ["SS304", "ABS"], ["M12-PNP", "M18-PNP", "M18-NPN", "M30-PNP"], "PCS"),
    ("Electrical", "Breaker", ["THERMO", "POLY"], ["16A-1P", "25A-3P", "32A-3P", "63A-3P"], "PCS"),
    ("Seals", "O-Ring", ["NBR", "VITON", "EPDM", "SILICONE"], ["20X3MM", "30X3MM", "40X4MM", "50X5MM", "65X4MM"], "PCS"),
    ("Seals", "Gasket", ["PTFE", "GRAPHITE", "EPDM"], ["DN25", "DN40", "DN50", "DN80"], "PCS"),
    ("Raw Materials", "Steel Sheet", ["ST37", "SS304", "AL6061"], ["2MM-1000X2000", "3MM-1000X2000", "5MM-1250X2500"], "SHT"),
    ("Raw Materials", "Steel Bar", ["ST52", "SS304", "BRASS"], ["D20X3000", "D30X3000", "D40X3000", "D50X3000"], "BAR"),
    ("Packaging", "Carton Box", ["KRAFT", "CORRUG"], ["300X200X150", "400X300X250", "600X400X400"], "PCS"),
    ("Packaging", "Stretch Film", ["LDPE", "LLDPE"], ["500MM-23MIC", "500MM-17MIC", "250MM-20MIC"], "ROL"),
]

WAREHOUSES = ["WH-MAIN", "WH-PROD-A", "WH-MAINT", "WH-SPARES"]
LEGACY_PREFIXES = ["OLD-", "MAT", "X_", "TEMP-", "900", "STK/", "ITEM "]


def make_messy_description(rng: random.Random, sub: str, mat: str, dim: str, drop_mat: bool, drop_dim: bool) -> str:
    mat_part = "" if drop_mat else mat
    dim_part = "" if drop_dim else dim
    templates = [
        f"{sub} {dim_part} {mat_part}",
        f"{sub.upper()} - {mat_part} - {dim_part}",
        f"{mat_part.lower()} {sub.lower()} ({dim_part.lower()})",
        f"  {sub}   {dim_part} / {mat_part}  ",
        f"{dim_part} {sub.upper()} {mat_part}",
    ]
    desc = rng.choice(templates)
    # Clean obvious empty parens/slashes left only when intentionally dropped
    return desc.replace("()", "").replace("-  -", "-").strip()


def generate_dataset(total_rows: int = 540) -> list[dict]:
    rng = random.Random(SEED)
    canonical_items = []
    for cat, sub, mats, dims, uom in CATALOG_SPEC:
        for mat in mats:
            for dim in dims:
                canonical_items.append((cat, sub, mat, dim, uom))

    rng.shuffle(canonical_items)
    # Pick 460 unique industrial items, then inject 80 realistic duplicates (= 540 total legacy records)
    unique_items = canonical_items[:230]
    # Expand cleanly with realistic variants (lengths/grades/pack sizes) if needed
    all_base = list(unique_items)
    variant_idx = 1
    while len(all_base) < 460:
        cat, sub, mat, dim, uom = canonical_items[variant_idx % len(canonical_items)]
        new_dim = f"{dim}-V{variant_idx // len(canonical_items) + 1}"
        all_base.append((cat, sub, mat, new_dim, uom))
        variant_idx += 1

    rows = []
    # 1. Create primary records
    for idx, (cat, sub, mat, dim, uom) in enumerate(all_base, start=1):
        prefix = rng.choice(LEGACY_PREFIXES)
        legacy_code = f"{prefix}{1000 + idx}"
        drop_mat = rng.random() < 0.09
        drop_dim = rng.random() < 0.05
        drop_uom = rng.random() < 0.08
        raw_cat = cat if rng.random() > 0.14 else rng.choice(["General", "Misc", "Uncategorized", ""])
        desc = make_messy_description(rng, sub, mat, dim, drop_mat, drop_dim)
        rows.append(
            {
                "legacy_sku_code": legacy_code,
                "raw_description": desc,
                "raw_category": raw_cat,
                "raw_uom": "" if drop_uom else rng.choice([uom, uom.lower(), f"{uom}."]),
                "warehouse": rng.choice(WAREHOUSES),
                "unit_cost_usd": round(rng.uniform(0.35, 185.0), 2),
                "on_hand_qty": rng.randint(5, 1200),
            }
        )

    # 2. Inject 80 realistic duplicate SKUs (same item registered in another warehouse with altered text)
    dup_pool = [r for r in all_base[:80]]
    for idx, (cat, sub, mat, dim, uom) in enumerate(dup_pool, start=1):
        prefix = rng.choice(LEGACY_PREFIXES)
        legacy_code = f"{prefix}{8000 + idx}"
        desc = make_messy_description(rng, sub, mat, dim, False, False)
        rows.append(
            {
                "legacy_sku_code": legacy_code,
                "raw_description": desc,
                "raw_category": cat if rng.random() > 0.25 else "Misc",
                "raw_uom": rng.choice([uom, uom.lower()]),
                "warehouse": rng.choice(WAREHOUSES),
                "unit_cost_usd": round(rng.uniform(0.35, 185.0), 2),
                "on_hand_qty": rng.randint(1, 450),
            }
        )

    rng.shuffle(rows)
    return rows[:total_rows]


def main() -> None:
    rows = generate_dataset(540)
    OUTPUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT_CSV.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Generated {len(rows)} anonymized legacy SKU records -> {OUTPUT_CSV}")


if __name__ == "__main__":
    main()
