"""Fixtures and form helpers. Each integration test receives its own app and DB."""

from contextlib import closing
from html.parser import HTMLParser

import pytest

import database
from app import create_app

DEMO_PASSWORDS = {name: value for _, name, value in database.DEMO_USERS}


@pytest.fixture
def app(tmp_path):
    return create_app({
        "TESTING": True,
        # Keep testing mode but allow the 500 handler to return its HTTP response.
        "PROPAGATE_EXCEPTIONS": False,
        "SESSION_COOKIE_SECURE": False,
        "DATABASE": tmp_path / "support-desk-test.sqlite3",
    })


@pytest.fixture
def client(app):
    return app.test_client()


class TokenParser(HTMLParser):
    """Find the hidden token in a genuine form response."""

    token = None

    def handle_starttag(self, tag, attributes):
        fields = dict(attributes)
        if tag == "input" and fields.get("name") == "csrf_token":
            self.token = fields.get("value")


def post_form(client, url, data, *, token_page=None):
    # Reuse the client so its cookie and the token belong to the same session.
    form = client.get(token_page or url)
    assert form.status_code == 200, "The token page must be accessible."
    parser = TokenParser()
    parser.feed(form.get_data(as_text=True))
    assert parser.token, "Expected a CSRF token in the form."
    return client.post(url, data={**data, "csrf_token": parser.token})


def login(client, username="alice", password=None):
    value = DEMO_PASSWORDS[username] if password is None else password
    return post_form(client, "/login", {"username": username, "password": value})


def ticket_count(app):
    with closing(database.connect(app.config["DATABASE"])) as connection:
        return connection.execute("SELECT COUNT(*) FROM tickets").fetchone()[0]
