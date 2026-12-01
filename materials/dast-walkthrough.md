# Self-study walkthrough · Passive DAST

**10 minutes · No scanner installation required**

A dynamic check observes an application while it is running. A ZAP baseline run generally discovers pages with a spider, processes the traffic through passive rules and reports observations. The local teaching capture uses the same discover-and-review sequence, with form submission disabled and only the disposable app in scope.

```mermaid
flowchart LR
    S["Anonymous local spider"] --> H["GET traffic and responses"]
    H --> P["Passive rules"]
    P --> R["Findings and observed scope"]
```

The spider discovers reachable links and redirects. Passive rules read the resulting request and response information. In the [captured report](evidence/zap-passive-report.md), the app never receives Alice's or Bob's credentials.

1. **2 minutes.** Read the scope. Mark each path that received a request. Explain why `/tickets` appearing in this list establishes anonymous redirect behaviour only.
2. **3 minutes.** For rule 10036, identify the observed header, the likely data exposed and the context of the development server. For rule 10112, explain what the cookie evidence can establish and what it cannot establish.
3. **3 minutes.** Identify one header observed and one application property outside the scan. Explain how an authenticated owner and non-owner integration test would supplement the report.
4. **2 minutes.** Add one sentence to your [reflection](worksheets/block-1-reflection.md) contrasting this evidence with Bandit and pytest. Label the date and scope of the report.

Optional local observation if the lab app is running on loopback. Run `curl -sS -D - -o /dev/null http://127.0.0.1:5000/login` and inspect the response headers. Keep cookie values out of your notes. Review only the disposable local app.

[ZAP baseline documentation](https://www.zaproxy.org/docs/docker/baseline-scan/)
