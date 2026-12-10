
import time
import random
from email.utils import parsedate_to_datetime
from datetime import datetime, timezone
import logging
import requests

from .config import (
    API_TIMEOUT,
    MAX_RETRIES,
    BACKOFF_BASE,
    JITTER_MAX
)


def get_data(session, url, params):

    for attempt in range(MAX_RETRIES):
        try:
            response = session.get(url, params=params, timeout=API_TIMEOUT)
            response.raise_for_status()
            logging.info(f"API request successful. Page: {params['page']}")
            return response

        except (
            requests.exceptions.Timeout,
            requests.exceptions.ConnectionError
        ):
            logging.warning(f"Attempt {attempt + 1} failed.")

            if attempt == (MAX_RETRIES - 1):
                logging.error("Maximum retry attempts reached.")
                raise

            wait_time = BACKOFF_BASE ** attempt
            wait_time += random.uniform(0, JITTER_MAX)
            logging.info(f"Retrying in {wait_time} seconds...")
            time.sleep(wait_time)

        except requests.exceptions.HTTPError as e:
            status_code = e.response.status_code
            logging.warning(f"HTTP error: {status_code}")

            if status_code not in (429, 500, 502, 503, 504):
                logging.error(f"Non-retryable HTTP error: {status_code}")
                raise

            logging.warning(f"Retryable HTTP error: {status_code}")

            if attempt == (MAX_RETRIES - 1):
                logging.error("Maximum retry attempts reached.")
                raise

            retry_after = e.response.headers.get("Retry-After")

            if retry_after is not None:
                try:
                    wait_time = int(retry_after)
                except ValueError:
                    retry_time = parsedate_to_datetime(retry_after)
                    now = datetime.now(timezone.utc)
                    wait_time = (retry_time - now).total_seconds()
                    wait_time = max(0, wait_time)
            else:
                wait_time = BACKOFF_BASE ** attempt
                wait_time += random.uniform(0, JITTER_MAX)

            logging.info(f"HTTP {status_code}. Retrying in {wait_time} seconds...")
            time.sleep(wait_time)
