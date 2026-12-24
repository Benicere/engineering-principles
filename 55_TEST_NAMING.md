# Nombres de tests

> **Para:** quien escribe o revisa tests (persona o IA) · **Clase:** REGLA ·
> **Revisado:** 03/12/2026
> **Responde:** ¿cómo se llaman los archivos y los tests, en qué idioma y qué va en
> `tests/README.md`?

Aplica la regla 3 de `00_RULES.md` ("Los nombres no mienten") a los tests, y la 13 (idiomas).

## 1. Principio

**El nombre del test es su documentación.** Leído en la salida de `pytest -v` o de `vitest`, tiene
que formar una oración: *(unidad) hace X cuando Y*. La prueba: leé solo los nombres de un archivo.
Si no te dicen qué garantiza el módulo, están mal. No lleva IDs, ni números de caso, ni índices
aparte.

**"Healthcheck" no es un test.** La palabra se reserva para chequear un sistema que está corriendo
(`/health`, un `healthcheck.py`). Lo que vive en `tests/` son tests, y no se numeran (`HC01`,
`hc01_*`, `test_caso_7_*`).

## 2. Python / pytest

- **Archivo**: `tests/test_<módulo>.py`, espejando el módulo (`src/storage/database.py` →
  `tests/test_database.py`). Si un módulo grande necesita varios archivos, se usa
  `test_<módulo>_<tema>.py`.
- **Ojo con los nombres repetidos**: sin `__init__.py` en `tests/`, pytest falla si dos archivos de
  carpetas distintas se llaman igual ("import file mismatch"). Ejemplo: `src/scraper/linkedin.py` y
  `src/radar/linkedin.py`. Se usa un prefijo (`test_radar_linkedin.py`) o
  `--import-mode=importlib`.
- **Función**: `test_<comportamiento>[_when|_cuando_<condición>]`.
  - El sujeto lo da el archivo: en `test_database.py` sobra `test_database_…`.
  - Verbo en presente y resultado observable: *rejects / rechaza, returns / devuelve, keeps / conserva,
    skips / saltea, raises / lanza*.
  - **Una conducta por test.** Si el nombre necesita dos "y/and", son dos tests.
  - Si es la misma regla con muchas entradas: `@pytest.mark.parametrize(..., ids=[...])` con ids
    legibles.
- **Clases**: solo si el archivo pasa de ~15 tests y varios prueban la misma función
  (`class TestDetectarJornada:`). No se usan para setup: para eso están las fixtures.
- **Docstring**: opcional. Cuenta el **porqué** (el bug que lo originó, la regla de negocio). Nunca un
  ID, nunca una repetición del nombre.
- **ASCII**: sin ñ ni acentos en los identificadores (`test_senal_…`, no `test_señal_…`). Python lo
  permite, pero complica `-k` en consolas cp1252, el grep y los teclados en inglés.
- **Sin mayúsculas para enfatizar**: `test_NO_rota_si_…` pasa a `test_no_rota_si_…`.

## 3. TypeScript / vitest

- **Archivo**: `<módulo>.test.ts` dentro de `tests/`, con `include: ['tests/**/*.test.ts']`.
  Se espeja la ruta cuando hace falta desambiguar (`tests/features/catalog/slug.test.ts`). No se
  mudan al lado del módulo: habría que cambiar el include y no se gana nada.
- **`describe('<unidad>')`**: el nombre exacto de lo exportado (`describe('slugify')`). Sin ID y sin
  explicación con guion largo. Si hay situaciones distintas, van en un describe anidado:
  `describe('groupHours')` > `describe('when days are consecutive')`.
- **`it('<comportamiento> cuando <condición>')`**: en minúscula, en presente y sin repetir el sujeto
  (lo pone el describe). Se lee *"slugify strips accents"*.
- Sin mayúsculas de énfasis (`'SACA el 9 …'`), sin flechas `→` y sin paréntesis largos. La aclaración
  va en un comentario arriba del `it`.

## 4. Largo máximo

| | Objetivo | Tope |
|---|---|---|
| Función pytest (con `test_`) | ≤ 50 | 60 |
| `it(...)` | ≤ 60 | 70 |

Si un nombre no entra, hay dos casos. O es más de una conducta (se parte), o lo que sobra es contexto
(va al docstring o a un comentario).

## 5. Idioma

**Regla: los tests van en el idioma del código que prueban.** Es la capa "código" de la regla 13:

| Tipo de proyecto | Idioma del código, y por lo tanto de los tests |
|---|---|
| Se va a publicar o mostrar | **Inglés** |
| Solo para clientes locales, o privado | **Español aceptable**: se queda el que ya tiene. No se traduce por traducir |

