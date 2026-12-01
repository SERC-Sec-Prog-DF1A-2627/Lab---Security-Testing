from validation import MAX_TITLE_LENGTH, validate_title


def test_empty_title_is_invalid():
    assert validate_title("") is False


def test_whitespace_title_is_invalid():
    assert validate_title("   ") is False


def test_overlong_title_is_invalid():
    assert validate_title("x" * (MAX_TITLE_LENGTH + 1)) is False


def test_maximum_title_is_valid():
    # Use the contract limit so this detects accidental changes to the boundary.
    assert validate_title("x" * 60) is True
