# Retail Store Sales Data Cleaning

Cleaning and validating a dirty retail store sales dataset with Python (pandas).

## Data Source

Kaggle: [Retail Store Sales: Dirty for Data Cleaning](https://www.kaggle.com/datasets/ahmedmohamed2003/retail-store-sales-dirty-for-data-cleaning) Raw data: 12,575 rows × 11 columns.

## Result

| Stage | Rows |
| ----- | ----- |
| Raw | 12,575 |
| Cleaned | 11,971 (95.2% retained) |

After cleaning, no column has missing values except `Discount Applied` (3,988 rows, kept as `<NA>`). There are no duplicate rows, and `Total Spent = Quantity × Price Per Unit` holds for every row.

## Raw Data Profile

| Column | Missing (raw NaN) | Non-numeric / invalid text | Total missing after type casting |
| ----- | ----- | ----- | ----- |
| Transaction ID | 0 | 0 | 0 |
| Customer ID | 0 | 0 | 0 |
| Category | 0 | 0 | 0 |
| Item | 1,213 | 0 | 1,213 |
| Price Per Unit | 609 | 0 | 609 |
| Quantity | 604 | 0 | 604 |
| Total Spent | 604 | 0 | 604 |
| Payment Method | 0 | 0 | 0 |
| Location | 0 | 0 | 0 |
| Transaction Date | 0 | 0 | 0 |
| Discount Applied | 4,199 | 0 | 4,199 |

*(Note: Unlike the Cafe dataset, this dataset contains genuine `NaN` values directly in the raw CSV rather than `"ERROR"` / `"UNKNOWN"` placeholder strings.)*

## Cleaning Steps

| # | Column(s) | Problem | Action | Rationale |
| ----- | ----- | ----- | ----- | ----- |
| 1 | `Quantity`, `Price Per Unit`, `Total Spent` | Stored as `object` strings in raw CSV | Cast to `Int64` (`Quantity`) and `float64` (`Price Per Unit`, `Total Spent`) with `errors="coerce"` | Enables arithmetic imputation and preserves nullable integer type for `Quantity` |
| 2 | `Price Per Unit` | 609 missing values | Imputed via `Total Spent / Quantity` | Deterministic recovery where both `Total Spent` and `Quantity` are present (recovers all 609 rows) |
| 3 | `Item` | 1,213 missing values | Built a 1-to-1 `(Category, Price Per Unit) → Item` lookup table from valid rows (`nunique == 1`) and merged back | Each item within a category has a unique unit price (unaffected by `Discount Applied`), recovering all 1,213 rows |
| 4 | `Transaction Date` | Stored as `object` strings | Parsed to `datetime64[ns]` via `pd.to_datetime(..., errors="coerce")` | Standardizes date format for time-series analysis (0 invalid dates) |
| 5 | `Discount Applied` | Stored as `"True"`/`"False"` strings with 4,199 missing values | Mapped to boolean and cast to pandas nullable `boolean` dtype; kept `NaN` as `<NA>` | Cannot be reliably inferred from other columns; preserves missingness without dropping valid sales |
| 6 | `Quantity`, `Total Spent` | 604 rows missing both `Quantity` and `Total Spent` simultaneously | Dropped rows via `dropna(subset=["Quantity", "Total Spent"])` | Two variables missing in `Total Spent = Quantity × Price Per Unit` cannot be deterministically solved |

## Validation

- Duplicate rows (`df.duplicated().sum()`): 0
- `Price Per Unit` and `Item` missing values after imputation: 0
- Notebook runs top to bottom with Restart & Run All

## Files

- `retail-store-sales-data-cleaning-validation.ipynb` : full cleaning and validation process
- `cleaned_retail_store_sales.csv` : cleaned output

## Tools

Python, pandas, Kaggle Notebook
