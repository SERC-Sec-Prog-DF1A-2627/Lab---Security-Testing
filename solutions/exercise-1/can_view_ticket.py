def can_view_ticket(ticket, viewer_id):
    """Apply the ticket ownership policy before rendering any ticket content."""
    return ticket["owner_id"] == viewer_id
