def assert_status(response, expected: int = 200):
    """Assert HTTP status code matches expected value."""
    assert response.status_code == expected, (
        f"Expected {expected}, got {response.status_code} for URL: {response.url}"
    )


def assert_json_keys(data: dict, required_keys: list):
    """Assert all required keys exist in a JSON response body."""
    missing = [k for k in required_keys if k not in data]
    assert not missing, f"Missing keys in response: {missing}"


def assert_not_empty(value, field_name: str):
    """Assert a field is not None or empty."""
    assert value is not None and value != [] and value != {}, (
        f"Field '{field_name}' should not be empty"
    )


def assert_positive_int(value, field_name: str):
    """Assert a value is a positive integer."""
    assert isinstance(value, int) and value > 0, (
        f"Field '{field_name}' should be a positive integer, got: {value}"
    )
