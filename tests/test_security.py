import pytest

import database
from conftest import login, post_form, ticket_count


def test_valid_login_establishes_session(client):
    response = login(client)
    assert response.status_code == 302
    assert response.headers["Location"] == "/tickets"
    assert client.get("/tickets").status_code == 200


def test_anonymous_private_request_redirects_to_login(client):
    response = client.get("/tickets", follow_redirects=False)
    assert response.status_code == 302
    assert response.headers["Location"] == "/login"


@pytest.mark.skip(reason="Exercise 1: finish the invalid login assertions")
def test_invalid_login_does_not_authenticate(client):
    response = login(client, password="wrong-for-fixture")
    # TODO Exercise 1: check the login response and the next private GET.


@pytest.mark.skip(reason="Exercise 1: activate the owner-positive regression test")
def test_owner_can_open_ticket(client):
    assert login(client).status_code == 302
    response = client.get("/tickets/1")
    # TODO Exercise 1: assert the contract status and the owner's title.


@pytest.mark.skip(reason="Exercise 1: add the non-owner denial assertions")
def test_non_owner_is_denied(client):
    assert login(client).status_code == 302
    response = client.get("/tickets/3")
    # TODO Exercise 1: assert status and the absence of Bob's title.


@pytest.mark.skip(reason="Exercise 1: verify invalid submissions cannot write")
def test_invalid_title_does_not_write(app, client):
    assert login(client).status_code == 302
    before = ticket_count(app)
    response = post_form(
        client, "/tickets/new", {"title": "   ", "description": "Valid details."}
    )
    # TODO Exercise 1: verify the response, message and count after the request.


def test_listing_and_search_remain_owner_scoped(client):
    assert login(client).status_code == 302
    for query in [{}, {"q": "Laptop"}]:
        response = client.get("/tickets", query_string=query)
        assert response.status_code == 200
        html = response.get_data(as_text=True)
        assert "Laptop battery" in html
        assert "Laptop loan" not in html


def test_missing_csrf_is_rejected(app, client):
    assert login(client).status_code == 302
    before = ticket_count(app)
    response = client.post(
        "/tickets/new", data={"title": "Valid title", "description": "Valid details."}
    )
    assert response.status_code == 400
    assert "Form verification failed." in response.get_data(as_text=True)
    assert ticket_count(app) == before


def test_internal_error_has_generic_response(client, monkeypatch):
    assert login(client).status_code == 302

    def simulated_failure(*_args):
        raise RuntimeError("SIMULATED_DB_MARKER")

    monkeypatch.setattr(database, "search_tickets", simulated_failure)
    response = client.get("/tickets")
    html = response.get_data(as_text=True)
    assert response.status_code == 500
    assert "Something went wrong." in html
    assert "SIMULATED_DB_MARKER" not in html
    assert "Traceback" not in html
