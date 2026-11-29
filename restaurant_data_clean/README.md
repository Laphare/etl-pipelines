# Restaurant Sales Data Cleaning

End-to-end data cleaning and type standardization pipeline for `restaurant_sales_data.csv`, resolving string-encoded numeric/date columns, recoverable missing unit prices and menu items, and unstandardized null payment records into an analysis-ready dataset.

## Data Source

* **Source:** [Kaggle — Restaurant Sales Dirty Data for Cleaning Training](https://www.kaggle.com/datasets/ahmedmohamed2003/restaurant-sales-dirty-data-for-cleaning-training) (`restaurant_sales_data.csv`)
* **Raw Dimensions:** `17,534` rows × `9` columns

## Result

| Metric | Raw | Cleaned |
| :--- | :--- | :--- |
| **Rows** | `17,534` | `17,534` |
| **Columns** | `9` | `9` |
| **Retention Rate** | — | `100.0%` |

* **Missing Values:** `0` missing values in `Order ID`, `Customer ID`, `Category`, `Order Date`, and `Payment Method`. Remaining unrecoverable nulls are preserved transparently (`987` in `Item`; `430` in `Price`, `Quantity`, and `Order Total`) with nullable dtypes (`Float64`, `Int64`) rather than arbitrary statistical imputation.
* **Validation Status:** All arithmetic integrity checks (`Price * Quantity == Order Total`), item-price consistency checks, and uniqueness assertions passed (`0` violations).

## Raw Data Profile

All columns were initially ingested as `str` (`object`) to prevent silent type coercion errors.

| Column | Raw Dtype | Missing Count (%) | Observed Anomalies |
| :--- | :--- | :--- | :--- |
| `Order ID` | `object` | `0` (`0.0%`) | `17,534` unique primary keys (`ORD_XXXXXX`); no anomalies |
| `Customer ID` | `object` | `0` (`0.0%`) | `100` unique customer IDs (`CUST_XXX`); no anomalies |
| `Category` | `object` | `0` (`0.0%`) | `5` clean categories (`Main Dishes`, `Starters`, `Desserts`, `Drinks`, `Side Dishes`) |
| `Item` | `object` | `1,758` (`10.0%`) | `26` valid menu items; `1,758` missing entries (`NaN`) |
| `Price` | `object` | `876` (`5.0%`) | String-encoded floats (`1.0`–`20.0`); `876` missing entries |
| `Quantity` | `object` | `430` (`2.5%`) | String-encoded integers (`1.0`–`5.0`); `430` missing entries |
| `Order Total` | `object` | `430` (`2.5%`) | String-encoded floats (`1.0`–`100.0`); `430` missing entries |
| `Order Date` | `object` | `0` (`0.0%`) | ISO date strings (`YYYY-MM-DD`, `730` distinct dates) stored as text |
| `Payment Method` | `object` | `1,082` (`6.2%`) | `3` valid methods (`Credit Card`, `Cash`, `Digital Wallet`) plus `1,082` missing entries |

* **Structural Notes:** Every order record has a unique `Order ID` (`17,534` unique values across `17,534` rows). In `430` rows, `Quantity` and `Order Total` are simultaneously missing, leaving `Price` unrecoverable when also absent. Within a given `(Category, Price)` pair, menu items map 1-to-1 for unique price points, enabling deterministic `Item` recovery without guesswork.

## Cleaning Steps

| # | Target Column(s) | Issue | Action | Rationale |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `Quantity`, `Price`, `Order Total` | Numeric values stored as raw strings (`object`) | Parsed via `pd.to_numeric(..., errors="coerce")` and cast `Quantity` to pandas nullable `Int64` | Enforces proper numeric types for arithmetic operations while preserving missing entries via `<NA>` |
| 2 | `Order Date` | Date strings stored as `object` | Parsed via `pd.to_datetime(..., errors="coerce")` into `datetime64[ns]` | Enables time-series filtering, sorting, and temporal aggregation |
| 3 | `Price` | `876` missing unit prices where `Quantity` and `Order Total` are known | Imputed deterministically via `Order Total / Quantity` where `Quantity != 0` (`446` rows recovered; `430` unrecoverable rows retained as `<NA>`) | Recovers exact unit prices using algebraic identity without introducing statistical bias |
| 4 | `Item` | `1,758` missing menu item names | Built a lookup table of `(Category, Price)` pairs where `nunique("Item") == 1` and left-merged to fill missing `Item` values (`771` rows recovered; `987` ambiguous/null-price rows left as `NaN`) | Guarantees 100% deterministic item mapping by only imputing `(Category, Price)` combinations that uniquely identify a single menu item |
| 5 | `Payment Method` | `1,082` missing payment method values | Filled missing entries with `"Unknown"` via `.fillna("Unknown")` | Preserves full transaction revenue records for financial reporting while explicitly flagging absent payment metadata |
| 6 | All columns | Potential duplicate records post-imputation | Executed `drop_duplicates()` | Confirms strict row-level uniqueness (`17,534` rows retained) |

## Validation

* **Algebraic Consistency:** Verified `(Price * Quantity) == Order Total` across all non-null rows (`0` mismatches returned).
* **Item-Price Integrity:** Confirmed `0` rows have a populated `(Category, Item)` pair with a missing `Price`.
* **Uniqueness:** Verified `17,534` unique `Order ID` values (`0` duplicate rows).
* **Post-Clean Null Audit (`isna().sum()`):** Confirmed `0` nulls in `Order ID`, `Customer ID`, `Category`, `Order Date`, and `Payment Method`, with expected unrecoverable nulls isolated to `Item` (`987`) and `Price`/`Quantity`/`Order Total` (`430` each).
* **Reproducibility:** Executed the entire notebook top-to-bottom in Kaggle without errors, exporting a clean index-free CSV.

## Files

* `restaurant-data-clean.ipynb` — Exploratory profiling, type casting, deterministic imputation, validation assertions, and CSV export.
* `restaurant_sales_data.csv` — Original raw Kaggle dataset (`17,534` rows).
* `restaurant_data_clean.csv` — Cleaned, schema-standardized dataset (`UTF-8`, `index=False`).

## Tools

* Python 3
* pandas
* NumPy
* Kaggle Notebooks / Jupyter
