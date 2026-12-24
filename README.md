# Engineering principles

[21 worked examples](CASOS.md) · [Español](README.es.md) · [![Documentation](https://github.com/Benicere/engineering-principles/actions/workflows/ci.yml/badge.svg)](https://github.com/Benicere/engineering-principles/actions/workflows/ci.yml)

A collector stayed online for 42 days while four of its five jobs were down.
That incident changed what I monitor. Now I check how fresh each table is.

```mermaid
flowchart LR
    A["Collector is running"] --> B["Check the last write per table"]
    B --> C{"Data on time?"}
    C -->|Yes| D["Continue"]
    C -->|No| E["Alert on the stale feed"]
```

Follow the [incident report](https://github.com/Benicere/alpha-bot/blob/main/docs/postmortems/2026-04-15_collector_zombie.md)
to [the health check](https://github.com/Benicere/alpha-bot/blob/main/tools/ops/healthcheck.py).
The [case index](CASOS.md) links every rule to a specific revision of a public project.
The working documents are in Spanish.

## How it is used

Never the whole folder: four files per project.

1. **`00_RULES.md`** always applies. It is stack-agnostic (single source of truth for every value,
   pure logic separated from I/O, validate everything that comes from outside, no swallowed errors,
   real tests, observability, UTC timestamps, and so on).
2. **One archetype**, chosen by the kind of project. Each one states the need, the default choice
   and when to pick something else, in three levels (`mín` / `recom` / `pro`).
3. **`50_DOCUMENTATION.md`**: which documents each kind of project carries, their names, audience
   and skeletons, and what stays private.
4. **`55_TEST_NAMING.md`**: how tests are named (pytest and vitest).

Each project's `CLAUDE.md` declares its archetype and its **exceptions**: which rule it does not
follow and why. An exception without a written reason counts as a violation.

## Files

| File | What it is |
|---|---|
| [00_RULES.md](./00_RULES.md) | The rules, each with its reason, how it breaks and how to verify it; per-project checklist |
| [10_python_bot_cli.md](./10_python_bot_cli.md) | Archetype: Python bot / CLI / long-running process |
| [20_fullstack_fastapi_next.md](./20_fullstack_fastapi_next.md) | Archetype: sellable service, FastAPI + Postgres + Next.js front end |
| [30_web_landing.md](./30_web_landing.md) | Archetype: static landing page without a database |
| [35_landing_transaccional.md](./35_landing_transaccional.md) | Archetype: landing that runs the business (stock, reservations, owner panel) |
| [40_web_app_db.md](./40_web_app_db.md) | Archetype: web app / e-commerce with database and full auth |
| [50_DOCUMENTATION.md](./50_DOCUMENTATION.md) | Documentation protocol: document set, languages, skeletons, private data |
| [55_TEST_NAMING.md](./55_TEST_NAMING.md) | Test naming convention, language, `tests/README.md` |

## Public projects that follow it

[alpha-bot](https://github.com/Benicere/alpha-bot) ·
[work-finder](https://github.com/Benicere/work-finder) ·
[utilidades-web](https://github.com/Benicere/utilidades-web) ·
[lista-tareas-app](https://github.com/Benicere/lista-tareas-app) ·
[jarvis](https://github.com/Benicere/jarvis)

## License

MIT. See [LICENSE](LICENSE).