- **Los tests nunca se traducen antes que el código que prueban.** Un
  `test_detectar_jornada_reconoce_media_jornada` contra `filtro.detectar_jornada` se entiende de una.
  En cambio, `test_detects_part_time` contra `detectar_jornada` obliga a traducir de cabeza.
- Si un proyecto tiene una parte en inglés y otra en español, cada test sigue a su módulo. Traducir
  el código es una decisión aparte (regla 13), y los tests se traducen junto con él.
- **Los `it()` de vitest son prosa, no identificadores, pero siguen la misma regla.** Si el proyecto
  es público, van en inglés.
- Los términos del dominio sin traducción exacta van a un glosario en el README (*turno = appointment,
  consultorio = practice, franja = time slot*).
- **Por qué inglés en lo público**: el reclutador o colaborador de afuera lee la salida de
  `pytest -v` o `vitest`, y es lo que la industria espera. Además, dos idiomas en un mismo archivo
  parecen descuido.
- **Por qué no en todo**: en los proyectos para clientes locales el dominio está en español y el que
  lee es el dueño. Traducirlos cuesta y no lo ve nadie de afuera.
- Al traducir, el riesgo no es de ejecución (un nombre no es lógica) sino que la traducción diga otra
  cosa: se relee.

## 6. `tests/README.md`

- **No lleva una tabla ID → descripción.** Duplica lo que dicen los nombres y se desactualiza.
- **Lleva cuatro cosas** (esqueleto en `50_DOCUMENTATION.md` §6):
  - Cómo correrlos: todos, un archivo, `-k palabra`.
  - Qué no tocan: red, LLM, DB real.
  - Qué fixtures y datos usan.
  - Una tabla **archivo → módulo que cubre**, una línea por archivo y no por test.
- La lista de tests sale de la herramienta: `pytest --collect-only -q` o `npx vitest list`.
- **En el CI y la documentación**:
  - el paso se llama "Tests", no "Healthchecks (HC01..HC55)";
  - ningún documento escribe cuántos tests hay ("ver CI" o el comando).

## 7. Cómo se renombra una suite existente

- Usar `git mv` (conserva el historial y `git log --follow`).
- Commitear el renombre 1:1 aparte de cualquier cambio de lógica.
- Correr la suite antes y después, y comparar que la **cantidad** de tests sea la misma.
- Buscar referencias a los nombres viejos en CI, Makefile, scripts y documentación. Los documentos
  HISTÓRICOS (auditorías fechadas, sesiones) no se tocan.
- `.pytest_cache` se regenera solo. Lo único que se pierde es el `lastfailed`, que no importa.

## 8. Ejemplos

**Buenos tal cual:**

- `test_cancelar_en_cualquier_punto_reinicia`
- `test_una_fila_mala_no_aborta_las_buenas`
- `test_risk_of_ruin_no_loss_gives_zero`
- `describe('buildFreeSlots')` › `it('rechaza un horario que no fue ofrecido')`
- `describe('slugify')` › `it('saca acentos y diacríticos')`

**Malos, y cómo quedarían:**

| Actual | Problema | Propuesta |
|---|---|---|
| `test_hc39_payloads_de_ia` | ID, y no dice qué se espera del payload | `test_ollama_payload_lleva_options_y_keep_alive` |
| `test_hc10_coverage_ratio` | Dice el tema, no el resultado | `test_coverage_returns_fraction_found` |
| `test_caso_7_envio_pesado_tope` | "caso_7" no informa nada | `test_envio_pesado_usa_el_tope` |
| `test_hc55_dedup_con_vencimiento_columnas_y_vps_sin_configurar` | Tres conductas en un test | Tres tests, uno por conducta |
| `describe('HC05 — slugUnico (desempate estable de colisiones)')` | ID y explicación en el describe | `describe('slugUnico')` |
| `test_happy_path_devuelve_true_ok` | Mezcla idiomas, y "happy path" no dice qué pasa | `test_allows_trade_when_all_checks_pass` |
| `test_señal_sin_historia_devuelve_none_no_false` | ñ en el identificador | `test_senal_sin_historia_devuelve_none` |
| `test_NO_rota_si_la_mejora_no_supera_el_costo` | Mayúsculas de énfasis | `test_no_rota_si_la_mejora_no_cubre_el_costo` |
| `it('pedido desde el PANEL DE SUPABASE (sólo conoce el Site URL): va al consultorio de la cuenta')` (91 caracteres) | Largo, mayúsculas, paréntesis | `it('manda al consultorio de la cuenta si el pedido viene del panel de Supabase')` y el resto en un comentario |
| `test_la_6_es_la_5_con_apalancamiento` | Jerga interna | Sirve en un repo privado. En uno público no se entendería |
