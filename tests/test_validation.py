import pytest

from validation import MAX_TITLE_LENGTH, validate_title


def test_empty_title_is_invalid():
    assert validate_title("") is False


@pytest.mark.skip(reason="Exercise 1: add a whitespace test")
def test_whitespace_title_is_invalid():
    # TODO Exercise 1: choose a string with spaces and assert the rule.
    pass


@pytest.mark.skip(reason="Exercise 1: add an overlong-title test")
def test_overlong_title_is_invalid():
    # TODO Exercise 1: use MAX_TITLE_LENGTH to make the input one character too long.
    pass


@pytest.mark.skip(reason="Exercise 1: add the valid boundary test")
def test_maximum_title_is_valid():
    # TODO Exercise 1: use the exact contract limit and assert that it is valid.
    pass
