# Feature checks

Each file here describes how to check one feature in a real browser. Start with the [main skill](../SKILL.md), which covers setup, scripts and proof.

| Feature | Covers |
|---|---|
| [Sign in and sign out](sign-in-sign-out.md) | Wrong password, tenant choice, sign-out and blocked pages |

Only sign-in and sign-out has a recipe so far. Every other check depends on it, so run it first.

## Before any check

- `doctor.js` passes.
- The test account is active.
- The demo tenant is registered and has test data. Its partition key is `wme-local#da6f19e2-d4fe-4de3-9d9d-27fa013efd87`. A new database gets a different one.

## Rules

- **Use selectors, not screen positions.**
- **Start each check in a new browser context.** Tabs in the same context share cookies, so an earlier session can hide a failure.
- **Record the action and its effect.** A final screenshot alone is not enough.
- **Prove each change in the database** with `docker exec website-management-postgres psql`.
- **Say what you could not check.** Give the command you tried and what was missing. Never report a check as passed because a different path worked.

## Add a feature

Create one file per feature. Start with a title and a short description of what the user sees, then use these four sections in order:

1. `Sub-features`: a short ID and one line for each behavior
2. `How to get to it (user POV)`: every way a user can reach it
3. `Driving it with puppeteer-core`: preconditions first, then each action with its exact step and expected result
4. `Gotchas`: traps that waste time or give a false result

Describe what users do and see, not how the code works. Then add the file to the table above.
