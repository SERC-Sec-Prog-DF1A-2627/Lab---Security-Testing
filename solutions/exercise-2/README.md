# Exercise 2 · Worked Bandit remediation

[candidates.py](candidates.py) is the corrected version of `scan_examples/candidates.py`. It returns a fixed SQL statement and a separate tuple of values. The parameters follow the order of the placeholders, including the owner filter. The display-only string uses a name that describes its purpose.

From the repository root with the virtual environment active, run `bandit solutions/exercise-2/candidates.py` to check the exemplar directly. Expect exit 0. If you apply it to a clean exercise copy, rerun `bandit scan_examples/candidates.py` and `python -m pytest -v tests/test_security.py -k listing_and_search` there. The application scan still reports the decorative `random.choice` call discussed in the [exercise](../../exercises/exercise-2-bandit.md).
