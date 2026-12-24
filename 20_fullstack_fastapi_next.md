# Arquetipo 20 — Full-stack de venta: FastAPI + Postgres + Next

> **Autosuficiente:** con este archivo + `00_RULES.md` alcanza para el código. La
> documentación sigue `50_DOCUMENTATION.md` y los tests, `55_TEST_NAMING.md`. No hace
> falta leer otros arquetipos.

Servicio que se le vende/demuestra a un cliente: API en Python + frontend lindo.
Ejemplos: `Servicios/` (cfo-bolsillo, radar-ml, turnos-wa). **Rige `00_RULES.md`.**
Este es el arquetipo más completo: usa los tres ámbitos.

## Necesidades y elección por defecto

Regla 17: se exige la necesidad. Si el proyecto elige otra cosa, lo anota en su
`CLAUDE.md` con el porqué.

| Necesidad | Por defecto | Cuándo elegir otra |
|---|---|---|
| API con validación de borde (regla 7) | FastAPI + Pydantic + uvicorn (Python con uv) | Otro framework Python solo si el cliente o el hosting lo impone |
| Base relacional con transacciones | PostgreSQL | — (si el volumen es de juguete y no hay concurrencia, SQLite sirve para la demo, declarado) |
| Acceso a datos + migraciones versionadas (regla 5) | SQLAlchemy + psycopg + Alembic | Migraciones SQL de Supabase si la base es Supabase con RLS por cliente |
| Frontend que se vea profesional en la primera reunión | Next.js (App Router) + React + Tailwind + shadcn/ui, TypeScript strict | Una SPA estática (Vite) si no hace falta SSR ni SEO |
| Config en capas (dueño / infra / secretos) | `config/` user + infra + `.env`, compartida por back y front | — |
| Tests offline | pytest (back) + vitest (front) | — |

## Pilares por nivel
### Backend (FastAPI)
- mín: routers por dominio; `src/config.py` y `src/db.py`; esquemas Pydantic en el borde (request/response).
- recom: + capa de servicios desacoplada de los routers; validación estricta de todo input; errores → 4xx claros.
- pro: + contratos compartidos (OpenAPI generado) consumidos por el front; rate limiting; auth por recurso.

### Frontend (Next)
- mín: App Router + TS strict; un cliente de API tipado; `.env` validado.
- recom: + shadcn/ui; estados de carga/error; mobile-first (el cliente mira el celular).
- pro: + tipos derivados del contrato del backend; e2e Playwright de los flujos de demo.
- **Principios de pantalla** (el cliente es un comerciante o un dentista, no un analista):
  el número importante, grande y arriba; verde y rojo con un significado consistente;
  como mucho 2 clics hasta cualquier dato; cero jerga; un panel de estado general tipo
  "✓ Todo funcionando". Para tableros internos rápidos vale un prototipo (Streamlit),
  pero la demo de venta va en el stack principal.

### DB
- mín: migraciones versionadas; timestamps UTC con zona (`TIMESTAMPTZ`); inserts idempotentes.
- recom: + seeds y **dataset de demo verosímil** (para reuniones sin la cuenta del cliente).
- pro: + backups probados; índices por columnas de filtro; convención de unidades documentada por columna.

### Medición (estos servicios VENDEN números)
- **Todo número mostrado tiene definición escrita:** qué incluye, qué no, de qué fuente sale.
- **Neto > bruto:** el cliente quiere saber qué le queda. Mostrar el desglose.
- **Mediana > promedio** ante outliers; mostrar P25/P50/P75.
- **Anomalías por umbral estadístico** (K veces la mediana móvil, o MAD), no por un valor
  fijo: los umbrales fijos envejecen mal. Ejemplo: `cfo-bolsillo/src/metricas/estadistica.py`.
- **Tendencia con ventana móvil** (7d/30d vs período anterior), no foto del día.
- **Nunca extrapolar de muestras chicas** sin decirlo: n < 30 con asterisco.

### Tests / CI / Observabilidad
- mín: pytest (back) + vitest (front), tests offline con nombres según `55_TEST_NAMING.md`;
  logging estructurado.
- recom: + CI que corre back y front; `status.py` consolidado (regla 14).
- pro: + `healthcheck` del sistema corriendo con freshness + alerta Telegram; Grafana provisionado
  por código.

## Documentos
Columna **Servicio (FastAPI + Next)** de la tabla §4 de `50_DOCUMENTATION.md`. El alcance que se
le vende al cliente (cliente objetivo, hitos, riesgos) va en `docs/SCOPE.md`; precios y burocracia,
en `docs/private/BUSINESS.md`. El `CLAUDE.md` declara `Arquetipo: 20` y enlaza a standards en vez
de copiarlo.

## Triada
- **Frontend:** Next + Tailwind + shadcn. Demo que se ve profesional en la primera reunión.
- **Backend:** FastAPI + SQLAlchemy. El músculo (lógica + medición).
- **DB:** Postgres con migraciones versionadas.

## Deploy
- Frontend → Vercel. Backend + DB → VPS con Docker/systemd, o backend en PaaS + Postgres managed.
- Separar el deploy del front (estático/SSR) del back (proceso vivo).

## Complementos
- shadcn/ui, Pydantic (borde), Telegram (alertas), dataset de demo, Grafana (si hay métricas operativas).

## Errores reales a no repetir
- Mostrar bruto cuando el cliente quiere neto. · Promedio donde manda la mediana.
- Número en pantalla sin definición escrita → decisiones malas del cliente.
