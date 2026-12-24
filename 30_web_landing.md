# Arquetipo 30 — Landing estática (sin DB)

> **Autosuficiente:** con este archivo + `00_RULES.md` alcanza para el código. La
> documentación sigue `50_DOCUMENTATION.md` y los tests, `55_TEST_NAMING.md`. Las
> menciones a otros arquetipos van al pie (routing opcional).

Web de una sola pieza para un cliente que hoy vende por Instagram: catálogo +
señales de confianza + cierre por WhatsApp/formulario. Sin backend propio ni DB.
Ejemplos: `gravity/cafe`, `gravity/tatuajes`, `pagina_joyeria`.
**Rige `00_RULES.md`** (en su versión liviana: muchos pilares son N/A).

## Necesidades y elección por defecto

Regla 17: se exige la necesidad. Si el proyecto elige otra cosa, lo anota en su
`CLAUDE.md` con el porqué.

| Necesidad | Por defecto | Cuándo elegir otra |
|---|---|---|
| Sitio rápido, con SEO y optimización de imágenes | Next.js (App Router) + Tailwind + TypeScript strict | Astro o HTML estático si no hay nada interactivo y el cliente no va a crecer a 35/40 |
| Hosting sin servidor que mantener | Vercel | Netlify / Cloudflare Pages si el cliente ya tiene cuenta ahí |
| Cierre de la venta | Deep-link de WhatsApp | Formulario a un servicio externo (Formspree/Resend) si el cliente no atiende por WhatsApp |

## Pilares por nivel
### Config / contenido
- mín: **UN solo source de verdad** para marca, contacto, catálogo (un `config/` o `lib/` único).
- recom: + el color de acento y la marca en UNA variable, no repartidos.
- pro: + estructura "editás un archivo por cliente" real y verificada (la promesa se cumple).

### Calidad / performance
- mín: TS strict; **config de ESLint + Prettier presente**; `next/image` (no `<img>`).
- recom: + Lighthouse decente; lazy-load de imágenes; fuentes con `next/font`.
- pro: + presupuesto de performance en CI.

### SEO / accesibilidad
- mín: `metadata` (title/description/OG) + `lang` correcto.
- recom: + JSON-LD (LocalBusiness/Store) para resultados locales; `alt` en todas las imágenes.
- pro: + sitemap, `prefers-reduced-motion`, foco visible, `aria-*` en lo interactivo.

### Tests / CI / licencia
- mín: CI mínimo = `tsc --noEmit` + `next lint` + `build` (te avisa antes de subir a Vercel).
- recom: + 2–3 tests de helpers puros (formato de precio, armado del link de WhatsApp), con nombres
  según `55_TEST_NAMING.md`.
- pro: + LICENSE propietaria (si se vende a clientes).

## Documentos
Columna **Web de cliente** de la tabla §4 de `50_DOCUMENTATION.md` (con `docs/sessions/`
obligatorio, porque el cliente participa). El `CLAUDE.md` declara `Arquetipo: 30`.

## Triada
- **Frontend:** Next + Tailwind. Es casi todo el proyecto.
- **Backend:** N/A. El "backend" es el deep-link de WhatsApp o un form a un 3ro.
- **DB:** N/A. Si aparece stock/reservas/panel → es el **35** (`35_landing_transaccional.md`); si además hay cuentas de cliente y pagos online → el **40**.

## Complementos
- shadcn/ui (opcional), Vercel Analytics, Resend/Formspree para formularios.

## Errores reales a no repetir (vistos en `celular_template`)
- **Config duplicada y en conflicto** (`site.config.ts` muerto vs `lib/catalog.ts` real; acento en 3 lugares). Rompe el "editás un archivo".
- **README que miente** (decía "Prisma" y mandaba a un `data/products.ts` inexistente).
- **`<img>` en vez de `next/image`** → performance y SEO peores en algo que vive de eso.
- **Tooling vestigial** (config de Tailwind dark sin usar, deps que no se usan).
