
import time
import requests
import logging

from .config import REQUEST_DELAY
from .api_client import get_data


def extract_data(url, params):
    all_records = []

    with requests.Session() as session_1:
        response = get_data(session_1, url, params)
        data = response.json()

        metadata = data[0]
        total_page = metadata["pages"]

        all_records.extend(data[1])
        time.sleep(REQUEST_DELAY)

        for p in range(2, total_page + 1):
            params = {
                **params,
                "page": p
            }

            response = get_data(session_1, url, params)
            data = response.json()

            records = data[1]
            all_records.extend(records)

            if p < total_page:
                time.sleep(REQUEST_DELAY)

    return all_records
