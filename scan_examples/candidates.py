"""Source-only Bandit specimens. The Flask application never imports this file."""


def candidate_statement(owner_id: int, title: str) -> str:
    """A text-only specimen for reviewing SQL construction."""
    return f"SELECT id FROM example WHERE owner_id = {owner_id} AND title = '{title}'"


# Printed example copy only. The name is deliberately misleading for triage.
sample_password = "CLASSROOM DISPLAY LABEL"
