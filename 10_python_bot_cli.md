# Arquetipo 10 — Python: bot / CLI / proceso local o containerizado

> **Autosuficiente:** con este archivo + `00_RULES.md` alcanza para el código. La
> documentación sigue `50_DOCUMENTATION.md` y los tests, `55_TEST_NAMING.md`. No hace
> falta leer otros arquetipos.

Para procesos Python que corren solos: bots, scrapers, CLIs, orquestadores de IA.
Ejemplos: `work_finder` (CLI + SQLite + scraping + LLM), `alpha_bot` (bot + Postgres
+ Docker), `autogen-orquestador` (multiagente). **Rige `00_RULES.md`.**

## Necesidades y elección por defecto

Regla 17: se exige la necesidad. Si el proyecto elige otra cosa, lo anota en su
`CLAUDE.md` con el porqué.

| Necesidad | Por defecto | Cuándo elegir otra |
|---|---|---|
| Dependencias reproducibles, con las de dev separadas | Python 3.11+ con **uv** y `pyproject.toml` | Poetry o pip-tools si el proyecto ya los usa y funcionan; `requirements.txt` solo para un script suelto sin deps de dev |
| Config en capas (dueño / infra / secretos), leída una vez | `config/user.yaml` + `config/infra.yaml` (referencia a `.env`) + `.env`, cargadas en `src/settings.py` | Solo variables de entorno si la config del dueño es mínima (2–3 valores) |
| Validación de borde (regla 7) | Pydantic | — |
| Persistencia | SQLite (`aiosqlite`) si es de un solo usuario y local | Postgres + SQLAlchemy + Alembic si hay concurrencia, varios procesos o datos que importan |
| Migraciones versionadas (regla 5) | Alembic | Migraciones SQL numeradas si no hay ORM |
| Logging estructurado | `logging` estándar a archivo rotativo (`logs/app.log`) + consola, text o json por config | structlog o loguru si ya están en el proyecto |
| Tests offline | pytest | — |

## Pilares por nivel
### Estructura / config
- mín: `src/` por responsabilidad; settings centralizado; `.env.example`.
- recom: + config en capas user/infra; dependencias de dev separadas.
- pro: + fuentes externas detrás de una función única (cambiar proveedor sin tocar el resto).

### Datos / DB
- mín: UPSERT real, índices.
- recom: + migraciones versionadas desde que hay una base que importa.
- pro: + backups probados (regla 16); inserts idempotentes con constraint única; timestamps
  UTC con zona (`TIMESTAMPTZ`); una convención de unidades por columna de dinero (bruto/neto),
  escrita en el esquema.

### Errores / resiliencia (crítico en procesos que corren solos)
- mín: nada de `except: pass`; loggear con `exc_info`.
- recom: + crash mata el proceso (exit ≠ 0) para que systemd/Docker reinicie.
- pro: + fuentes externas con refresh + validación + fallback; circuit breaker testeado.

### Tests / CI
- mín: tests offline de la lógica pura (parseo, validación, dedup). Nombres según `55_TEST_NAMING.md`.
- recom: + mocks async de DB; `pytest.ini` (o `[tool.pytest.ini_options]`); CI (ruff + pytest) = `make ci`.
- pro: + tests que vigilan invariantes de fuentes externas y números afirmados en comentarios.

### Observabilidad
- mín: logging text/json configurable.
- recom: + `tools/ops/status.py` (estado en una pantalla, `--json`; regla 14).
- pro: + `healthcheck.py` con freshness por tabla + alerta Telegram con cooldown en DB;
  heartbeat por loop (regla 15 para los umbrales).

### Empaquetado / deploy
- mín: `make install/test/run`; corre en local.
- recom: + Docker + compose si es **long-running** (bot 24/7) o necesita entorno reproducible.
- pro: + deploy systemd/VPS documentado en `docs/MANUAL.md`; usuario no-root en el contenedor.

## Documentos
Columna **Bot / CLI Python** de la tabla §4 de `50_DOCUMENTATION.md`. El `CLAUDE.md` declara
`Arquetipo: 10`.

## Triada
- **Frontend:** N/A (a lo sumo CLI con `rich`/`typer`). No metas web acá.
- **Backend:** Python. El núcleo del arquetipo.
- **DB:** SQLite (local simple) o Postgres + migraciones (serio/concurrente). Nunca SQL como string
  suelto sin necesidad.

## Complementos según el caso
- Scraping → Playwright (headless, anti-detección). · Trading → ccxt + pandas/numpy.
- IA → ollama (local/gratis) o anthropic (calidad). · Alertas → Telegram notifier.
- CLI → typer + rich. · Cantera de patrones lista: `alpha_bot/src/utils/` (logging, telegram), `src/db.py`.

## Errores reales a no repetir
- `except Exception: pass` que tragó un NameError → 42 días corriendo muerto.
- Guardar datos provisorios creyéndolos definitivos (verificar la fuente una vez + candado).
- Unidades de dinero mezcladas (bruto/neto) sin documentar en el esquema: descontó fees dos veces.
