# Arquetipo 40 — Web app / e-commerce con DB y auth

> **Autosuficiente:** con este archivo + `00_RULES.md` alcanza para el código. La
> documentación sigue `50_DOCUMENTATION.md` y los tests, `55_TEST_NAMING.md`. Las
> menciones a otros arquetipos van al pie (routing opcional).

Web con estado real: usuarios, datos persistidos, carrito/stock/pagos.
Ejemplos: `cosmetica_web` (Next + Prisma + Supabase), `web-scaffold` (plantilla).
**Rige `00_RULES.md`.** El `web-scaffold` es la plantilla ejecutable de este arquetipo.

## Necesidades y elección por defecto

Regla 17: se exige la necesidad. Si el proyecto elige otra cosa, lo anota en su
`CLAUDE.md` con el porqué.

| Necesidad | Por defecto | Cuándo elegir otra |
|---|---|---|
| Front + backend liviano en un solo proyecto | Next.js (App Router) + TypeScript strict + Tailwind, con route handlers | Backend aparte (→ arquetipo 20) si hay procesos largos o pesados |
| Base relacional con transacciones | PostgreSQL managed (Supabase/Neon) | — |
| Acceso a datos sin SQL como string + migraciones versionadas (regla 5) | Prisma migrate | Drizzle si se prefiere SQL tipado; migraciones SQL de Supabase si los datos se aíslan por cliente con RLS |
| Auth con librería probada (nunca casera) | Supabase Auth | Auth.js si la base no es Supabase o hace falta un proveedor que Supabase no cubre |
| Validación de borde (regla 7) | Zod en TODO borde (inputs de API, env vía `env.ts`, respuestas de 3ros) | — |
| Logging estructurado | pino | — |
| Tests offline | Vitest | — |

## Pilares por nivel
### Arquitectura / config
- mín: `src/` separado (app/lib/server/features); `env.ts` que valida el entorno con Zod (falla al arrancar).
- recom: + capa de servicios desacoplada de los route handlers; secretos en el provider, no en el repo.
- pro: + acceso a 3ros detrás de una interfaz; config por entorno.

### Validación de borde (el corazón)
- mín: Zod en inputs de API y env.
- recom: + tipos derivados con `z.infer`; error de validación → 400 con detalle, nunca 500.
- pro: + contratos compartidos cliente/servidor (tRPC/OpenAPI); validar respuestas de 3ros.

### DB
- mín: migraciones versionadas; índices; timestamps consistentes en UTC.
- recom: + seeds; UPSERT real; relaciones con constraints.
- pro: + backups probados; transacciones donde corresponde; pool afinado.

### Auth / seguridad
- mín: auth con librería probada; rutas protegidas.
- recom: + autorización por recurso (no solo "logueado"); rate limiting en endpoints públicos.
- pro: + headers de seguridad, CSRF/CORS bien, audit de deps en CI.

### Tests / CI / Observabilidad
- mín: tests offline (schemas Zod, helpers) con nombres según `55_TEST_NAMING.md`; CI = lint + typecheck + test.
- recom: + integración de endpoints contra DB de test; Sentry para errores.
- pro: + e2e Playwright de los flujos críticos (checkout/login); preview deploy por PR.

## Documentos
Columna **Web de cliente** de la tabla §4 de `50_DOCUMENTATION.md`; si es un producto o un molde
del que salen forks, columna **Producto / plantilla**. El `CLAUDE.md` declara `Arquetipo: 40`.
`web-scaffold` ya trae los esqueletos.

## Triada
- **Frontend:** Next (App Router) + Tailwind.
- **Backend:** API routes / route handlers de Next (si el backend tiene procesos largos/pesados, ese liviano no alcanza → ver pie).
- **DB:** Postgres. Siempre con migraciones.

## Deploy (regla de decisión, no fija)
- **Default:** Vercel + Postgres managed (Supabase/Neon). Sin Docker en prod.
- **Docker local SIEMPRE** para Postgres reproducible del equipo.
- Saltar a VPS/PaaS con Docker en prod SOLO si hay procesos largos/cron/websockets. Documentar el porqué.

## Complementos
- Supabase (auth + Postgres), Zod (borde), shadcn/ui, Sentry, Stripe/MercadoPago si hay pagos.

## Atajo
Para arrancar este arquetipo: **cloná `web-scaffold`** (ya trae env.ts + Zod, Prisma, validación de
borde, tests, CI, Docker local y los esqueletos de documentación de `50_DOCUMENTATION.md`). No
empieces de cero.

## Ver también (routing opcional — no hace falta leerlos)
- Si alcanza con stock + reservas + panel del dueño (sin cuentas de cliente ni pagos de lleno) → `35_landing_transaccional.md`.
- Si el backend es Python con procesos pesados → `20_fullstack_fastapi_next.md`.
