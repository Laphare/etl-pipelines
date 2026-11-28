# Cat Breeds Data Cleaning

Systematically cleans `cat_breeds_dirty.csv` (1,103 raw records, 17 columns) using `pandas` and exports `cats_cleaned.csv` (1,071 cleaned records) ready for EDA and modeling.

## Data Source

* **Input**: `cat_breeds_dirty.csv` (`sep=";"`, loaded with `dtype=str` so all 17 columns start as `object`)
* **Output**: `cats_cleaned.csv` (`index=False`)
* **Dimensions**: 1,103 rows × 17 columns raw → 1,071 rows × 17 columns cleaned

## Result

| Metric | Raw (`cat`) | Cleaned (`cats`) | Change / Notes |
| --- | --- | --- | --- |
| Rows | 1,103 | 1,071 | -32 exact duplicate rows (97.1% retained) |
| Columns | 17 | 17 | 0 dropped; typed into `Int64`, `Float64`/`float64`, `boolean`, `object` |
| Age missing (`Age_in_years` / `Age_in_months`) | 31 / 37 | 4 / 4 | Deterministic cross-imputation via `years * 12` and `months / 12` |
| Highest missingness columns | `Breed` (112) | `Breed` (112, 10.5%) | Remaining `NaN`s preserved without speculative imputation |

## Raw Data Profile

Initial `cat.isna().sum()` and `value_counts(ascending=True)` reveal both explicit `NaN`s and free-text / out-of-range placeholders stored as strings:

* `Breed`: 112 missing; spelling variants such as `Ankora`, `My coon`, `wrack doll`, `rack doll`, `Maine loon`, `Angorra`
* `Country`: 75 missing; free-text noise such as `La France!!!!`, `my country`, `with me`, `where I live`, `Vive la France!`, `france`
* `Gender`: 67 missing (`female`, `male`)
* `Latitude` / `Longitude`: 61 missing each (all non-null values within valid geographic bounds)
* `Neutered_or_spayed`: 53 missing (`TRUE`, `FALSE`)
* `Fur_pattern`: 48 missing; non-pattern value `dirty`
* `Allowed_outdoor`: 43 missing; free-text entries such as `I never allow my kitty outside!!!!!` and `I dont allow her outside. I'm a responsible owner`
* `Sleep_time_hours`: 41 missing; impossible hours such as `28` and `32`
* `Eye_colour`: 39 missing; non-colour text such as `cute` and `I dont know. Its pretty!`
* `Age_in_months`: 37 missing; negative values (`-16`, `-53`, `-92`, etc.)
* `Age_in_years`: 31 missing; negative values (`-1.333333333`, `-4.583333333`, etc.)
* `Body_length` / `Weight`: 26 missing each
* `Preferred_food` / `Owner_play_time_minutes`: 21 missing each
* `Fur_colour_dominant`: 13 missing; prompt/question text `what does it mean dominant?`

## Cleaning Steps

| # | Column(s) | Problem | Action | Rationale |
| --- | --- | --- | --- | --- |
| 1 | `Breed` | Case differences, whitespace, and typos (`Ankora`, `My coon`, `wrack doll`) | Lowercase, strip, remove spaces, regex-map variants to `ragdoll`, `maine coon`, `angora`, then `capitalize()` | Consolidates noisy spellings into canonical breed labels |
| 2 | `Fur_colour_dominant`, `Fur_pattern`, `Eye_colour`, `Country` | Mixed casing, padding, and free-text noise (`"what does it mean dominant?"`, `"dirty"`, `"cute"`, `"La France!!!!"`) | Normalize text case/whitespace and replace non-valid strings with `np.nan` or canonical labels (`France`, `UK`, `USA`) | Separates invalid free-text entries from valid categorical values |
| 3 | `Allowed_outdoor`, `Preferred_food` | Sentence answers and junk strings (`"I never allow my kitty outside!!!!!"`, `"a lot of food"`) | Keep only allowed domain values (`TRUE`/`FALSE` and `wet`/`dry`) via `.where(..., .isin(...))` | Coerces out-of-domain strings to `NaN` cleanly |
| 4 | Numeric & boolean fields | All columns read as `object` strings | Convert integer fields to `Int64`, continuous fields to `Float64`/`float64`, and map `Neutered_or_spayed` to `boolean` | Enables numeric math, range checks, and nullable types without losing `NaN`s |
| 5 | `Age_in_months`, `Age_in_years` | Negative sign errors and partial missingness across the two age columns | Take `.abs()`, fill `Age_in_months` from `Age_in_years * 12` (rounded to `Int64`) and `Age_in_years` from `Age_in_months / 12` (`.round(2)`) | Fixes sign inversions and deterministically recovers paired age values |
| 6 | `Sleep_time_hours`, `Weight` | Physically implausible values (`Sleep_time_hours` greater than or equal to 24, `Weight` greater than or equal to 50) | Mask out-of-range values to `NaN` using `.where(...)` | Prevents extreme impossible values from skewing downstream statistics |
| 7 | All columns, `Latitude`, `Longitude` | Duplicate rows and spatial coordinate bounds | Run `drop_duplicates()` (1,103 → 1,071 rows) and verify `Latitude` in `[-90, 90]`, `Longitude` in `[-180, 180]` | Removes exact duplicates and confirms valid spatial coordinates |

## Validation

* **Deduplication**: `drop_duplicates()` reduces row count from 1,103 to 1,071 (-32 rows).
* **Age consistency**: Cross-checking `abs(Age_in_years - Age_in_months / 12) > 0.05` across records with both fields non-null returns `0` mismatches; remaining age missingness drops to 4 rows (0.4%) each.
* **Spatial bounds**: Both `invalid_lat.sum()` (`[-90, 90]`) and `invalid_lon.sum()` (`[-180, 180]`) equal `0`, with no `(0, 0)` placeholder coordinates.
* **Missingness audit**: Final `isna().sum()` and percentage table confirms `Breed` (112, 10.5%) and `Country` (78, 7.3%) have the highest remaining missingness.

## Notes

* **Why remaining `NaN`s are not imputed**:
1. *No strict 1-to-1 mapping*: Cross-tabulations show only distributional tendencies between breed and fur pattern, dominant fur colour, or eye colour (e.g., `Body_length > 70` leans toward `Maine coon` among known breeds, but does not cover all missing-breed rows).
2. *No mode or bounding-box guessing*: Mode imputation inflates majority classes and distorts distributions, while inferring `Country` from min/max latitude/longitude bounding boxes risks misclassifying overlapping regions such as `USA` and `Canada`.
3. *Preserving analytical fidelity*: Keeping unresolved `NaN`s avoids introducing synthetic bias into EDA and downstream models.



## Files & Tools

* **Notebook**: `Cat Breeds Data Cleaning/Cat Breeds Data Cleaning.ipynb`
* **Output**: `cats_cleaned.csv`
* **Tools**: Python, `pandas`, `numpy`
