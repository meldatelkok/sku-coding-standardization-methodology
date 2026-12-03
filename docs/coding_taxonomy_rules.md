# Industrial SKU Coding Taxonomy & ERP Governance Rules

## 1. Intelligent SKU Structure

Every standardized material follows a deterministic, 5-segment alphanumeric code:

```text
[CAT] - [SUB] - [MAT] - [DIM] - [SEQ]
 FST  -  BLT  - SS304 - M10X40 - 001
```

| Segment | Length | Purpose | Examples |
| :--- | :---: | :--- | :--- |
| **CAT** | 3 chars | Top-level functional category | `FST` (Fasteners), `BRG` (Bearings), `HYD` (Hydraulics), `ELC` (Electrical) |
| **SUB** | 3 chars | Specific component subcategory | `BLT` (Bolt), `VLV` (Valve), `ORG` (O-Ring), `CBL` (Cable) |
| **MAT** | 3–8 chars | Material grade or compound | `SS304`, `CS88`, `BRASS`, `NBR`, `PTFE`, `AL6061` |
| **DIM** | Variable | Primary engineering dimension/spec | `M10X40`, `DN25`, `6204`, `3X2.5MM2`, `50X5MM` |
| **SEQ** | 3 digits | Collision-free tie-breaker sequence | `001`, `002`, `003` |

---

## 2. Category & Subcategory Lookup Matrix

| Category | Code | Subcategory | Sub Code | Default UoM |
| :--- | :---: | :--- | :---: | :---: |
| Fasteners | `FST` | Bolt / Nut / Washer | `BLT` / `NUT` / `WSH` | `PCS` |
| Bearings | `BRG` | Ball Bearing / Roller Bearing | `BBR` / `RBR` | `PCS` |
| Hydraulics | `HYD` | Valve / Hose | `VLV` / `HSE` | `PCS` / `MTR` |
| Pneumatics | `PNU` | Cylinder / Fitting | `CYL` / `FIT` | `PCS` |
| Electrical | `ELC` | Cable / Sensor / Breaker | `CBL` / `SNS` / `BRK` | `MTR` / `PCS` |
| Seals | `SEL` | O-Ring / Gasket | `ORG` / `GSK` | `PCS` |
| Raw Materials | `RAW` | Steel Sheet / Steel Bar | `SHT` / `BAR` | `SHT` / `BAR` |
| Packaging | `PKG` | Carton Box / Stretch Film | `BOX` / `FLM` | `PCS` / `ROL` |

---

## 3. Excel / Power Query Validation Formulas

For operations teams managing SKU creation in Excel before ERP import:

### Standardized SKU Generator Formula (Excel 365)
```excel
=UPPER(TEXTJOIN("-", TRUE, A2, B2, C2, D2, TEXT(COUNTIFS($A$2:A2,A2,$B$2:B2,B2,$C$2:C2,C2,$D$2:D2,D2), "000")))
```

### Duplicate Attribute Guard (Conditional Formatting / Validation)
```excel
=COUNTIFS($A:$A, A2, $B:$B, B2, $C:$C, C2, $D:$D, D2) > 1
```

### Completeness Score per SKU Row (0% – 100%)
```excel
=(COUNTA(A2:E2) - COUNTIF(A2:E2, "UNSPEC") - COUNTIF(A2:E2, "NODIM")) / 5
```

---

## 4. ERP Master Data Governance Rules
1. **No Free-Text SKU Creation:** New SKU requests must pass mandatory dropdown attributes (`Category`, `Subcategory`, `Material`, `Dimension`, `UoM`).
2. **Pre-Creation Deduplication Check:** Automated lookup on `(CAT, SUB, MAT, DIM)` before issuing a new ERP item number.
3. **Legacy Cross-Reference Retention:** Old legacy codes remain stored in `legacy_codes_merged` for 12 months to guarantee historical purchase-order and BOM traceability.
4. **Quarterly Cycle-Count Audit:** Flag any SKU with `UNSPEC` or `NODIM` for engineering specification sign-off.
