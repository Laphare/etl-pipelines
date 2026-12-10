import pytest
import pandas as pd


from de_learning.transform import transform_data


def test_transform_data_empty_records():
    with pytest.raises(ValueError, match="No records received"):
        transform_data(
            all_records=[],
            country_mapping_code={"GBR": "United Kingdom"},
            country_mapping_name={"United Kingdom": "GBR"},
            indicator_code="SP.POP.TOTL",
            start_year=2000,
            end_year=2024
        )

def test_transform_data_valid_record():
    all_records = [
        {
            "countryiso3code": "GBR",
            "country": {"value": "United Kingdom"},
            "indicator": {"id": "SP.POP.TOTL"},
            "date": "2000",
            "value": 58892514
        }
    ]

    result, rejected = transform_data(
        all_records=all_records,
        country_mapping_code={"GBR": "United Kingdom"},
        country_mapping_name={"United Kingdom": "GBR"},
        indicator_code="SP.POP.TOTL",
        start_year=2000,
        end_year=2024
    )

    assert len(result) == 1
    assert len(rejected) == 0
    assert result.iloc[0]["country_code"] == "GBR"
    assert result.iloc[0]["year"] == 2000
    assert result.iloc[0]["value"] == 58892514


def test_transform_data_duplicate_records():
    record = {
        "countryiso3code": "GBR",
        "country": {"value": "United Kingdom"},
        "indicator": {"id": "SP.POP.TOTL"},
        "date": "2000",
        "value": 58892514
    }

    all_records = [record, record.copy()]

    result, rejected = transform_data(
        all_records=all_records,
        country_mapping_code={"GBR": "United Kingdom"},
        country_mapping_name={"United Kingdom": "GBR"},
        indicator_code="SP.POP.TOTL",
        start_year=2000,
        end_year=2024
    )

    assert len(result) == 1
    assert len(rejected) == 0



def test_transform_data_business_key_duplicate():
    all_records = [
        {
            "countryiso3code": "GBR",
            "country": {"value": "United Kingdom"},
            "indicator": {"id": "SP.POP.TOTL"},
            "date": "2000",
            "value": 58892514
        },
        {
            "countryiso3code": "GBR",
            "country": {"value": "United Kingdom"},
            "indicator": {"id": "SP.POP.TOTL"},
            "date": "2000",
            "value": 59000000
        }
    ]

    result, rejected = transform_data(
        all_records=all_records,
        country_mapping_code={"GBR": "United Kingdom"},
        country_mapping_name={"United Kingdom": "GBR"},
        indicator_code="SP.POP.TOTL",
        start_year=2000,
        end_year=2024
    )

    assert len(result) == 0


def test_transform_data_negative_population():
    all_records = [
        {
            "countryiso3code": "GBR",
            "country": {"value": "United Kingdom"},
            "indicator": {"id": "SP.POP.TOTL"},
            "date": "2000",
            "value": -100
        }
    ]

    result, rejected = transform_data(
        all_records=all_records,
        country_mapping_code={"GBR": "United Kingdom"},
        country_mapping_name={"United Kingdom": "GBR"},
        indicator_code="SP.POP.TOTL",
        start_year=2000,
        end_year=2024
    )

    assert len(result) == 0
    assert len(rejected) == 1

def test_transform_data_year_out_of_range():
    all_records = [
        {
            "countryiso3code": "GBR",
            "country": {"value": "United Kingdom"},
            "indicator": {"id": "SP.POP.TOTL"},
            "date": "1999",
            "value": 58892514
        }
    ]

    result, rejected = transform_data(
        all_records=all_records,
        country_mapping_code={"GBR": "United Kingdom"},
        country_mapping_name={"United Kingdom": "GBR"},
        indicator_code="SP.POP.TOTL",
        start_year=2000,
        end_year=2024
    )

    assert len(result) == 0
    assert len(rejected) == 1

def test_transform_data_missing_value():
    all_records = [
        {
            "countryiso3code": "GBR",
            "country": {"value": "United Kingdom"},
            "indicator": {"id": "SP.POP.TOTL"},
            "date": "2000",
            "value": None
        }
    ]

    result, rejected = transform_data(
        all_records=all_records,
        country_mapping_code={"GBR": "United Kingdom"},
        country_mapping_name={"United Kingdom": "GBR"},
        indicator_code="SP.POP.TOTL",
        start_year=2000,
        end_year=2024
    )

    assert len(result) == 1
    assert len(rejected) == 0
    assert pd.isna(result.iloc[0]["value"])