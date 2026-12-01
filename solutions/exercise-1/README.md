# Exercise 1 · Worked security tests and ownership check

| Exemplar | Where it goes in the starter |
|---|---|
| [Completed unit tests](validation_tests.py) | `tests/test_validation.py` |
| [Completed integration tests](security_tests.py) | `tests/test_security.py` |
| [Ownership check](can_view_ticket.py) | Replace the `can_view_ticket` function in `app.py`. |

Use a clean copy of the starter to run this example without overwriting your work. Copy the completed test files to the destinations shown and keep the supplied `tests/conftest.py` fixtures. With the virtual environment active, run `python -m pytest -v` from the repository root. The owner's ticket test should fail and 12 tests should pass. Apply the ownership check and rerun. All 13 core tests should pass.

The owner test checks for a successful response with the expected ticket. The non-owner test also checks that the denied response contains no private ticket title. The invalid-title test submits a valid CSRF token so its validation and database assertions test the intended control. See the [exercise walkthrough](../../exercises/exercise-1-security-tests.md) for the stages of the task.
