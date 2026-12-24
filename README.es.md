# Principios de ingeniería

[21 casos de aplicación](CASOS.md) · [English](README.md) · [![Documentación](https://github.com/Benicere/engineering-principles/actions/workflows/ci.yml/badge.svg)](https://github.com/Benicere/engineering-principles/actions/workflows/ci.yml)

Durante 42 días, cuatro de las cinco tareas del recolector estuvieron caídas aunque
el proceso seguía activo. Desde entonces controlo cuándo se escribió por última vez en cada tabla.

```mermaid
flowchart LR
    A["Proceso activo"] --> B["Última escritura por tabla"]
    B --> C{"¿Datos al día?"}
    C -->|Sí| D["Seguir"]
    C -->|No| E["Avisar qué fuente se atrasó"]
```

Podés seguir el [informe del incidente](https://github.com/Benicere/alpha-bot/blob/main/docs/postmortems/2026-04-15_collector_zombie.md)
hasta el [control de frescura](https://github.com/Benicere/alpha-bot/blob/main/tools/ops/healthcheck.py).
En el [índice de casos](CASOS.md) cada regla lleva a una versión concreta de un proyecto público.

## Cómo se usa

> **Cuatro archivos, nunca la carpeta entera:** `00_RULES.md` + el arquetipo que toque +
> `50_DOCUMENTATION.md` + `55_TEST_NAMING.md`. Cada arquetipo es autosuficiente; las
> menciones a otros son routing opcional, no lectura obligatoria.

1. **Siempre** rige `00_RULES.md`: es agnóstico de stack.
2. Según la **naturaleza** del proyecto, sumás UN arquetipo (tabla de abajo). Cada arquetipo
   dice la **necesidad**, la **elección por defecto** y **cuándo elegir otra** (regla 17), y
   trabaja por **niveles** `mín` / `recom` / `pro` (si no se indica, `recom`).
3. La documentación sigue `50_DOCUMENTATION.md`: qué documentos lleva cada tipo de proyecto,
   con qué nombre y con qué esqueleto.
4. Los tests se nombran según `55_TEST_NAMING.md`.
5. **Cada proyecto declara en su `CLAUDE.md` su arquetipo y sus excepciones** (qué regla no
   cumple y por qué, y qué eligió distinto del default). Ese `CLAUDE.md` **referencia** estos
   archivos en vez de copiarlos. Una excepción sin motivo escrito es un incumplimiento.
6. Para arrancar un proyecto con IA: pasás estos cuatro archivos y pedís primero un plan +
   estructura de carpetas. Si es arquetipo 40, cloná `web-scaffold`.

## Archivos

| Archivo | Qué es | Cuándo se lee / ejemplos |
|---|---|---|
| [00_RULES.md](./00_RULES.md) | Las reglas, cada una con su porqué, cómo se rompe y cómo se verifica; lista de verificación por proyecto | Siempre |
| [10_python_bot_cli.md](./10_python_bot_cli.md) | Arquetipo: bot / CLI / proceso Python local o containerizado | work_finder, alpha_bot, autogen-orquestador |
| [20_fullstack_fastapi_next.md](./20_fullstack_fastapi_next.md) | Arquetipo: servicio de venta, API FastAPI + Postgres + frontend Next | Servicios/ (cfo-bolsillo, radar-ml, turnos-wa) |
| [30_web_landing.md](./30_web_landing.md) | Arquetipo: landing estática sin DB (cierre por WhatsApp/form) | gravity/*, pagina_joyeria |
| [35_landing_transaccional.md](./35_landing_transaccional.md) | Arquetipo: landing que OPERA el negocio (stock + reservas + panel, cierre por WhatsApp) | celular_template |
| [40_web_app_db.md](./40_web_app_db.md) | Arquetipo: web app / e-commerce con DB y auth completas | cosmetica_web, web-scaffold |
| [50_DOCUMENTATION.md](./50_DOCUMENTATION.md) | Protocolo de documentación: conjunto de documentos, idiomas, qué lleva cada tipo de proyecto, esqueletos, lo privado | Al crear o mover documentación |
| [55_TEST_NAMING.md](./55_TEST_NAMING.md) | Convención de nombres de tests (pytest y vitest), idioma, `tests/README.md` | Al escribir o renombrar tests |

Cada arquetipo cierra con la triada **Frontend / Backend / DB**: qué exige, qué es N/A y qué
complementos lleva.

## De dónde copiar (código ya probado)

Antes de escribir algo de cero, mirá si ya existe en `alpha_bot`
([`Benicere/alpha-bot`](https://github.com/Benicere/alpha-bot)). Se lee y se adapta; no se copia a ciegas.
Rutas verificadas el 04/12/2026.

| Qué | Dónde | Para qué sirve |
|---|---|---|
| Capa de base async (pool psycopg3 + helpers) | `src/db.py` | Cualquier servicio con Postgres |
| Esqueleto de recolector (ciclos async, reintentos, backoff) | `src/collector/main.py` | Cualquier ingesta periódica |
| Ingesta masiva que se retoma y no duplica | `tools/ops/backfill_oi_metrics.py` | Descargas históricas por partes |
| Chequeo de frescura + alerta con enfriamiento en la base | `tools/ops/healthcheck.py` | Regla 14 |
| Estado de todo el sistema en una pantalla | `tools/ops/status.py` | Regla 14 |
| Avisos por Telegram | `src/utils/telegram.py` | Alertas al dueño o al cliente |
| Logs texto/JSON | `src/utils/logging.py` | Regla 14 |
| Configuración en capas + `.env` | `src/config.py` + `config/` | Regla 6 |
| Migraciones (Alembic) | `migrations/` | Regla 5 |
| Tests con la base simulada (async) | `tests/health/test_circuit_breaker.py` | Regla 2 |

No sirve como referencia lo que es del dominio de trading: `src/signals/`, `src/backtest/`,
`src/execution/`.

## Fuera de alcance

Proyectos .NET / juego cliente-servidor (Imperium AO) y carpetas de assets/contenido
(LinkAO) **no** están cubiertos acá. Son otro ecosistema.

## Licencia

MIT. Ver [LICENSE](LICENSE).
