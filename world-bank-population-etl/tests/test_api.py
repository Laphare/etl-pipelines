from unittest.mock import Mock

from de_learning.api_client import get_data


def test_get_data_success():
    session_test = Mock()
    response = Mock()

    session_test.get.return_value = response

    result = get_data(
        session=session_test,
        url="https://api.worldbank.org/v2/country/GBR/indicator/SP.POP.TOTL",
        params={"page": 1}
    )

    assert result == response
    session_test.get.assert_called_once_with(
        "https://api.worldbank.org/v2/country/GBR/indicator/SP.POP.TOTL",
        params={"page": 1},
        timeout=10  # 暂时需要根据你的 config.py 中 API_TIMEOUT 的实际值调整
    )
    response.raise_for_status.assert_called_once()

