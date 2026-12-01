# Exercise 1 · Security-focused unit and integration tests

**45 minutes · Core with optional extensions**  
Start in your [Block 1 repository](../README.md). The [security contract](../SECURITY-CONTRACT.md) is the oracle. It describes the behaviour you should assert.

## 1. Orient · 5 minutes

Activate the environment in the terminal and run the supplied tests.

```bash
source .venv/bin/activate
python -m pytest -v
```

Expect **6 passed, 7 skipped** in a fresh starter. Pytest looks inside `tests/` for files and functions starting with `test_`. `-v` lists the individual tests. A skip is an unfinished exercise task declared with a decorator above the function. A failure means pytest ran an assertion or encountered an error. For this exercise, remove a task's `@pytest.mark.skip(...)` line after filling in the body.

```mermaid
flowchart LR
    T["pytest test"] --> C["Flask test client"]
    C --> R["Route and controls"]
    R --> D["Temporary SQLite file"]
    R --> H["Jinja response"]
    H --> T
```

In words, pytest sends a request through a Flask test client, which invokes the route within Python. The route reads the test database and renders a response. The test checks status, headers, body or state. You can stop a browser preview while running tests. Each integration test uses a new seeded SQLite file from pytest's `tmp_path`, so another test's edits or session cannot change its result.

## 2. Unit tests · 10 minutes

Open `tests/test_validation.py`. Read the worked example.

```python
from validation import validate_title

def test_empty_title_is_invalid():
    assert validate_title("") is False
```

The import refers to the function in `validation.py`. The name describes the claim and makes the function discoverable. Python calls `validate_title("")` with an empty string. The function trims the string, measures its length and returns a Boolean. The assertion passes only if the function returns the Boolean `False`. Think of this as **Arrange** (input), **Act** (call), **Assert** (expected result); a short test can combine those in one line.

Complete three named tasks. Remove `pass` and the skip marker from each.

| Function | Your input and result |
|---|---|
| `test_whitespace_title_is_invalid` | Use spaces only. A title with no characters after trimming is invalid. |
| `test_overlong_title_is_invalid` | Build a string with `"x" * (MAX_TITLE_LENGTH + 1)`. Assert rejection for 61 characters. |
| `test_maximum_title_is_valid` | Use the contract boundary, 60 characters. Assert acceptance. Using the literal contract limit helps catch accidental changes to the constant or comparison. |

```bash
python -m pytest -v tests/test_validation.py
```

Expect four passing tests. For an extension later, add a title with spaces around exactly 60 characters and explain why it is valid.

## 3. Integration tests · 15 minutes

Open `tests/test_security.py` and read the existing valid-login and anonymous-access tests. The argument `client` is provided by a pytest **fixture** defined in `tests/conftest.py`. That fixture creates a Flask test client for the temporary app. Its cookie jar keeps the sign-in session across requests in the same test.

- `login(client)` gets `/login`, reads the form's CSRF token, then posts the fictional Alice credentials with that token. `login(client, password="wrong-for-fixture")` uses a wrong password and the same genuine token mechanism.
- `client.get("/tickets", follow_redirects=False)` returns the redirect itself. `response.status_code` gives the HTTP status. `response.headers["Location"]` gives its destination.
- `response.get_data(as_text=True)` gives the HTML as a string. Looking for a specific title can distinguish the intended page from a generic response.

Complete `test_invalid_login_does_not_authenticate` semi-independently. Check `401` after the wrong credentials and use the anonymous worked example to check a later `GET /tickets` redirects to `/login`. Remove the skip.

For `test_owner_can_open_ticket`, keep the provided sign-in and GET. Add these assertions and remove the skip.

```python
    assert response.status_code == 200
    assert "Laptop battery" in response.get_data(as_text=True)
```

For `test_non_owner_is_denied`, keep the supplied GET for Alice's non-owner case. Use the contract to choose the status. Add a second assertion using `not in` so the test independently checks that Bob's title is absent. Remove the skip.

Complete `test_invalid_title_does_not_write`. The helper `post_form` visits the form and posts valid CSRF plus the sample fields. A valid description keeps the title as the variable under test. Use the validation text **Enter a title** to distinguish its `400` from a token error. Assert `ticket_count(app) == before`. This checks the state as well as the HTTP response. Remove the skip. The provided internal error example replaces the search helper in just that test with a deterministic simulated failure. Compare the response body assertions with the exception's internal marker.

## 4. Red and green · 10 minutes

Run the two ownership tests before changing the route policy.

```bash
python -m pytest -v tests/test_security.py -k "owner_can_open_ticket or non_owner_is_denied"
```

Expect the owner's test to fail with `assert 403 == 200` and the non-owner test to pass. Save those lines in the log. Here the starter fails closed and denies access to everyone. Its response still protects Bob's ticket. The positive test exposes an unnecessary denial for Alice.

Find `can_view_ticket` above `create_app` in `app.py`. Read its call site in `ticket_detail`. A `sqlite3.Row` lets you look up the stored owner's integer ID by name. The signed session gives the viewer's ID. Replace the placeholder body with this comparison, keeping the route's denial branch.

```python
def can_view_ticket(ticket, viewer_id):
    """Apply the ticket ownership policy before rendering any ticket content."""
    return ticket["owner_id"] == viewer_id
```

Rerun the same two tests. Expect both to pass. Then run `python -m pytest -v`. With the seven tasks completed and the exact starter tests retained, expect **13 passed**. Explain why using only the owner test could miss an implementation that gives everyone access, and why using only the denied case missed the starter regression.

## 5. Evidence · 5 minutes

Complete the [remediation log](../materials/worksheets/exercise-1-remediation-log.md) and save your code. The minimum evidence is the completed validation cases, invalid-login and ownership assertions, invalid-submission database check, and the before/after ownership output with a limitation. Place your log or links in [your exercise folder](../solutions/exercise-1/README.md).

**Extensions.** Add your own Bob-owner positive test, a valid-token logout test (use `post_form(client, "/logout", {}, token_page="/tickets")`), a 61-character integration case, or verify that benign markup in a ticket is rendered as text. Record which claims remain untested.

| Symptom | Check |
|---|---|
| Test is skipped | The skip decorator is still present. |
| `ModuleNotFoundError` | Activate the virtual environment and run `python -m pytest` at the repo root. |
| A followed redirect looks like `200` | Check the immediate result with redirects disabled. |
| Creation returns `400` but your message assertion fails | Distinguish CSRF rejection from validation. Call the helper with the same signed-in client and look at the body. |
| The owner remains denied after the repair | Confirm Alice is logged in and the seed ticket is 1. Check that `can_view_ticket` compares the stored owner and viewer ID. |

**Check your reasoning.** Why does the valid-token helper give stronger evidence about server validation than a raw POST that receives `400`?
