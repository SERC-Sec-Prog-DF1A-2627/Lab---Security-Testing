# Exercise 2 · Static security analysis with Bandit

**25 minutes · Guided scan and remediation, followed by independent judgement**

Open a terminal in the [Block 1 repository](../README.md) with `.venv` active. If Exercise 1 is incomplete, you can still run the scans and the owner-scoped listing test.

## 1. Scan · 5 minutes

```bash
bandit app.py database.py validation.py
printf 'Bandit exit code: %s\n' "$?"
bandit scan_examples/candidates.py
printf 'Specimen scan exit code: %s\n' "$?"
```

The first scan covers the three Python modules that run the app. The second covers two source-only specimens. Bandit walks a parsed representation of the source to match rules. It reports a test ID, file and line, a severity estimate and its confidence in the match. Take the location back to the source. For these invocations, a found issue gives exit 1 and a scan with no matching issues gives exit 0. A command or parse error needs its own investigation. Use the [captured excerpts](../materials/evidence/bandit-before.txt) if the tool is unavailable.

## 2. Triage · 10 minutes

| Rule | Where to read | Question to answer |
|---|---|---|
| B311 | `app.py`, `tickets`, near `random.choice` | What depends on the choice? Could it affect credentials, ownership or tokens? |
| B608 | `scan_examples/candidates.py`, `candidate_statement` | Where do the SQL structure and the input values become one string? What risk would follow if the string were executed? |
| B105 | `scan_examples/candidates.py`, `sample_password` | Is the value used for authentication or signing? How does the real Flask app create its signing key? |

The specimen file has no Flask imports, database connection or query execution. Treat its B608 alert as evidence of a hazardous construction pattern and explain the consequence if it were connected to a database. B105 flags a suspicious name and string. Inspect the surrounding code before classifying the value. For B311, the tool identifies the call correctly and the application uses it to vary two lines of display copy. The [Block 1 notes](../materials/reference-notes.md) explain how to classify those distinct cases.

Open `app.py` and review the Exercise 1 denial defect. Ask what app behaviour your tests observed and whether the application scan included that behaviour. Preserve the record even when no Bandit rule flagged it.

## 3. Correct and rescan · 5 minutes

In the specimen, revise `candidate_statement` so the statement and its values travel separately. Inspect `search_tickets` in `database.py` first. Its query uses two `?` placeholders and passes a tuple to SQLite. Keeping `owner_id = ?` preserves the scoping constraint. The order of bound values follows the placeholders.

In the specimen only, use this safe SQL shape. Leave the example disconnected.

```python
statement = "SELECT id FROM example WHERE owner_id = ? AND title = ?"
parameters = (owner_id, title)
return statement, parameters
```

For B105, choose a name that reflects a display label. Explain why renaming a *real* embedded secret would fail to remediate it. Inspect the existing signing key in `create_app`. Flask receives a fresh value from `secrets.token_hex(32)` when the process starts.

```bash
bandit scan_examples/candidates.py
bandit app.py database.py validation.py
python -m pytest -v tests/test_security.py -k listing_and_search
```

Expect a clean specimen rescan, B311 still reported in the app and the owner-scoped listing/search test to pass. If there is time, run the full suite. Record the B311 rationale in your register and retain the warning for discussion. A CI gate on the Block 2 baseline can be clean because Block 2 uses fixed display text. Keep the authentication and database code outside the specimen exercise.

## 4. Evaluate · 5 minutes

Complete the [findings register](../materials/worksheets/exercise-2-findings-register.md). Core evidence is one triage row per rule, the observed ownership coverage gap, the revised specimen, rescan and one test result. Mark captured references as offline evidence if you used them. Save your results in [your exercise folder](../solutions/exercise-2/README.md).

**Extension.** Write a narrow exception decision for a confirmed non-applicable match. Define the file, rule, context, decision owner and review trigger. Explain one possible false negative and how a targeted test would improve coverage.

| Symptom | Check |
|---|---|
| `bandit: command not found` | Activate `.venv` and confirm `bandit --version`. |
| B608 persists | Check that the statement is static and that the values are kept outside it. |
| B105 persists | Confirm the reviewed value is display-only and the new name describes that use. |
| B311 remains | This is expected in Block 1. Record its security impact in context. |

**Check your reasoning.** What exactly does a passing list/search test demonstrate after the review? Which owners, strings and paths are still outside that test's evidence?
