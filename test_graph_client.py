from unittest.mock import Mock, patch
from graph_client import get_all_pages

throttled = Mock()
throttled.status_code = 429
throttled.headers = {"Retry-After": "2"}

success = Mock()
success.status_code = 200
success.json.return_value = {
    "value": [{"name": "Alice"}]
}

with patch("graph_client.get_access_token", return_value="test-token"):
    with patch("graph_client.requests.get",
               side_effect=[throttled, success]) as api:
        with patch("graph_client.time.sleep") as sleep:

            records = get_all_pages("https://example.com/users")

            assert len(records) == 1
            assert api.call_count == 2
            assert api.call_args_list[0] == api.call_args_list[1]
            sleep.assert_called_once_with(2)

print("PASS: Throttling and retry handling")
throttled.headers = {}

with patch("graph_client.get_access_token", return_value="test-token"):
    with patch("graph_client.requests.get", return_value=throttled) as api:
        with patch("graph_client.time.sleep") as sleep:

            try:
                get_all_pages("https://example.com/users")

            except RuntimeError as error:
                assert str(error) == "Maximum retries exceeded"

            else:
                raise AssertionError("Expected RuntimeError")

            assert api.call_count == 6
            assert sleep.call_count == 5
            assert [c.args[0] for c in sleep.call_args_list] == [
                1, 2, 4, 8, 16
            ]

print("PASS: Maximum retries and exponential backoff")