# Wildlife Observation Data Cleaning

Cleaned a raw European wildlife observation dataset (`animal_data_dirty1.csv`, 1,011 rows × 11 columns) into a standardized, analysis-ready table (`animal_data_cleaned.csv`, **833 rows × 10 columns**, **82.4%** row retention) while preserving records with ambiguous species or missing optional metadata rather than fabricating values.

---

## Dataset Comparison: Raw vs. Cleaned

* **Raw input:** `animal_data_dirty1.csv` — 1,011 rows × 11 columns (semicolon-delimited `;`)
* **Cleaned output:** `animal_data_cleaned.csv` — 833 rows × 10 columns (standard comma-delimited `,`)
* **Net change:** −178 rows (−17.6%) — 12 empty core records dropped + 166 duplicate rows removed; 1 all-null column dropped (`Animal code`).

| Column | Raw Non-Null | Raw % (of 1,011) | Cleaned Non-Null | Cleaned % (of 833) | Status / Transformation |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `Animal type` | 991 | 98.0% | 825 | 99.0% | Standardized 12 raw variants into 4 canonical species; 8 unresolvable `NaN` rows retained |
| `Country` | 999 | 98.8% | 833 | 100.0% | Normalized 14 country codes/typos (including `"Australia"` → `"Austria"`) into 6 European countries |
| `Weight kg` | 984 | 97.3% | 824 | 98.9% | Fixed 5 negative values via `.abs()` |
| `Body Length cm` | 984 | 97.3% | 824 | 98.9% | Fixed 6 negative values via `.abs()` |
| `Gender` | 992 | 98.1% | 833 | 100.0% | Mapped `"not determined"` (5) and `NaN` (19) to `"Unknown"` |
| `Animal code` | 0 | 0.0% | — | — | **Dropped** (100% null across all 1,011 rows) |
| `Latitude` | 913 | 90.3% | 748 | 89.8% | Nullified out-of-range coordinates (`Latitude < 40`) |
| `Longitude` | 913 | 90.3% | 750 | 90.0% | Nullified out-of-range coordinates (`Longitude > 30`) |
| `Animal name` | 52 | 5.1% | 38 | 4.6% | Retained as optional sparse field (`NaN` preserved) |
| `Observation date` | 1,011 | 100.0% | 833 | 100.0% | Parsed mixed date strings into `datetime64[ns]` (`dayfirst=True`) |
| `Data compiled by` | 1,011 | 100.0% | 833 | 100.0% | Verified clean (4 unique compilers, 0 nulls) |

---

## Cleaning Pipeline & Decisions

| Step | Issue Identified | Action Taken | Rationale |
| :--- | :--- | :--- | :--- |
| **1. Schema Pruning** | `Animal code` contains 0 non-null entries out of 1,011 rows. | Dropped `Animal code` column (`11 → 10` columns). | Carries zero information and adds schema noise. |
| **2. Species Normalization** | 12 raw string variants caused by typos and stray symbols (`red squirrell`, `red squirel`, `ledgehod`, `wedgehod`, `lynx?`, `European bison™`, `European buster`, `European bisson`). | Stripped whitespace and mapped all variants to 4 canonical labels: `red squirrel`, `hedgehog`, `lynx`, `European bison`. | Consolidates fragmented group-by counts without altering valid observations. |
| **3. Country & Geo-Cross-Check** | 14 raw labels including ISO codes (`PL`, `HU`, `CZ`, `DE`), misspellings (`Hungry`, `Czech`, `CC`), and 4 rows labeled `"Australia"`. | Standardized codes/typos into 6 European countries; cross-checked `"Australia"` coordinates (`47.78°–47.86° N, 14.38°–15.08° E`) against Austrian records (`47.3°–47.8° N, 11.2°–14.4° E`) and remapped to `"Austria"`. | Coordinate validation proved the 4 `"Australia"` rows were Central European observations mistyped as Australia. |
| **4. Sign-Error Correction** | 5 rows had negative `Weight kg` (`-0.250` to `-0.252 kg`) and 6 rows had negative `Body Length cm` (`-16.0` to `-19.0 cm`). | Verified species-level means (`red squirrel`: `0.299 kg` / `20.674 cm`; `hedgehog`: `20.227 cm`) and applied `.abs()`. | Magnitudes match healthy adult ranges for those species; negative signs were data-entry errors. |
| **5. Gender Standardization** | 5 rows recorded `"not determined"` alongside 19 native `NaN` entries. | Unified `"not determined"` and `NaN` into `"Unknown"` (`male`: 423, `female`: 398, `Unknown`: 12 in final output). | Eliminates redundant missing-value representations while achieving 100% non-null coverage. |
| **6. Coordinate Bounds Filtering** | Implausible coordinates outside Central Europe (`Latitude` down to `-78.58°` and `-2.02°`; `Longitude` up to `34.90°`). | Replaced coordinates where `Latitude < 40` or `Longitude > 30` with `NaN`. | Removes invalid GPS readings without discarding valid species/weight/date observations on the same rows. |
| **7. Date Parsing** | `Observation date` stored as `object` with mixed date formats. | Converted via `pd.to_datetime(..., format="mixed", dayfirst=True, errors="coerce")`. | Standardizes temporal queries (`2024-03-01` to `2024-11-03` in final dataset) with zero coercion failures. |
| **8. Null & Duplicate Removal** | 12 rows had `NaN` across all 7 core biological/location columns (containing only `Gender="Unknown"`, date, and compiler); 166 exact duplicate rows existed post-standardization. | Dropped the 12 empty core rows (`1,011 → 999`), then deduplicated (`999 → 833`). | Removes non-informative skeleton rows and inflated counts caused by pre-standardization string variants. |
| **9. Conservative Null Retention** | 8 rows in Austria had `NaN` for `Animal type` with `Weight kg` (`0.252–0.319 kg`) and `Body Length cm` (`19–22 cm`). | Retained `Animal type` as `NaN` without imputation. | Body length (`19–22 cm`) overlaps heavily between `red squirrel` and `hedgehog`; deterministic classification is impossible. |

---

## Validation Checks

* **Schema & Completeness:** `Country`, `Gender`, `Observation date`, and `Data compiled by` have **100.0%** non-null coverage (`833 / 833`).
* **Domain Integrity:**
  * `Animal type` contains strictly 4 valid species (`red squirrel`: 413, `hedgehog`: 259, `European bison`: 82, `lynx`: 71) plus 8 unresolvable `NaN`s.
  * `Country` contains strictly 6 countries (`Poland`: 192, `Germany`: 149, `Slovakia`: 146, `Hungary`: 145, `Czech Republic`: 123, `Austria`: 78).
* **Physical & Geographic Bounds:**
  * `Weight kg` range: `0.200 kg` – `1,100.0 kg` (0 non-positive values).
  * `Body Length cm` range: `11.0 cm` – `350.0 cm` (0 non-positive values).
  * `Latitude` range: `47.32°` – `52.85° N`; `Longitude` range: `11.07°` – `23.92° E`.
* **Uniqueness:** `0` duplicate rows remain (`animal.duplicated().sum() == 0`).

---

## Files

* [`animal-data-cleaned.ipynb`](animal-data-cleaned.ipynb) — Full exploratory analysis, coordinate cross-checks, cleaning pipeline, and verification outputs.
* `animal_data_cleaned.csv` — Cleaned dataset exported from the notebook (`833` rows × `10` columns).

---

## Tools

Python, pandas, NumPy, Kaggle Notebook
