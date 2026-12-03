# SKU Coding Standardization & Inventory Traceability Methodology

![Operations Analytics](https://img.shields.io/badge/Domain-Supply%20Chain%20%26%20Inventory-0F766E?style=flat-square)
![Python](https://img.shields.io/badge/Python-Pandas%20%7C%20Regex-3776AB?style=flat-square&logo=python&logoColor=white)
![Excel](https://img.shields.io/badge/Excel-Data%20Modeling%20%26%20Formulas-217346?style=flat-square)
![Data Governance](https://img.shields.io/badge/Focus-Master%20Data%20Governance-6366F1?style=flat-square)

A structured **Master Data Management (MDM)** and **SKU Standardization Framework** designed to transform unstructured legacy ERP material catalogs (500+ industrial SKUs) into a traceable, duplicate-free, intelligent coding architecture.

> **Why This Matters:** In manufacturing and industrial supply chains, free-text ERP item descriptions create duplicate purchasing, inflated safety stock, slow cycle counts, and inaccurate BOM costing. This repository demonstrates the end-to-end **business logic, coding taxonomy, gap analysis methodology, Excel validation rules, and automated Python deduplication pipeline** used to standardize 500+ industrial SKUs.

![SKU Standardization Audit Summary](assets/sku_audit_summary.svg)

---

## Business Problem

Across multi-warehouse manufacturing operations, legacy item masters frequently suffer from:
1. **Ad-Hoc Legacy Codes:** Meaningless prefixes (`OLD-1042`, `TEMP-8011`, `X_1203`) offering zero visibility into item type or specs.
2. **Cross-Warehouse Duplicates:** The same stainless bolt entered separately as `Bolt M10x40 SS304`, `ss304 bolt (m10x40)`, and `BOLT - SS304 - M10X40`.
3. **Missing Engineering Attributes:** Omitted material grades, dimensions, or units of measure (UoM), breaking automated procurement and ABC classification.

---

## Intelligent SKU Coding Architecture

Every material is mapped to a deterministic **5-segment intelligent SKU code**:

```text
[CAT] - [SUB] - [MAT]  -  [DIM]  - [SEQ]
 FST  -  BLT  - SS304  - M10X40  -  001
  │       │       │         │        └── 3-digit collision-free sequence
  │       │       │         └─────────── Primary engineering dimension / rating
  │       │       └───────────────────── Material grade / compound
  │       └───────────────────────────── 3-letter subcategory code
  └───────────────────────────────────── 3-letter functional category code
```

### Before vs. After Example
| Legacy Code | Messy Legacy Description | Standardized SKU Code | Standardized Description | Audit Status |
| :--- | :--- | :--- | :--- | :--- |
| `OLD-1012` | `ss304 bolt (m10x40)` | `FST-BLT-SS304-M10X40-001` | `Bolt \| M10X40 \| SS304 (PCS)` | Master Record |
| `TEMP-8041` | `BOLT - SS304 - M10X40` | `FST-BLT-SS304-M10X40-001` | `Bolt \| M10X40 \| SS304 (PCS)` | **Merged Duplicate** |
| `STK/1109` | `Valve DN25 / BRASS` | `HYD-VLV-BRASS-DN25-001` | `Valve \| DN25 \| BRASS (PCS)` | Master Record |
| `X_1244` | `Bolt / GALV` *(missing dim)* | `FST-BLT-GALV-NODIM-001` | `Bolt \| NODIM \| GALV (PCS)` | **Flagged for Spec Review** |

---

## End-to-End Methodology

```mermaid
flowchart LR
    A["1. Legacy ERP Export<br/>(540 Raw SKUs)"] --> B["2. Text Normalization<br/>& Attribute Extraction"]
    B --> C["3. Taxonomy Mapping<br/>(CAT / SUB / MAT / DIM / UoM)"]
    C --> D["4. Canonical Fingerprinting<br/>& Duplicate Detection"]
    D --> E["5. Intelligent SKU<br/>Code Generation"]
    E --> F["6. ERP Master Table<br/>& Gap Audit Report"]
```

---

## Audit Results (540-SKU Anonymized Industrial Dataset)

Running [`src/sku_standardizer.py`](src/sku_standardizer.py) on the anonymized 540-SKU industrial catalog produces:

| Data Quality Metric | Before Standardization | After Standardization | Impact |
| :--- | :---: | :---: | :--- |
| **Total Catalog Records** | 540 legacy SKUs | **448 unique master SKUs** | **-17.0% catalog bloat** |
| **Duplicate SKUs Detected** | 92 hidden duplicates | **0 duplicates** | Consolidated across 4 warehouses |
| **Standard Naming Compliance** | 0.0% | **100.0%** | Uniform searchable schema |
| **Valid Category Assignment** | 83.9% | **100.0%** | Eliminated `Misc` / blank categories |
| **Valid Unit of Measure (UoM)** | 92.8% | **100.0%** | Standardized `PCS`, `MTR`, `SHT`, `BAR`, `ROL` |
| **Incomplete Specs Flagged** | Unidentified | **45 SKUs flagged** | Actionable engineering enrichment queue |

---

## Repository Structure

```text
sku-coding-standardization-methodology/
├── assets/
│   └── sku_audit_summary.svg            # Auto-generated Before/After KPI & category chart
├── data/
│   ├── legacy_sku_raw.csv               # Anonymized 540-record legacy ERP material export
│   ├── standardized_sku_master.csv      # Deduplicated, ERP-ready standardized master data
│   ├── sku_gap_analysis_report.csv      # Row-level legacy-to-new crosswalk & gap flags
│   └── audit_kpis.json                  # Summary data-quality metrics
├── docs/
│   └── coding_taxonomy_rules.md         # Full coding dictionary, Excel formulas & ERP governance rules
├── src/
│   ├── generate_legacy_skus.py          # Synthetic anonymized legacy catalog generator
│   └── sku_standardizer.py              # Pandas + Regex standardization & deduplication engine
└── README.md
```

---

## How to Run Locally

```bash
# 1. Generate the anonymized 540-SKU legacy dataset
python src/generate_legacy_skus.py

# 2. Run standardization, gap analysis, deduplication & visual generation
python src/sku_standardizer.py
```

For Excel-based deployment and ERP governance templates, see [`docs/coding_taxonomy_rules.md`](docs/coding_taxonomy_rules.md).

---

*Note: All company data is strictly confidential; this repository uses a 100% synthetic, anonymized industrial dataset to demonstrate the exact SKU standardization methodology, taxonomy rules, and analytical workflow developed during industrial operations internship work.*
