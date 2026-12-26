---
name: verify-platform
description: "Check the website-management platform end to end in a real browser, through the running gateway, Workbench and databases. Use for /verify-platform, 'is the platform working', 'prove the round trip', 'regression proof', or any request that needs real browser behavior against the running stack. Surface: Next.js Workbench on port 3199, gateway on 8000, PostgreSQL on 5432, Redis on 6399."
---

# Verify the platform

Use the platform the way a person does, and keep proof of what happened. This runs against a **local test stack only**. It signs in and changes records.

**This skill works only on the original workstation.** The browser scripts, `C:/Users/bibo7/e2e-driver/`, are in no repository. The six project folders sit together in `C:/Users/bibo7/gitrepo/continuumint/`. Paths below start in that folder unless they are complete.

| Part | Address |
|---|---|
| Gateway | `http://127.0.0.1:8000` |
| Workbench | `http://127.0.0.1:3199` |
| PostgreSQL | `127.0.0.1:5432`: database `wme` for the Engine, `wmi` for Identity |
| Redis | `127.0.0.1:6399` |

Each feature has a recipe in the [feature list](features/README.md).

## 1. Start the stack

From `docker-website-management-gateway/`:

```sh
docker compose up -d
docker compose ps
```

Settings are in that folder's `.env`. Never print its secrets. For first-time setup, see the [gateway README](https://github.com/continuumint/docker-website-management-gateway/blob/master/README.md).

From `website_management_workbench/`:

```sh
npm install                # first time only
npm run build
npm run start -- -p 3199   # keep it running
```

Build again after every change to the Workbench, because the scripts use the built version. Note the process ID that owns port 3199; you need it to stop the server.

The scripts use `puppeteer-core` with the installed Edge browser. If a script cannot find Puppeteer, check that the npm cache path it names still exists.

## 2. Check that it is ready

```sh
node C:/Users/bibo7/e2e-driver/doctor.js
```

It checks the gateway, sign-in, the Workbench, both databases and Redis. Continue only if it prints `DOCTOR PASSED` and exits with 0.

| Check fails | Try |
|---|---|
| `gateway-health` | `docker compose logs gateway` |
| `identity-login-probe` | Read the newest sign-in attempts. Use the command below the table |
| `workbench-sign-in` | Start the Workbench on port 3199. A working page returns 200. |
| `database-wme`, `database-wmi` | `docker compose ps postgres` |
| `redis-ping` | `docker compose ps redis` |

Read the newest sign-in attempts with this command:

```sh
docker exec website-management-postgres psql -U wme -d wmi -At -c "select account, status, created_at from tenant_user_login_attempt order by created_at desc limit 10"
```

`FAILED_NO_USER` means that the account is not in the database. `FAILED_INVALID_PASSWORD` means that the account no longer accepts the password that the script holds. Do not create an account or change a password to make a check pass. Report the missing account to the owner of the stack.

The gateway loads Python code when it starts. After a code change, run `docker compose restart gateway`.

`/health` reports that the gateway is up, not that every module loaded. The sign-in and screen checks prove more.

## 3. Run the browser scripts

Run each with `node C:/Users/bibo7/e2e-driver/<script>`.

| Script | Proves | Signs in as | Exits with 1 after a failed check |
|---|---|---|---|
| `drive_verify_platform.js` | Sign-in, tenant choice and sign-out | `rulecheck-admin@example.test` | Yes |
| `drive_workbench_edge.js` | Sign-in and tenant choice | `e2e-admin@example.test` | No |
| `drive_register_edge.js` | Account creation | `e2e-admin@example.test` | No |
| `drive_authz_edge.js` | Permission checks | `e2e-admin@example.test` | No |
| `drive_phase5_edge.js` | Operator screens show Engine records | `rulecheck-admin@example.test` | Yes |
| `drive_phase6_edge.js` | A content decision is saved | `rulecheck-admin@example.test` | Yes |

Read the output of a script that exits with 0 after a failed check. Its exit code does not report the failure.

Start `node C:/Users/bibo7/e2e-driver/proxy.js` before you run `drive_register_edge.js` or `drive_authz_edge.js`. Both scripts stop with `ERR_CONNECTION_REFUSED` on port 8001 without it. `proxy.js` has no access control, so stop it after use.

Both scripts call the gateway from a page in the browser. They do not open the Workbench screens.

`drive_workbench_edge.js` expects `/overview` after sign-in. `e2e-admin@example.test` lands on `/scope`, so the script prints `redirected to /overview: false` after a successful sign-in.

`drive_register_edge.js` adds one tenant and one account to the Identity database on every run.

**Test accounts:** the scripts sign in as `rulecheck-admin@example.test` or `e2e-admin@example.test`. Each script contains the password of its account. Do not copy a password into documents, reports or screenshots, and never use one outside this local stack.

**Test data:** if a script needs records, run the Engine's [seed script](https://github.com/continuumint/website_management_engine/blob/master/scripts/seed_demo.py) first. It needs `DATABASE_URL` and a registered tenant:

```sh
python website_management_engine/scripts/seed_demo.py --partition <partition-key>
```

### Write a new script

Copy `drive_phase6_edge.js` and change the steps. Take selectors from the page's source, not from memory. These work now:

| Selector | Element |
|---|---|
| `input[name="email"]`, `input[name="password"]` | Sign-in fields |
| `form[action="/sign-out"]` | Sign-out form |
| `[data-testid="content-decision-queue"] form` | A row in the decision queue |
| `button[name="action"][value="approve"]` or `[value="reject"]` | Decision buttons |
| `nav a`, `nav button` | Navigation |

## 4. Keep the proof

Screenshots go to `C:/Users/bibo7/e2e-driver/shots_phase<N>/`. A pass needs all of these:

- a screenshot of each named step
- a passing line for each check in the output of the script
- a database count that changed as expected, such as one more decision
- exit code 0

Keep the screenshots from a failed run too; they show what went wrong. Report anything you skipped, and why.

## 5. Clean up

Stop only the Workbench process that you started. In PowerShell:

```powershell
Get-NetTCPConnection -LocalPort 3199 -State Listen | Select-Object OwningProcess
Stop-Process -Id <process-id>
```

**Never stop every `node` process.** Other tools use Node.js.

Leave the Docker stack running unless you were asked to stop it. Do not delete its data.

> **Do not run the Identity or Engine database tests against this stack.** They delete accounts, tenants and Engine records.

## Helper files

These are in `C:/Users/bibo7/e2e-driver/`:

| File | Use |
|---|---|
| `one_tenant_account.env` | Details of the account that has only one tenant. Contains a password. |
| `unlock.js` | Starts a small local server that reactivates `e2e-admin@example.test` only. It does **not** unlock `rulecheck-admin`. It has no access control, so stop it after use. |
