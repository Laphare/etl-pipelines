# COUNTRY CONFIGURATION

COUNTRY_MAPPING_CODE =  {
    "GBR": "United Kingdom",
    "FRA": "France",
    "DEU": "Germany"
}

COUNTRY_MAPPING_NAME =  {
    name:code
    for code,name in COUNTRY_MAPPING_CODE.items()}


# DATA CONFIGURATION
API_BASE_URL = "https://api.worldbank.org/v2"
INDICATOR_CODE = "SP.POP.TOTL"

START_YEAR = 2000
END_YEAR = 2024
MAX_RETRIES = 3
BACKOFF_BASE = 2
JITTER_MAX = 1
REQUEST_DELAY = 1

## API CONFIGURATION
COUNTRY_CODES = ";".join(COUNTRY_MAPPING_CODE.keys())
PER_PAGE = 5
API_FORMAT = "json"
API_TIMEOUT = 10



URL =(
f"{API_BASE_URL}/country/"
f"{COUNTRY_CODES}/indicator/{INDICATOR_CODE}"
)

PARAMS = {
        "format":API_FORMAT,
        "date":f"{START_YEAR}:{END_YEAR}",
        "per_page":PER_PAGE,
        "page":1,
    }

