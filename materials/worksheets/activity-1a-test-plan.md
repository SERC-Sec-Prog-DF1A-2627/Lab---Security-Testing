# Activity 1A · Think like a security tester

**15 minutes · Secure Support Desk**

Your goal is to make a claim another person could test. Review the security contract in the repository. In class form two pairs and a group of three. Assign designer/driver and reviewer/navigator. The group of three adds a recorder. Spend 2 minutes reading, 5 minutes drafting a negative case, 5 minutes rotating roles and adding a positive case, and 3 minutes sharing one result per group. The reviewer queries what is actually observed. The recorder writes the agreed wording. In pairs, the designer also records.

**Solo route.** Spend 2 minutes reading all cards, 10 minutes completing one row from each category and marking one of those as positive, then 3 minutes checking that you can distinguish status, content and state. Use the worked row. For each card ask which user or state is needed first, what could be observed and what a failure would cost. Request the separate exemplar for self-review after completing your attempt.

## Scenario cards

| Group | Asset and case facts | Prompts |
|---|---|---|
| Pair 1 · Authentication and sessions | Ticket access depends on an authenticated session. The app must send an anonymous visitor to `/login`. Valid login establishes a session. Wrong credentials should leave the visitor unauthenticated. | Add one positive and one negative case. Which redirect destination proves the intended behaviour? What would a second request establish? |
| Pair 2 · Authorisation and ownership | Alice owns 1 and 2. Bob owns 3. Valid sign-in alone grants access to the current user's own tickets. The contract distinguishes an owner response and a `403` denial. | Compare an allowed and denied request. Include content evidence. How could a false denial and an unintended grant show up differently? |
| Group of three · Validation and errors | A blank-after-trimming title must be rejected without a database insert. An internal exception should yield a generic response. The form requires a real CSRF token before its route runs. | Add one accepted boundary or normal submission, plus a rejected input or simulated error. What proves the right component handled the request? |

## Worked row

| Asset and control | Preconditions | Request or input | Expected response and state | Consequence of failure | Case type |
|---|---|---|---|---|---|
| Private ticket list and session check | New browser client with no session | `GET /tickets` with redirects disabled | `302` with `Location: /login` and no ticket listing | An unauthenticated person could receive private data, or be sent to the wrong page | Negative |

## Your test plan

| Asset and control | Preconditions | Request or input | Expected response and state | Consequence of failure | Case type |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| | | | | | |
| | | | | | |

**Share or record one claim.** Explain why your choice of assertion would reveal a specific property. State one relevant case your plan leaves out.
