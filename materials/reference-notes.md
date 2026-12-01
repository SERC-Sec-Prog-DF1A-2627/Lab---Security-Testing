# Block 1 reference notes · Security testing

**Secure Support Desk · Level 6**

## Security requirements as evidence

An authentication test establishes whether the app recognises a valid identity. An ownership test establishes whether that authenticated user may see a particular object. They require different preconditions and assertions. For example, an anonymous request should redirect to sign-in. A signed-in request for a forbidden ticket should return `403` without the ticket content.

A functional test checks expected behaviour for an ordinary action. A security test makes the protected property explicit. A positive control test confirms permitted use still works. A negative control test confirms prohibited use fails safely. Include both to distinguish a working control from a broken feature. A regression test preserves an observed result after future changes.

| Evidence source | What it observes | Example limit |
|---|---|---|
| Unit test | One local function call and output | A valid title rule does not prove the route calls it. |
| Integration test | Interaction among routes, sessions, templates and storage | A few fixtures represent selected cases. |
| SAST | Source or a parsed representation of it | A rule may spot suspicious string construction without understanding ownership policy. |
| DAST | Running application traffic or responses | Anonymous traffic misses private behaviour. |
| SCA | Package identities and advisory data | Does not assess an unpublished weakness or package intent. |

```mermaid
flowchart TB
    E["Security evidence"]
    E --> C["Source: SAST"]
    E --> P["Package versions: SCA"]
    E --> H["Observed HTTP: DAST"]
    E --> T["Specified cases: tests"]
```

In words, code patterns, package matches, HTTP observations and behavioural assertions are different sources of evidence. A convincing assessment explains which property each result supports.

## Read a Flask request from start to finish

A **route** maps HTTP method and path to a function. The app reads form fields and a signed session cookie. Login checks a password hash and establishes a session. On private routes, the session identifies the viewer. The detail route loads a ticket, applies the owner comparison and then passes allowed data to a Jinja template. SQLite stores data. A bound parameter keeps a value separate from the SQL text. Jinja inserts values into HTML and autoescapes user text in the supplied templates.

For browser forms, the app checks a CSRF token on POST. The token links a submitted form to the session. Ownership is still checked separately. In the tests, a helper fetches the form and submits the token with the same client, so a validation test can reach the route itself. A raw POST with no token tests CSRF rejection instead.

```mermaid
sequenceDiagram
    participant P as pytest
    participant C as Flask client
    participant F as Flask route
    participant D as Test SQLite
    P->>C: GET or form POST
    C->>F: Request and session cookie
    F->>D: Query using bound values
    D-->>F: Rows
    F-->>C: Status, headers and HTML
    C-->>P: Response for assertions
```

The client runs in the test process and the route uses a fresh seeded SQLite file for each test. One test can write a ticket without changing another test's initial state.

## Arrange, Act, Assert

| Stage | Unit example | Integration example |
|---|---|---|
| Arrange | Choose a blank title. | Open a fresh client and sign in as Alice. |
| Act | Call `validate_title`. | Request Alice's own ticket. |
| Assert | Expect the Boolean `False`. | Expect status `200` and the intended title. |

Pytest discovers `test_` names, reports assertions and provides reusable fixtures by argument name. `tmp_path` provides the test database location. A fixture can create the app and client before a test runs. Compare a status, body, redirect target or database state as appropriate. An exact status or body marker helps identify *which* control governed the outcome.

## Triage a scanner alert

- **True positive.** The tool raises an alert that corresponds to a real problem in the context being evaluated.
- **False positive.** The tool infers a security problem where the supporting facts show no such problem.
- **False negative.** A real problem within the assessed code or behaviour produces no alert. Explain the tool's intended scope and the evidence for the missed problem.
- **Non-applicable in context.** A tool can accurately identify a code pattern that has no security consequence in this use. For example, a random choice of help text requires no cryptographic unpredictability.

Severity estimates possible impact. Confidence describes certainty about the match under the rule. Neither replaces checking execution context. Residual risk is what remains after the decision, such as an untested path, an assumption or a future change in use.

## Independent route

Start by reading the [captured pytest demo](evidence/pytest-demo.txt). It contrasts a passing eight-character boundary with a temporary regression that rejects it. Complete a representative row from each scenario in the activity worksheet, then work through Exercises 1 and 2. Read the prepared DAST report in the repo walkthrough and answer the reflection prompts. Use the first worked example in each exercise and compare your results with the expected evidence after each step.
