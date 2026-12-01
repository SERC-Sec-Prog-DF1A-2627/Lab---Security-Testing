"""Pure rules shared by the route and its unit tests."""

MAX_TITLE_LENGTH = 60
MAX_DESCRIPTION_LENGTH = 500
MAX_QUERY_LENGTH = 80


def validate_title(title: str) -> bool:
    """The trimmed title must contain between 1 and 60 characters."""
    return 1 <= len(title.strip()) <= MAX_TITLE_LENGTH


def validate_description(description: str) -> bool:
    """The trimmed description must contain between 1 and 500 characters."""
    return 1 <= len(description.strip()) <= MAX_DESCRIPTION_LENGTH
