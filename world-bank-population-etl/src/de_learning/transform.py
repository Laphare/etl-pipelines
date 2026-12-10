import pandas as pd


## PANDAS TRANSFORM DATA

def transform_data(all_records, country_mapping_code, country_mapping_name,indicator_code,start_year,
    end_year):

    if not all_records:
        raise ValueError("No records received")

    df_test = pd.json_normalize(all_records)

    df_clean = df_test[
    [
        "countryiso3code",
        "country.value",
        "indicator.id",
        "date",
        "value"
    ]
    ]
    df_clean = df_clean.rename(
        columns={
            "countryiso3code":"country_code",
            "country.value":"country_name",
            "indicator.id":"indicator_code",
            "date":"year",
            })
    df_clean["year"] =pd.to_numeric(df_clean["year"],errors="coerce").astype("Int64")
    df_clean["value"] =pd.to_numeric(df_clean["value"],errors="coerce").astype("Int64")

    df_clean["country_code"] = df_clean["country_code"].fillna(df_clean["country_name"].map(country_mapping_name))
    df_clean["country_name"] = df_clean["country_name"].fillna(df_clean["country_code"].map(country_mapping_code))
    df_clean["indicator_code"] = df_clean["indicator_code"].fillna(indicator_code)

    ## REMOVE EXACT DUPLICATES

    df_clean = df_clean.drop_duplicates()

    ## CHECK BUSINESS KEY DUPLICATES
    valid_country_codes = country_mapping_code.keys()
    duplicate_mask = df_clean.duplicated(
        subset=["country_code", "indicator_code", "year"],
        keep=False
    )    

    ## REJECTED RECORDS
    rejected_records = df_clean[
        df_clean["country_code"].isna() |
        df_clean["country_name"].isna() |
        df_clean["year"].isna() |
        ~df_clean["country_code"].isin(valid_country_codes)|
        (df_clean["country_name"]!= df_clean["country_code"].map(country_mapping_code))| 
        (df_clean["value"].notna() & (df_clean["value"] < 0))|
        duplicate_mask |
        df_clean["indicator_code"].isna()|
        ~df_clean["year"].between(start_year, end_year)
    ]
    valid_records = df_clean.drop(rejected_records.index)

    assert valid_records["country_code"].notna().all()
    assert valid_records["indicator_code"].notna().all()
    assert valid_records["year"].between(start_year, end_year).all()
    assert valid_records["value"].dropna().ge(0).all()
    assert len(df_clean) == len(valid_records) + len(rejected_records)

    assert not valid_records.duplicated(
        subset=["country_code", "indicator_code", "year"]
    ).any()

    ## FINAL DATAFRAME

    final_df = valid_records[
        [
            "country_code",
            "country_name",
            "indicator_code",
            "year",
            "value"
        ]].copy()
    return final_df, rejected_records


