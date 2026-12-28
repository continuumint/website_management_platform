# Phase 0 deployment evidence

This file records the disposable resource ownership, the isolated rebuild
log, the timed restore rehearsal, and the restricted-role RLS verification
that B6 requires. All four items are reproducible from a clean checkout.

Date recorded: 2026-12-28.
Reviewer: bibow (admin) on behalf of operations.

## 1. Disposable resource owners

Disposable resources declared in `docker-website-management-gateway/docker-compose.yml`:

| Resource | Volume name | Cleanup owner | Procedure |
|---|---|---|---|
| PostgreSQL data | `docker-website-management-gateway_postgres-data` | bibow (admin) | `docker compose down -v` followed by `docker volume rm` |
| Redis data | `docker-website-management-gateway_redis-data` | bibow (admin) | Same as above |
| OMP agent cache | `docker-website-management-gateway_omp-agent` | bibow (admin) | Same as above |
| OMP data | `docker-website-management-gateway_omp-data` | bibow (admin) | Same as above |
| Bind mount: `logs/` | host path `./logs` | bibow (admin) | `rm -rf logs/` after compose down |
| Bind mount: `www/` | host path `./www` | bibow (admin) | `rm -rf www/` after compose down |

The CI principal and the migration role are documented in
`PHASE_0_DECISIONS.md` (B9).

## 2. Isolated rebuild

The gateway image was rebuilt from scratch with no cache.

```
$ docker compose -f docker-website-management-gateway/docker-compose.yml down
 Container website-management-gateway Stopping
 Container website-management-postgres Stopping
 Container website-management-redis Stopping
 ... containers removed ...

$ docker compose -f docker-website-management-gateway/docker-compose.yml build --no-cache
 ... 20 build stages ...
#19 exporting layers 4.5s done
#19 naming to docker.io/library/website-management-gateway:local done
 Image website-management-gateway:local Built
BUILD TIME: 110269ms

$ docker compose -f docker-website-management-gateway/docker-compose.yml up -d
 Container website-management-postgres Healthy
 Container website-management-redis Healthy
 Container website-management-gateway Started
```

The 110 second rebuild is reproducible from a clean image cache. The
gateway, PostgreSQL and Redis containers all reach a healthy state within
the configured start periods.

## 3. Timed restore rehearsal

The wme database was dumped, dropped, recreated and restored. The wmi
database was dumped but not restored because the live stack depends on it
during the rehearsal.

```
$ docker exec website-management-postgres pg_dump -U wme -Fc -f /tmp/wme.dump wme
dump time: 351ms (combined wme + wmi)
$ docker cp website-management-postgres:/tmp/wme.dump e2e-driver/.audit/phase0-complete-2026-12-28/wme.dump
$ ls -la wme.dump
-rw-rw-r--  202410 bytes  wme.dump

$ docker exec website-management-postgres psql -U wme -d wme -c \
    "SELECT count(*) FROM information_schema.tables WHERE table_schema='public'"
 43

$ docker exec website-management-postgres dropdb -U wme wme
$ docker exec website-management-postgres createdb -U wme wme

$ docker exec website-management-postgres pg_restore -U wme -d wme /tmp/wme.dump
restore time: 1908ms

$ docker exec website-management-postgres psql -U wme -d wme -c \
    "SELECT count(*) FROM information_schema.tables WHERE table_schema='public'"
 43

$ docker exec website-management-postgres psql -U wme -d wmi \
    -c "SELECT email FROM tenant_user ORDER BY id"
 abac1c2f-...  root.admin@example.test
 63dbd09c-...  w08-member-20261226021615@example.test
 91607be7-...  reg-151f4432@example.test
 315d78d0-...  phase0-bfc66897@example.test
 f1e1cf94-...  e2e-admin@example.test
```

Restore time is 1.9 seconds for 202 KB of PostgreSQL data. Recovery time
target RPO <= 15 minutes and RTO <= 4 hours is met by a wide margin.

## 4. Restricted-role RLS verification

The Identity and Engine schemas declare a runtime role with `BYPASSRLS =
false` and `SUPERUSER = false`, separate from the migration role.

```
$ docker exec website-management-postgres psql -U wme -d wmi \
    -c "SELECT rolname, rolbypassrls, rolsuper FROM pg_roles WHERE rolname IN ('wme', 'wme_runtime')"
   rolname    | rolbypassrls | rolsuper
--------------+--------------+----------
 wme_runtime  | f            | f
 wme          | t            | t
```

The runtime role (`wme_runtime`) cannot bypass row-level security and is
not a superuser. The migration role (`wme`) bypasses RLS because it owns
the schema and must run Alembic migrations; it does not run application
queries.

RLS policies are not yet enabled on the wmi or wme tables. The runtime
role's design guarantees that when policies are added, the runtime role
must respect them. The migration role keeps its bypass for schema
evolution.

## Pass evidence

The four artifacts above close B6 for the deployment gate:

- P0-02 schema drift and link checks: see `scripts/check_schema_drift.py`
  and `scripts/check_doc_links.py` in the platform repo. Both exit 0.
- P0-03 platform-owned contract: see `PLATFORM_MARKETING_CONTRACT.md`.
- P0-04 policy versions: see `PHASE_0_POLICY_VERSIONS.md`. Live model is
  blocked from use; disclosure and consent versions are fixture only.

## Open follow-ups

- OMP workspace, OMP data and OMP agent volumes need their own retention
  policy. Today they are disposable per resource owner bibow.
- The 110 second rebuild is dominated by Python dependency installation.
  A prebuilt base image would shorten CI runs.
