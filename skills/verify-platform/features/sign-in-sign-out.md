# Sign in and sign out

A person signs in with an email and password, chooses a tenant if they have several, and signs out. Signing in sets a session cookie that scripts on the page cannot read. Signing out removes it. Every other check depends on this one, so run it first.

## Sub-features

- `signin-bad-password`: a wrong password shows "Email or password was not accepted." and sets no session cookie.
- `signin-good`: the right password opens `/overview` for a person with one tenant, or `/scope` for a person with several. The header reads `Signed in as <username>`.
- `tenant-choice`: `/scope` lists the person's tenants, each with an Open button. Choosing one opens `/overview`.
- `signout`: Sign out removes the cookie and opens `/sign-in`. Console pages then redirect to `/sign-in`.

## How to get to it (user POV)

- Open `http://127.0.0.1:3199/`, which redirects to `/sign-in`.
- Enter the email and password, then press Enter or choose Sign in.
- If there are several tenants, choose Open beside one.
- To finish, choose Sign out in the header.

## Driving it with puppeteer-core

Preconditions:

- The stack and Workbench are running, and `doctor.js` exits with 0.
- The test account is active. The scripts contain its password.

| Step | Do this | Expect |
|---|---|---|
| Wrong password | Open `/sign-in`. Enter the right email and a wrong password, then submit. | The error message appears, and there is no `wb_session` cookie. |
| Right password, one tenant | Submit the right details for the one-tenant account. | `/overview` opens. `wb_session` exists and is `httpOnly`. |
| Right password, several tenants | Submit the right details for `rulecheck-admin`. Choose Open in the row for the demo tenant. | `/scope` opens first, then `/overview`. |
| Sign out | Submit `form[action="/sign-out"]`. | `/sign-in` opens, and `wb_session` is gone. |
| Open a page while signed out | In a new browser context, open `/overview`. | The browser goes to `/sign-in` with a `returnTo` value. |

Take a full-page screenshot after each step.

## Gotchas

- **Several forms can be on one page.** `button[type="submit"]` picks the first, which may be Sign out. Select the form you need, such as `form[action="/sign-out"]`.
- **Submit through the page.** The sign-in form is a Next.js server action, so a hand-made request may do nothing.
- **Repeated wrong passwords can lock the account.** Try one wrong password per run. `unlock.js` does not unlock `rulecheck-admin`.
- **Sign-out answers with a redirect (303).** Wait for the browser to reach `/sign-in` before you check the cookie.
- **A missing cookie proves only that this browser signed out.** To prove that the server ended the session, count the live sessions of the account before sign-in and after sign-out. The count rises by one and then returns to its first value. Use the query below this list. No script in `e2e-driver/` runs the query yet.

Count the live sessions of one account with this query. Replace `<account>` with the email of the account:

```sh
docker exec website-management-postgres psql -U wme -d wmi -At -c "select count(*) from tenant_user_session s join tenant_user u on u.id = s.user_id where u.email = '<account>' and s.revoked_at is null and s.deleted_at is null"
```
