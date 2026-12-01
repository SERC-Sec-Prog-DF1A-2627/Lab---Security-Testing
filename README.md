# Lab - Security testing and static analysis

Cloud Security and Secure Programming · Level 6 · Week commencing 30 November 2026 · 120 minutes

This repository contains everything you need for one 120-minute block. Follow the timed instructions in order, whether you are in class or catching up independently.

## Start here

1. Read the [Block 1 reference notes](materials/reference-notes.md) and complete the [test-design worksheet](materials/worksheets/activity-1a-test-plan.md).
2. Follow [Exercise 1 – pytest](exercises/exercise-1-security-tests.md) and fill in the [remediation log](materials/worksheets/exercise-1-remediation-log.md).
3. Follow [Exercise 2 – Bandit](exercises/exercise-2-bandit.md) and use the [findings register](materials/worksheets/exercise-2-findings-register.md).
4. Read the [local passive DAST walkthrough](materials/dast-walkthrough.md) and complete the [reflection](materials/worksheets/block-1-reflection.md).

## Set up and run

1. Accept your private Classroom50 assignment. In your GitHub repository use **Code → Codespaces → Create codespace on main** or the branch your tutor specifies. Wait for the post-create package installation.
2. In a Bash terminal at the repository root, activate the provided environment and check it.

   ```bash
   source .venv/bin/activate
   python --version
   python -m pip check
   python -m pytest -v
   ```

   Expect Python 3.14.10 and `No broken requirements found.` The starter run has **6 passed and 7 skipped**. The skips are marked exercise tasks. Detail pages deny every viewer until the owner policy is completed.
3. In a Codespace, start the app with the command below. Use the **Ports** tab to open port 5000 in the browser. Its visibility should be **Private**. Leave this terminal running and open a second terminal for tests. Activate the environment again there.

   ```bash
   python -m flask --app app run --host 0.0.0.0 --port 5000
   ```

   With a local Linux setup, bind to loopback with `python -m flask --app app run --port 5000`, then open `http://127.0.0.1:5000/login`. Keep debug mode off.
4. Sign in as `alice` / `support-alice-lab` or `bob` / `support-bob-lab`. Use only these classroom fixtures. Alice owns tickets 1–2 and Bob owns ticket 3. See the [security contract](SECURITY-CONTRACT.md) for titles, routes and the required responses.

### Set up manually if the environment is missing

Run from the repository root in a Python 3.14 Linux shell. For the ZIP path, extract all files first, including the hidden configuration folders.

```bash
python3.14 -m venv .venv
source .venv/bin/activate
python -m pip install --only-binary=:all: -r requirements.txt -r requirements-dev.txt
python -m pip check
```

If PyPI is unavailable and the tutor supplied a compatible `wheelhouse` folder, use `python -m pip install --no-index --find-links wheelhouse --only-binary=:all: -r requirements.txt -r requirements-dev.txt`. Scanner reports provided with the exercises let you reason from evidence while infrastructure is unavailable.

### Reset the local demo

Stop the development server with **Ctrl+C**. Run the command below from your activated environment and start Flask again. It restores only the marked demo database in `instance/support-desk.sqlite3`. The app uses fresh session-signing keys on restart, so sign in again.

```bash
python -m flask --app app reset-demo
```

Tests get independent temporary databases. Use Git diff or a fresh extraction of the starter ZIP for code recovery and keep copies of your edits.

## Application files

| File | What it does |
|---|---|
| `app.py` | Creates the app, registers routes and response/error handlers, checks the session and applies the ownership policy before rendering. |
| `database.py` | Builds and seeds SQLite tables, stores password hashes, and uses bound parameters for queries. |
| `validation.py` | Contains small functions for application input rules. |
| `templates/` | Jinja inserts context values into HTML and escapes text by default. The forms include hidden CSRF fields. |
| `tests/conftest.py` | Provides a temporary database, Flask test client, and helpers to send genuine CSRF tokens. |
| `requirements.txt` and `requirements-dev.txt` | Pin the app packages and the assessment tools separately. |
| `.devcontainer/` | Selects a Python image and installs dependencies for a new Codespace. |
| `solutions/` | Folders for your own completed work and evidence. Use each exercise link below to get started. |

## If setup stalls

| What you see | Next check |
|---|---|
| Wrong Python version | Confirm the Codespace creation completed. In VS Code use **Codespaces: Rebuild Container** if the container configuration was added later. For a local terminal, activate the Python 3.14 virtual environment. |
| `No module named flask` or command missing | Run `source .venv/bin/activate` from the repo root and `python -m pip check`. If needed use the manual setup above. |
| Port unavailable or public preview | Confirm Flask is running on 5000 and that the Codespaces port is Private. In a local setup, open loopback directly. |
| Form returns `400` after restart | Refresh the form and sign in again. The previous session and token belonged to the earlier process. |
| Seed IDs differ after creating tickets | Restore the demo with `reset-demo`. Tests manage their own seed data. |

## Learning use

Use the app privately with the supplied fictional data. The repository contains exercises and teaching fixtures for a disposable workspace.

## Your exercise folders

- [Exercise 1](solutions/exercise-1/README.md)
- [Exercise 2](solutions/exercise-2/README.md)
