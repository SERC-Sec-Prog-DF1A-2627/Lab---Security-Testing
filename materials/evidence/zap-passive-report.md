# Secure Support Desk · Captured local passive scan

**Observed 1 December 2026 · ZAP 2.17.1 · Anonymous loopback traffic**

The app ran on `http://127.0.0.1:5000` with Flask debug off. The plan configured the passive queue to scan in-scope traffic, used the traditional spider for local link discovery with form processing and submission disabled, waited for passive checks and wrote a JSON report.

The plan succeeded and the spider counted **five URLs**. The report includes the site root with and without the trailing slash, the ticket-list redirect, the sign-in page and its stylesheet. The local server log showed `GET /` → `302`, `GET /tickets` → `302`, `GET /login` → `200`, and `GET /static/desk.css` → `200`. Server logs included repeat requests during the crawl.

| ZAP rule | Observed severity and confidence | What was observed | Interpretation |
|---|---|---|---|
| 10036 · Server version in response header | Low, high confidence | Five URL entries had a `Server` header disclosing the development stack and version. | This identifies the local Flask development server. Check the headers presented by the actual hosting boundary separately. |
| 10112 · Session management response | Informational, medium confidence | Two URL entries had cookie-related evidence, including the sign-in response. | The server can create a session for its form token before a user has authenticated. Cookie presence alone says nothing about the user's identity. |

A direct read of the local sign-in response also found `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, a Content Security Policy and `Referrer-Policy: same-origin`. The absence of a corresponding finding is limited to the observed traffic and ruleset. The local preview used HTTP. Check TLS and cookie flags in the intended deployed environment.

```text
Job spider started
Job spider found 5 URLs
Job passiveScan-wait started
Job passiveScan-wait finished
Job report generated report [local path]/support-desk-zap.json
Automation plan succeeded!
```

This is a prepared summary of the observed report. Session values and tool-only fields are omitted. The spider did not sign in or reach ticket details. Use the ownership tests to establish whether the intended roles can access each ticket.
