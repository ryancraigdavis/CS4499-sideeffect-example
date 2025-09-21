import pytest
from sideffects.iterable_example import (
    get_random_number,
    process_multiple_numbers,
    calculate_sum_of_randoms,
)


def test_process_multiple_numbers_with_list_side_effect(mocker):
    """Test using side_effect with a list of values."""
    mock_random = mocker.patch("sideffects.iterable_example.get_random_number")
    expected_values = [5, 10, 15]  # These will be returned in order
    mock_random.side_effect = expected_values

    result = process_multiple_numbers(3)

    expected_result = [10, 20, 30]  # Each value doubled
    assert result == expected_result
    assert mock_random.call_count == 3


def test_calculate_sum_with_list_side_effect(mocker):
    """Test another function using side_effect with a list."""
    mock_random = mocker.patch("sideffects.iterable_example.get_random_number")
    values_to_return = [1, 2, 3, 4]
    mock_random.side_effect = values_to_return

    result = calculate_sum_of_randoms(4)

    assert result == 10
    assert mock_random.call_count == 4
