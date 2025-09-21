import pytest
import requests
from sideffects.function_example import (
    fetch_user_data,
    get_user_names,
)


@pytest.mark.parametrize("user_ids,expected_names,expected_call_count", [
    pytest.param([1, 2, 3], ["Alice", "Bob", "Charlie"], 3, id="three_different_users"),
    pytest.param([2, 2], ["Bob", "Bob"], 2, id="duplicate_user_calls"),
    pytest.param([1, 2, 5], ["Alice", "Bob", "Unknown"], 3, id="mixed_known_and_unknown_users"),
])
def test_get_user_names_with_function_side_effect(mocker, user_ids, expected_names, expected_call_count):
    def mock_fetch_user_data(user_id):
        """Custom side_effect function that returns different data based on user_id."""
        user_data_map = {
            1: {"name": "Alice", "email": "alice@example.com"},
            2: {"name": "Bob", "email": "bob@example.com"},
            3: {"name": "Charlie", "email": "charlie@example.com"},
        }
        if user_id in user_data_map:
            return user_data_map[user_id]
        else:
            return {"name": "Unknown", "email": "unknown"}

    # Mock the fetch_user_data function with our custom side_effect
    mock_fetch = mocker.patch("sideffects.function_example.fetch_user_data")
    mock_fetch.side_effect = mock_fetch_user_data

    result = get_user_names(user_ids)

    assert result == expected_names
    assert mock_fetch.call_count == expected_call_count
