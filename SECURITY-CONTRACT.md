# Secure Support Desk security contract

The rows below state the intended behaviour. A test oracle is the requirement you use to judge the observed result. In the Block 1 starter, the detail route starts by denying all viewers. The oracle stays the same when you repair that behaviour.

## Fixtures

| Account | Fictional password | User ID | Seed tickets |
|---|---|---:|---|
| `alice` | `support-alice-lab` | 1 | 1 Laptop battery, 2 Printer queue |
| `bob` | `support-bob-lab` | 2 | 3 Laptop loan |

Passwords are known classroom fixtures. Resetting the demo restores the same IDs, titles and descriptions. Password hashes and the session signing key are generated locally.

## Request and response

| Request and precondition | Expected status and observable result |
|---|---|
| `GET /` | `302` to `/tickets`. |
| `GET /login` | `200`, sign-in form with CSRF field. |
| `POST /login`, valid token and valid `username` and `password` | `302` to `/tickets`. A later private GET returns `200`. |
| `POST /login`, valid token and invalid credentials | `401`, generic credential error. A later private GET redirects to `/login`. |
| Anonymous `GET /tickets`, `/tickets/1` or `/tickets/new` | `302`, with `Location: /login`. |
| Signed-in `GET /tickets?q=Laptop` | `200`, matching titles of the current owner only. An absent or blank `q` lists all of that owner's tickets. More than 80 characters after trimming returns `400`. |
| Signed-in `GET /tickets/1` as Alice | `200`, including `Laptop battery`. |
| Signed-in `GET /tickets/3` as Alice | `403`, generic denial and no Bob ticket content. |
| Signed-in `GET /tickets/3` as Bob | `200`, including `Laptop loan`. |
| Signed-in `GET /tickets/999` | `404`, generic missing page. |
| Signed-in `GET /tickets/new` | `200`, creation form. |
| Signed-in `POST /tickets/new`, valid token and fields | `303` to detail, new row owned by the session user. From a fresh seed, its URL is `/tickets/4`. |
| Signed-in `POST /tickets/new`, valid token and invalid fields | `400`, validation message, unchanged ticket count. |
| `POST /logout`, signed in with valid token | `302` to `/login`. Subsequent private GET also redirects to `/login`. |
| Any of the three form POST routes, missing or invalid token | `400`, form-verification message. The CSRF check runs before the route. |
| Simulated internal exception | `500`, “Something went wrong.” The client sees no traceback or internal marker. |

The title is required and has **1–60 characters** after trimming, inclusive. The description is required and has **1–500 characters** after trimming, inclusive. Create accepts `title` and `description`. Ownership comes from the signed session. SQLite values are bound using `?`. Jinja autoescapes values rendered into the supplied HTML templates. The CSRF check applies to login, logout and create.

## Implementation choices

- The detail route returns `403` for a real ticket belonging to another owner and `404` for an unknown ID. That difference reveals existence. In a service where existence is sensitive, consider one consistent external response and test it.
- A session key is generated on app creation. Restarting the teaching server invalidates its previous sessions. The signed cookie carries an account ID. It provides integrity, so keep sensitive data out of it.
- The local browser preview uses HTTP on loopback. Codespaces handles HTTPS at its forwarding boundary and enables the Secure cookie flag through its environment. Run the sample in a private workspace with fictional data.
- The teaching contract covers selected controls. Release decisions also need evidence about deployment, identity lifecycle, monitoring and abuse resistance.
