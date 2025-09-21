# Side Effects Examples with pytest-mock

This repository demonstrates two key patterns for using `side_effect` with `magic-mock` in pytest, specifically using `pytest-mock` and `mocker.patch()`.

## Overview

Side effects in mocking allow you to control what happens when a mocked function is called. This project shows two main approaches:

1. **Iterable Side Effects** - Using lists to return predetermined values in sequence
2. **Function Side Effects** - Using custom functions with embedded logic for complex scenarios

## Project Structure

```
src/sideffects/
├── __init__.py
├── iterable_example.py     # Functions that demonstrate iterable side effects
└── function_example.py     # Functions that demonstrate function side effects

tests/
├── __init__.py
├── test_iterable_example.py    # Tests showing side_effect with lists
└── test_function_example.py    # Tests showing side_effect with functions
```

## Examples

### 1. Iterable Side Effects

**Location:** `src/sideffects/iterable_example.py` and `tests/test_iterable_example.py`

Shows how to use `side_effect` with a list of values. Each call to the mocked function returns the next value from the list.

```python
# Example usage in test
mock_random = mocker.patch("sideffects.iterable_example.get_random_number")
expected_values = [5, 10, 15]  # These will be returned in order
mock_random.side_effect = expected_values

result = process_multiple_numbers(3)  # Calls get_random_number 3 times
# Results: [10, 20, 30] (each value doubled)
```

**Key Features:**
- Sequential value return from a predefined list
- Automatic `StopIteration` when list is exhausted
- Simple and predictable for testing deterministic scenarios

### 2. Function Side Effects

**Location:** `src/sideffects/function_example.py` and `tests/test_function_example.py`

Demonstrates using `side_effect` with custom functions that can implement complex logic based on input arguments.

```python
# Example usage in test
def mock_fetch_user_data(user_id):
    """Custom side_effect function with embedded logic."""
    user_data_map = {
        1: {"name": "Alice", "email": "alice@example.com"},
        2: {"name": "Bob", "email": "bob@example.com"},
        3: {"name": "Charlie", "email": "charlie@example.com"},
    }
    if user_id in user_data_map:
        return user_data_map[user_id]
    else:
        return {"name": "Unknown", "email": "unknown"}

mock_fetch = mocker.patch("sideffects.function_example.fetch_user_data")
mock_fetch.side_effect = mock_fetch_user_data
```

**Key Features:**
- Dynamic responses based on input parameters
- Complex logic embedded directly in tests
- Ability to simulate different API responses, errors, and edge cases

### 3. Parametrized Tests with pytest.param

The function side effect example includes parametrized tests using `pytest.param` with descriptive IDs:

```python
@pytest.mark.parametrize("user_ids,expected_names,expected_call_count", [
    pytest.param([1, 2, 3], ["Alice", "Bob", "Charlie"], 3, id="three_different_users"),
    pytest.param([2, 2], ["Bob", "Bob"], 2, id="duplicate_user_calls"),
    pytest.param([1, 2, 5], ["Alice", "Bob", "Unknown"], 3, id="mixed_known_and_unknown_users"),
])
```

This creates readable test output:
- `test_get_user_names_with_function_side_effect[three_different_users] PASSED`
- `test_get_user_names_with_function_side_effect[duplicate_user_calls] PASSED`
- `test_get_user_names_with_function_side_effect[mixed_known_and_unknown_users] PASSED`

## Installation and Usage

### Prerequisites
- Python 3.11+
- UV package manager

### Setup

1. Clone the repository
2. Install dependencies:
   ```bash
   uv sync
   ```

3. Install the package in editable mode:
   ```bash
   uv pip install -e .
   ```

### Running Tests

Run all tests:
```bash
uv run pytest tests/ -v
```

Run specific test files:
```bash
uv run pytest tests/test_iterable_example.py -v
uv run pytest tests/test_function_example.py -v
```

## Dependencies

- **Runtime:** `requests>=2.31.0`
- **Development:** 
  - `pytest>=8.4.2`
  - `pytest-mock>=3.15.1`
  - `mock>=5.2.0`

## Key Learning Points

1. **Iterable Side Effects** are perfect for:
   - Testing functions that make multiple calls with predictable return values
   - Scenarios where you need sequential, predetermined responses
   - Simple mocking where order matters

2. **Function Side Effects** are ideal for:
   - Complex logic that depends on input parameters
   - Simulating different API responses based on input
   - Testing error conditions and edge cases
   - Stateful behavior simulation

3. **Best Practices Demonstrated:**
   - Always use `mocker.patch()` from pytest-mock
   - Verify call counts with `assert mock.call_count == expected`
   - Use `pytest.param` with IDs for readable parametrized tests
   - Keep side effect functions simple and focused on the test scenario

## Example Output

When running the tests, you'll see clear, descriptive output:

```
tests/test_function_example.py::test_get_user_names_with_function_side_effect[three_different_users] PASSED
tests/test_function_example.py::test_get_user_names_with_function_side_effect[duplicate_user_calls] PASSED
tests/test_function_example.py::test_get_user_names_with_function_side_effect[mixed_known_and_unknown_users] PASSED
tests/test_iterable_example.py::test_process_multiple_numbers_with_list_side_effect PASSED
tests/test_iterable_example.py::test_calculate_sum_with_list_side_effect PASSED
```

This demonstrates both side effect patterns working correctly with clear, maintainable test code.
