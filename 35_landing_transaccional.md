# Arquetipo 35 — Landing transaccional (comercio por WhatsApp)

> **Autosuficiente:** con este archivo + `00_RULES.md` alcanza para el código. La
> documentación sigue `50_DOCUMENTATION.md` y los tests, `55_TEST_NAMING.md`. Las
> menciones a otros arquetipos van solo al pie (routing opcional).

Para el negocio "revendedor que hoy vende por Instagram": una web que **se ve
landing pero OPERA el negocio** — catálogo con **stock real**, **reservas que
apartan el equipo con vencimiento**, **panel del dueño** y cierre por **WhatsApp**.
Combina una cara de landing prolija (un acento, `next/image`, SEO, accesibilidad,
mobile-first) con un backend mínimo real (stock y reservas en DB, validadas en el
borde). **Rige `00_RULES.md`.**

- Instancia canónica: `webs/celular_template` (su hoja de ruta).
- Plantilla ejecutable de la base con DB: **`web-scaffold`** (cloná de ahí).

## Defaults de alcance (cambiables por proyecto)
- **Cierre:** deep-link de WhatsApp. Pago online (MercadoPago/Stripe) = nivel `pro`.
- **Auth:** solo el dueño (panel de gestión). Cuentas de cliente = nivel `pro`.

## Necesidades y elección por defecto

Regla 17: se exige la necesidad. Si el proyecto elige otra cosa, lo anota en su
`CLAUDE.md` con el porqué.

| Necesidad | Por defecto | Cuándo elegir otra |
|---|---|---|
| Front con la disciplina del 30 | Next.js (App Router) + Tailwind + TS strict | — |
| Backend liviano (stock, reservas, panel) | Route handlers / server actions de Next, sin servicio aparte | Un servicio aparte (→ arquetipo 20) si hay procesos largos o pesados |
| Base relacional con transacciones (reservar = descontar stock atómicamente) | PostgreSQL managed | — |
| Migraciones versionadas (regla 5) | Prisma migrate | Migraciones SQL de Supabase si los datos se aíslan por cliente con RLS |
| Auth del dueño con librería probada (nunca casera) | Supabase Auth | Auth.js si la base no es Supabase |
| Validación de borde (regla 7) | Zod en todo borde (inputs, `env.ts`, respuestas de 3ros) | — |
| Deploy | Vercel + Postgres managed; Docker local para la base del equipo | VPS si aparece cron o proceso largo que Vercel no cubre (documentar el porqué) |

## El pilar que DEFINE el arquetipo: stock + reservas
- **mín:** el stock vive en la DB como **única fuente de verdad** (NUNCA duplicado en `catalog.ts`).
  Reservar = crear fila **y descontar stock en una sola transacción**. Cierre por WhatsApp.
- **recom:** + `expires_at` por reserva + **job/cron que libera el stock de reservas vencidas**;
  estados explícitos (`pending|confirmed|cancelled|expired`); toda operación **idempotente**.
- **pro:** + manejo de **carrera por la última unidad** (lock de fila / decremento atómico con check);
  pago online con **webhook idempotente**; cuentas de cliente con su historial.

## Resto de pilares por nivel
### Config multi-cliente
- mín: marca/contacto/seed del catálogo en **UN solo lugar** (nada de config duplicada/muerta).
- recom: + el dato operativo (stock/reservas) vive en DB, no en archivos; acento en una sola variable.
- pro: + el seed inicial del catálogo por cliente se carga por script/migración, no a mano.

### Frontend / visual
- mín: cara de landing prolija — un acento, `next/image`, SEO + JSON-LD, a11y, mobile-first.
- recom: + estados de carga/error reales (el stock viene de la API, puede fallar); cuenta regresiva de reserva.
- pro: + optimista UI con reconciliación contra el servidor.

### Validación / seguridad
- mín: Zod en los inputs de la API (crear reserva, ABM del panel) y en `env.ts`.
- recom: + el panel del dueño detrás de auth real; rate limiting en `POST /reservations`.
- pro: + autorización por recurso; webhooks de pago verificados por firma.

### DB
- mín: tablas `products` y `reservations`; timestamps UTC con zona (`TIMESTAMPTZ`); FK con constraint.
- recom: + índice por estado/vencimiento; constraint única para inserts idempotentes; seed de demo.
- pro: + backups probados; transacciones en reserva/confirmación.

### Tests / CI / Observabilidad
- mín: tests offline de la lógica de reserva (descuenta bien, no descuenta de más) con DB mockeada.
  Nombres según `55_TEST_NAMING.md`.
- recom: + integración del flujo reservar → vencer → liberar contra DB de test; CI lint + typecheck + test.
- pro: + e2e Playwright del checkout por WhatsApp; alerta si el job de liberar reservas no corrió.

## Documentos
Columna **Web de cliente** de la tabla §4 de `50_DOCUMENTATION.md`; si es un molde del que salen
forks, columna **Producto / plantilla** (y cada fork, columna **Fork**). El `CLAUDE.md` declara
`Arquetipo: 35`.

## Triada
- **Frontend:** Next + Tailwind. Cara de landing, pero conectado a datos reales.
- **Backend:** route handlers / server actions de Next. Stock, reservas, panel.
- **DB:** Postgres con migraciones versionadas. **Es lo que separa este arquetipo del 30.**

## Errores a no repetir
- **Stock en dos lugares** (`catalog.ts` + DB) → se desincroniza y vendés algo que no hay. Única fuente: la DB.
- **Reservar sin transacción** → dos clientes apartan la última unidad. Descuento atómico, siempre.
- **Reservas que vencen pero no liberan stock** → inventario fantasma. El cron de liberación es obligatorio (recom).
- **Config multi-cliente duplicada/muerta**: una sola fuente de verdad.

## Ver también (routing opcional — no hace falta leerlos)
- Si **no** hay stock/reservas/panel y todo cierra por WhatsApp con datos fijos → `30_web_landing.md`.
- Si hay cuentas de cliente + pagos online de lleno → `40_web_app_db.md`.
- Si el backend es Python con procesos pesados/largos → `20_fullstack_fastapi_next.md`.
