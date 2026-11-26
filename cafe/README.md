# Cafe Sales Data Cleaning

Cleaning a dirty cafe sales dataset with Python (pandas).

## Data Source
Kaggle: [Cafe Sales - Dirty Data for Cleaning Training](https://www.kaggle.com/datasets/ahmedmohamed2003/cafe-sales-dirty-data-for-cleaning-training)
Raw data: 10,000 rows × 8 columns, all read as text (`object`).

## Result
| Stage | Rows |
|---|---|
| Raw | 10,000 |
| Cleaned | 9,485 (94.9% retained) |

After cleaning, no column has missing values except `Transaction Date`
(435 rows, kept as NaT). There are no duplicate rows, and
`Total Spent = Quantity × Price Per Unit` holds for every row.

## Raw Data Profile
| Column | Missing (raw NaN) | Placeholder text (`ERROR`/`UNKNOWN`) | Total missing after placeholder → NaN |
|---|---|---|---|
| Transaction ID | 0 | 0 | 0 |
| Item | 333 | 636 | 969 |
| Quantity | 138 | 341 | 479 |
| Price Per Unit | 179 | 354 | 533 |
| Total Spent | 173 | 329 | 502 |
| Payment Method | 2,579 | 599 | 3,178 |
| Location | 3,265 | 696 | 3,961 |
| Transaction Date | 159 | 301 | 460 |

Placeholder strings are stored as regular text, so the true amount of missing
data is higher than a plain `isna()` count suggests.
In total, 3,256 placeholder values were converted to NaN.

## Cleaning Steps
| # | Column(s) | Problem | Action | Rationale |
|---|---|---|---|---|
| 1 | All | 3,256 placeholder strings (`ERROR`, `UNKNOWN`) disguised as data | Replaced with NaN | `isna`/`fillna` cannot detect them otherwise |
| 2 | Quantity, Price Per Unit, Total Spent | Read as text | `pd.to_numeric(errors='coerce')`; Quantity as nullable `Int64` | Needed for calculations |
| 3 | Transaction Date | Text with invalid values | `pd.to_datetime(errors='coerce')` | Proper datetime type |
| 4 | Item, Price Per Unit | Missing values | Filled each other using one-to-one Item ↔ Price mappings | Infer rather than delete |
| 5 | Quantity, Price Per Unit, Total Spent | Missing values | Derived from Total = Quantity × Price | The three fields are deterministically related |
| 6 | Item, Quantity, Price Per Unit | Still missing after inference | Dropped 515 rows | Cannot be inferred reliably; imputing would fabricate data |
| 7 | Payment Method, Location | High missingness (31.8% and 39.6% of cleaned rows) | Filled 3,018 and 3,760 values with `Unknown` | Descriptive categories, not inferable, too many rows to drop |
| 8 | Transaction Date | 435 missing | Kept as NaT | Cannot be inferred; imputing would fabricate timestamps |

## Validation
- Duplicate Transaction IDs: 0
- Rows where `Total Spent ≠ Quantity × Price Per Unit`: 0
- Quantity range 1–5, Price Per Unit range 1–5, Total Spent range 1–25
- Notebook runs top to bottom with Restart & Run All

## Notes
An earlier run with a different cleaning order kept 9,068 rows. Deriving
missing values from the Total = Quantity × Price relationship before dropping
rows retained 417 more rows, and all consistency checks still pass.

## Files
- `cleaning.ipynb`: full cleaning process
- `sales_clean.csv`: cleaned output

## Tools
Python, pandas, Kaggle Notebook
