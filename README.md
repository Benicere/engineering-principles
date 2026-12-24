# engineering-principles

> **Status:** in use across all my projects · Reviewed: 24/12/2026 · 🇪🇸 [Español](README.es.md)

The rules, project archetypes and documentation protocol I apply to every project I start or
maintain, by hand or with AI coding tools. Every rule was written after a real mistake, and each one
says **why** it exists, **how it gets broken** and **how to check it** in a project. The files are in
Spanish, my working language.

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
