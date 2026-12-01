"""Source-only example after review. There is no connection or query execution."""


def candidate_statement(owner_id: int, title: str):
    """Return statement text separately from the parameters."""
    return ("SELECT id FROM example WHERE owner_id = ? AND title = ?", (owner_id, title))


display_label = "CLASSROOM DISPLAY LABEL"
