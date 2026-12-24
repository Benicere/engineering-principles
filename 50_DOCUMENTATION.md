# Protocolo de documentación

> **Para:** quien arranca o mantiene un proyecto (persona o IA) · **Clase:** REGLA ·
> **Revisado:** 14/12/2026
> **Responde:** ¿qué documentos lleva cada proyecto, cómo se llaman, qué va en cada uno y
> cómo se mantienen al día?

Aplica la regla 12 de `00_RULES.md` ("Los documentos no mienten") y la 13 (idiomas).
Los esqueletos de §6 ya vienen en `web-scaffold`: el protocolo llega con el clon y no
depende de acordarse.

## Índice

1. [Principios](#1-principios)
2. [Idiomas](#2-idiomas)
3. [El conjunto de documentos](#3-el-conjunto-de-documentos)
4. [Qué lleva cada tipo de proyecto](#4-qué-lleva-cada-tipo-de-proyecto)
5. [Encabezado común](#5-encabezado-común)
6. [Esqueletos](#6-esqueletos)
7. [Dónde va lo privado](#7-dónde-va-lo-privado)
8. [Lo que vive fuera de los repos](#8-lo-que-vive-fuera-de-los-repos)
9. [Cómo se mantiene](#9-cómo-se-mantiene)

---

## 1. Principios

1. **Un documento, una audiencia, una pregunta.** Cada archivo declara arriba para quién es y
   qué pregunta responde. Si necesita "y" para describirse, son dos archivos.
2. **Cada dato vive en un solo lugar; los demás enlazan** (regla 1). La única copia permitida
   es la vidriera bilingüe (`README.md` ↔ `README.es.md`), y lleva fecha de revisión.
3. **Los números que cambian no se escriben**: se escribe *dónde mirarlos* (comando, tablero,
   CI). Si hace falta una foto, va con fecha: "al 03/12/2026: 667 tests". Ningún documento
   escribe cuántos tests hay.
4. **Tres clases**: VIVO (se actualiza en el mismo commit que el código), REGLA (cambia solo por
   decisión explícita), HISTÓRICO (fechado, no se toca: un número viejo dentro de una entrada
   fechada no es un error, es un registro). Cada archivo dice su clase.
5. **Técnico versionado, sensible aparte.** Lo que sirve para entender o mantener el código va en
   git. Lo que tiene datos de clientes, negocio, infraestructura o personas va en `docs/private/`
   (ignorado y respaldado). Los secretos no van en ningún documento: el documento dice *dónde*
   están.
6. **Nombres de archivo en inglés; contenido según la audiencia.** En la raíz solo lo que
   cualquier dev espera encontrar (`README`, `LICENSE`, `CHANGELOG`, `CLAUDE`, `AGENTS`). Todo lo
   demás va en `docs/` con los nombres fijos de §3, en inglés, `MAYÚSCULAS-CON-GUIONES.md`, sin
   espacios ni acentos. Las secciones internas de cada documento siguen el idioma del documento.
7. **La memoria de Claude no guarda hechos del proyecto.** Solo preferencias del usuario y
   feedback. Si un hecho importa para la próxima sesión, va al repo (hoja de ruta, decisión,
   trampa).

## 2. Idiomas

Es la regla 13 de `00_RULES.md` aplicada a los documentos.

| Archivo | Idioma |
|---|---|
| `README.md` | **Inglés**: es lo que ve un reclutador o un dev de afuera. Va en todos los repos, también en los de clientes (corto). |
| `README.es.md` | Español: mismo contenido, misma estructura. Ambos con `Reviewed: DD/MM/YYYY` / `Revisado: DD/MM/AAAA` y la misma fecha. |
| `CHANGELOG.md` | Inglés, formato Keep a Changelog (`Added` / `Changed` / `Fixed` / `Removed`). |
| `CLAUDE.md`, `docs/` internos, sesiones, decisiones | Español. |
| Tests y mensajes de commit | Los del código (ver `55_TEST_NAMING.md`). |
| `AGENTS.md` | Lo que escriba Next (no se edita a mano). |

Para que la doble vidriera no sea cara de mantener, el README es **corto** (≤ 150 líneas): todo lo
largo vive en `docs/` y el README enlaza. Herramientas personales sin git llevan solo `README.md`
en español; si algún día van a git, pasan a la regla.

## 3. El conjunto de documentos

**Nombres fijos.** Clase entre paréntesis.

| Archivo | Audiencia | Pregunta que responde |
|---|---|---|
| `README.md` + `README.es.md` (VIVO) | alguien de afuera | ¿Qué es, cómo lo corro, cómo lo pruebo, dónde sigo leyendo? |
| `CLAUDE.md` (VIVO) | la IA + quien mantiene | ¿Qué arquetipo es, qué tengo que saber antes de tocar y qué actualizo cuando cambio algo? |
| `AGENTS.md` | otras IAs / Next | (lo genera Next; `CLAUDE.md` lo importa con `@AGENTS.md` en la línea 1) |
| `LICENSE` (REGLA) | todos | ¿Qué puedo hacer con esto? |
| `CHANGELOG.md` (HISTÓRICO por versión) | quien mantiene forks / clientes | ¿Qué cambió en cada versión y qué hay que hacer al actualizar? |
| `docs/ARCHITECTURE.md` (VIVO) | quien mantiene | ¿Cómo está armado, qué hace cada pieza, qué invariantes no se rompen? |
| `docs/ROADMAP.md` (VIVO; "Hecho" es HISTÓRICO) | quien mantiene + IA | ¿Dónde estamos, qué sigue, qué se descartó? |
| `docs/TASKS.md` (VIVO) | el dueño / el cliente | ¿Qué tiene que hacer una persona fuera del código? |
| `docs/MANUAL.md` (VIVO) | quien usa u opera | ¿Cómo se levanta, se usa, se despliega, se da de alta un cliente, qué hago si falla? |
| `docs/SCOPE.md` (REGLA) | quien mantiene + el dueño | ¿Para qué cliente, con qué alcance, hitos y riesgos? (servicios que se venden) |
| `docs/RULES.md` (REGLA) | IA + quien mantiene | ¿Qué reglas propias de este proyecto (además de standards) no se rompen? |
| `docs/PITFALLS.md` (VIVO) | IA + quien mantiene | ¿Qué ya nos mordió y cómo se reconoce? |
| `docs/decisions/NNNN-titulo.md` (HISTÓRICO; estado VIGENTE/REEMPLAZADA) | quien mantiene + IA | ¿Por qué se eligió esto y qué haría reabrirlo? (formato ADR) |
| `docs/postmortems/AAAA-MM-DD-titulo.md` (HISTÓRICO) | quien mantiene | ¿Qué se rompió, cuánto costó, qué lo previene? |
| `docs/sessions/AAAA-MM-DD.md` (HISTÓRICO) | quien retoma + cliente | ¿Qué se hizo en esta sesión y qué quedó pendiente? |
| `docs/MIGRATIONS.md` (VIVO) | quien mantiene | ¿Qué hace cada migración y cuáles están aplicadas? |
| `docs/INVENTORY.md` (VIVO) | quien mantiene | ¿Qué hace cada archivo? |
| `docs/experiments/NN-titulo.md` (HISTÓRICO) | quien investiga | ¿Qué hipótesis, con qué criterio firmado antes, y qué dio? |
| `docs/*.html` (VIVO) | terceros | la misma arquitectura o flujo, en visual (se actualiza junto al `.md` que lo origina; lleva selector claro/oscuro y cumple §6 "Explicaciones visuales") |
| `tests/README.md` (VIVO) | quien mantiene | ¿Cómo se corren los tests, qué no tocan y qué archivo cubre qué módulo? (ver `55_TEST_NAMING.md`) |
| `docs/private/` (ignorado) | el dueño | negocio, clientes, infraestructura, planes personales |

Dentro de `docs/private/` los nombres también son fijos: `BUSINESS.md` (modelo, precios,
decisiones comerciales), `CLIENTS.md` (quién, en qué estado, descartados), `INFRA.md` (hosts, IPs,
cuentas, dónde está cada secreto, sin el secreto), `FLEET.md` (operación de una flota de forks) y
lo que haga falta con el mismo formato.

**Cuándo un tema merece archivo propio en `docs/`**: cuando tiene una pregunta propia, más de
~150 líneas y se lee en un momento distinto que la arquitectura. Se nombra con el tema, en inglés
(`docs/SLOS.md`, `docs/MULTI-TENANT.md`), y se enlaza desde `CLAUDE.md`.

## 4. Qué lleva cada tipo de proyecto

**O** obligatorio · **R** recomendado · **C** cuando aplica (condición al lado) · — no.

Las columnas son tipos de proyecto, no arquetipos. Guía: *Bot / CLI* = arquetipo 10;
*Servicio* = 20; *Web de cliente* = 30, 35 o 40 hecho para un cliente; *Producto / plantilla* =
un molde del que salen forks (35 o 40); *Fork* = una copia de un molde para un cliente. Cada
arquetipo dice qué columna le toca.

| Documento | Bot / CLI Python | Web de cliente | Producto / plantilla (molde) | Servicio (FastAPI + Next) | Fork de un molde | Lab / herramienta personal |
|---|---|---|---|---|---|---|
| `README.md` + `README.es.md` | O | O | O | O | O (corto: qué consultorio/tienda, qué cambió respecto del molde) | R (`README.md` en español alcanza sin git) |
| `CLAUDE.md` | O | O | O | O | O (5 líneas: "seguí el `CLAUDE.md` del molde" + diferencias) | R |
| `LICENSE` | O | O (propietaria) | O | O | hereda | C (si va a git) |
| `CHANGELOG.md` | — | — | **O** (los forks lo necesitan para actualizar) | R | — | — |
| `docs/ARCHITECTURE.md` | O | C (si hay backend, VPS o datos externos) | O | O | — (es la del molde) | — |
| `docs/ROADMAP.md` | O | O | O | O | — (usa la del molde) | R |
| `docs/TASKS.md` | C (cuentas, despliegues manuales) | O | O | O | O (datos del cliente) | — |
| `docs/MANUAL.md` | O (si corre solo o tiene despliegue) | R (manual para el cliente) | O | O | — | — |
| `docs/SCOPE.md` | — | — | C | O | — | — |
| `docs/RULES.md` | C (si las reglas propias pasan de ~20 líneas) | — | C | C | — | — |
| `docs/PITFALLS.md` | C (más de ~10 trampas) | C | C | C | — | — |
| `docs/decisions/` | R | R | O | O | — | — |
| `docs/postmortems/` | C (falló algo en producción) | C | C | C | — | — |
| `docs/sessions/` | R | **O** (el cliente participa) | R | R | — | — |
| `docs/MIGRATIONS.md` | C (DB) | C | C (DB) | O | — | — |
| `docs/INVENTORY.md` | — | — | C (más de ~150 archivos) | — | — | — |
| `docs/experiments/` | C (investigación) | — | — | — | — | C |
| `tests/README.md` | O (si hay tests) | C | O | O | — | — |
| `docs/private/` en `.gitignore` | O | O | O | O | O | C (si va a git) |

`docs/sessions/` es obligatorio solo en webs de clientes; en el resto, `git log` y la hoja de ruta
ya cubren casi todo cuando trabaja una sola persona, por eso queda recomendado.

Reglas de tamaño: `README.md` ≤ 150 líneas; `CLAUDE.md` ≤ 300 (se lee entero antes de cada tarea);
los demás sin tope pero con índice si pasan de 200.

## 5. Encabezado común

Todo documento interno (en español) arranca así:

```markdown
# <Título>

> **Para:** <audiencia> · **Clase:** VIVO | REGLA | HISTÓRICO · **Revisado:** DD/MM/AAAA
> **Responde:** <la pregunta, en una línea>
```

Esa línea hace visible a simple vista lo que de otro modo se descubre leyendo: para quién es y si se
puede tocar. El README lleva su propia línea de estado (ver §6).

## 6. Esqueletos

Cada esqueleto es el mínimo; las secciones marcadas *(opcional)* se agregan si hay algo que decir.
Los esqueletos listos para copiar están en `web-scaffold`.

### `README.md` (inglés) — `README.es.md` es el espejo en español

```markdown
# <Project name> — <one line: what it does, for whom>

> **Status:** <prototype | in production | archived> · Reviewed: DD/MM/YYYY · [Español](README.es.md)

<Screenshot or diagram>

## What it is
Two short paragraphs: the problem and how this solves it.

## Quick start
    <3 commands max: install, configure, run>

## Tests
    <one command> — what the suite covers, in one line (no hand-written counts).

## How it works
Short diagram or 5 lines. Full detail: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) (Spanish).

## Project structure
| Folder | What lives there |

## Documentation
| Doc | Answers |
(links to docs/: architecture, roadmap, manual, decisions)

## Glossary         (optional: domain terms without an exact translation)
## What I learned   (optional, portfolio repos)
## License
```

### `CLAUDE.md`

```markdown
@AGENTS.md            ← solo en proyectos Next

# <Proyecto> — guía para Claude

> **Para:** IA y mantenedor · **Clase:** VIVO · **Revisado:** DD/MM/AAAA
> Este archivo **apunta, no copia**. Las reglas universales están en
> `standards/00_RULES.md` + el arquetipo; la documentación sigue `50_DOCUMENTATION.md`
> y los tests `55_TEST_NAMING.md`. Acá va solo lo propio.

## Qué es
Dos líneas + link al README.

## Arquetipo y excepciones
- **Arquetipo:** NN (`standards/NN_*.md`) · **Tipo de proyecto (50 §4):** <columna>
- **Excepciones:** ninguna. (Cada una: qué regla no se cumple y por qué.)
- **Elecciones distintas del default del arquetipo:** <cuál y por qué> (regla 17)

## Leer antes de tocar
| Doc | Cuándo leerlo |
| docs/ARCHITECTURE.md | antes de cambiar un flujo o una tabla |
| docs/ROADMAP.md | antes de proponer trabajo nuevo |
| docs/decisions/ | antes de re-litigar algo |
| docs/PITFALLS.md | si algo "no tiene sentido" |

## Stack y comandos
Una línea de stack. Comandos: build / test / check (o link al README).

## Reglas duras de este proyecto
Solo las que no están en standards. Cada una con su porqué en una línea
(o link a la decisión).

## Datos personales de terceros        (si guarda; regla 4)
Qué datos, para qué, cuánto tiempo y cómo se borran.

## Trampas (las más frecuentes)
- **Síntoma** → causa → cura. (Si pasan de ~10, van a docs/PITFALLS.md.)

## Cuando cambiás algo, actualizá
| Cambió | Actualizar |
| archivo nuevo o borrado | docs/INVENTORY.md o ARCHITECTURE §componentes |
| flujo, tabla, política | docs/ARCHITECTURE.md (+ su .html) |
| cómo se usa o se da de alta | docs/MANUAL.md |
| migración | docs/MIGRATIONS.md |
| decisión técnica o de producto | docs/decisions/NNNN-*.md |
| trampa nueva | docs/PITFALLS.md |
| qué sigue / qué se terminó | docs/ROADMAP.md |
| algo para una persona (cuentas, trámites) | docs/TASKS.md |
| versión publicada (moldes) | CHANGELOG.md |
| README.md | README.es.md el mismo día (y la fecha de revisión) |

## Qué entra en este archivo y qué no
Entra: arquetipo, excepciones, reglas propias, trampas frecuentes, punteros.
**No entra**: estado (va en ROADMAP), bitácora (git log / sesiones),
datos personales, números que cambian.
```

### `docs/ARCHITECTURE.md`

```markdown
# Arquitectura
> **Para:** quien mantiene · **Clase:** VIVO · **Revisado:** … · Versión visual: architecture.html (opcional)
> **Responde:** ¿cómo está armado, qué hace cada pieza y qué invariantes no se rompen?

## 1. El problema que resuelve el diseño
## 2. Vista general (diagrama del flujo principal)
## 3. Componentes — qué hace cada carpeta/archivo
## 4. Modelo de datos            (si hay DB: tablas, relaciones, unidades de cada columna)
## 5. Flujos clave               (uno por subsección, de punta a punta)
## 6. Invariantes                (lo que nunca puede pasar y quién lo garantiza: DB, código, test)
## 7. Configuración y secretos   (capas; dónde vive cada cosa, sin valores)
## 8. Riesgos y mitigaciones
## 9. Puntos de extensión        (lo previsto, no implementado)
## 10. Lo que este documento NO cubre
```

### `docs/ROADMAP.md`

```markdown
# Hoja de ruta
> **Para:** quien mantiene + IA · **Clase:** VIVO (la sección Hecho es HISTÓRICA) · **Revisado:** …
> **Responde:** ¿dónde estamos, qué sigue y qué se descartó?

## Estado (al DD/MM/AAAA)
5–10 líneas: qué corre, dónde, en qué fase. Los números se miran en <comando/tablero>.

## Ahora
Lo que está en curso.

## Pendiente
### <Tarea>  — prioridad alta|media|baja
- **Por qué:** …
- **Cómo:** …
- **Terminado cuando:** …
(Si no se puede escribir el porqué y el cómo en 2–3 oraciones, no está madura.)

## Descartado
- <Idea> — descartada el DD/MM porque … (ver decisions/NNNN). No re-proponer sin causa nueva.

## Hecho
### DD/MM/AAAA — <título>   (no se borra, no se reescribe)

## Reglas para mantener este archivo
```

### `docs/TASKS.md`

```markdown
# Tareas fuera del código
> **Para:** el dueño / el cliente · **Clase:** VIVO · **Revisado:** …
> **Responde:** ¿qué tiene que hacer una persona fuera del código?
> Lo de código va en ROADMAP. Ítems de 5 oraciones como máximo.
> Nunca contraseñas ni tokens: decir dónde están.

## Bloquea la entrega / urgente
## Dueño (cuentas, consolas, trámites)
## Cliente (datos que faltan — cada uno marcado `TODO CLIENTE` en el código)
## Decidir
## Esperando a terceros
```

### `docs/MANUAL.md`

```markdown
# Manual
> **Para:** quien usa u opera · **Clase:** VIVO · **Revisado:** …
> **Responde:** ¿cómo se levanta, se usa, se despliega y qué hago si falla?

## 1. Qué es, en dos párrafos
## 2. Cómo se usa (una subsección por rol: dueño, cliente final, operador)
## 3. Puesta en marcha (una sola vez)
## 4. Operación del día a día
## 5. Desplegar
## 6. Alta de un cliente / fork nuevo      (productos y plantillas)
## 7. Backups y recuperación — último restore probado: DD/MM/AAAA
## 8. Cuando algo falla (síntoma → qué hacer)
## 9. Lo que NO hay que hacer
```

### `docs/decisions/NNNN-titulo.md` (ADR)

```markdown
# NNNN — <Decisión en una línea>
> **Clase:** HISTÓRICO · **Estado:** VIGENTE | REEMPLAZADA por NNNN · **Fecha:** DD/MM/AAAA

## Contexto          qué pasaba, qué problema había
## Decisión          qué se eligió
## Por qué           y qué alternativas se descartaron, cada una con su motivo
## Consecuencias     qué cuesta, qué habilita, qué queda prohibido
## Qué la reabriría  la "causa nueva" concreta que justificaría re-litigarla
```

### `docs/postmortems/AAAA-MM-DD-titulo.md`

```markdown
# <Título que se recuerde>
> **Clase:** HISTÓRICO · **Fecha del incidente:** … · **Escrito:** …

## Qué pasó
## Cuándo           (inicio, detección, arreglo)
## Cómo se detectó
## Cuánto costó
## Por qué fue posible
## Qué lo arregló   (commit)
## Qué lo previene  (test, alerta, regla)
## Qué quedó sin resolver
## La lección, en una línea
```

### `docs/sessions/AAAA-MM-DD.md`

```markdown
# Sesión AAAA-MM-DD (<quién>)
> **Clase:** HISTÓRICO

## Estado inicial   commit de partida, qué trajo el pull
## Pedidos          qué se pidió y qué se hizo, con archivos tocados
## Commits
## Pendientes       → lo que sobrevive a la sesión se pasa a ROADMAP o TASKS
## Notas
```

### `docs/MIGRATIONS.md`

```markdown
# Migraciones
> **Clase:** VIVO · **Aplicadas en producción hasta:** NNNN (verificado DD/MM con …)

## Línea de tiempo
| N° | Nombre | Estado | Qué hace (1–2 oraciones; el porqué está dentro del .sql) |
## Cómo se aplica una
## Cómo se prueba en local
## Utilidades que NO son migraciones
```

### `CHANGELOG.md` (inglés, Keep a Changelog)

```markdown
# Changelog
Format: keepachangelog.com · Versions: YYYY.MM.DD or semver.

## [Unreleased]
### Added
### Changed
### Fixed
### Removed
### Upgrading a fork   (concrete steps, if needed)
```

### `tests/README.md`

```markdown
# Tests
> **Para:** quien mantiene · **Clase:** VIVO · **Revisado:** …

## Cómo correrlos
<todos> · <un archivo> · <filtrar por palabra>. La lista sale de la herramienta
(`pytest --collect-only -q` / `npx vitest list`); acá no se escribe cuántos hay.

## Qué no tocan
Red, LLM, DB real (o cuáles sí y por qué).

## Fixtures y datos

## Archivo → módulo que cubre
| Archivo | Módulo |
```

### Explicaciones visuales (`docs/*.html`, figuras, diagramas interactivos)

No es un esqueleto sino tres condiciones que se verifican antes de entregar. Salieron de una
figura (radar de work_finder, 14/12/2026) que se recorría sola sin poder frenarla, tenía el pie en
gris chico sobre gris y no dejaba acercarse a una pieza.

| Condición | Cómo se verifica |
|---|---|
| **El lector lleva el ritmo.** Nada avanza ni se anima solo por defecto; un recorrido automático arranca en pausa y tiene botón visible Reproducir / Pausa. Con `prefers-reduced-motion`, nada se mueve. | Abrir la página y esperar 10 s sin tocar nada: no cambia nada. |
| **Se lee cómodo.** Texto de lectura ≥ 16 px; leyendas, notas y pies ≥ 14 px. Todo texto con contraste ≥ 4,5:1 (WCAG AA) en modo claro y oscuro. | Medir `font-size` computado y contraste de cada estilo de texto en los dos modos (script en el navegador headless), no a ojo. |
| **Se puede enfocar.** Con muchos componentes, además de la vista general hay vista enfocada: al elegir una pieza o etapa la vista se acerca a ella, con botón para volver; zoom con rueda o pellizco y arrastre. **La rueda nunca le roba el scroll a la página:** el zoom con rueda y el arrastre se activan con un clic sobre la figura (Shift+clic activa todas), se ve que están activos, y Esc o un clic afuera los apagan. | Elegir una etapa y capturar: la pieza ocupa buena parte de la figura. Con el mouse sobre la figura sin activarla, la rueda baja la página. |

## 7. Dónde va lo privado

- **En cada repo**: `docs/private/` en `.gitignore` desde el primer commit (la plantilla lo trae).
- **Respaldo**: el repo privado `documentacion-de-proyectos`, con una carpeta `private/` por
  proyecto.
- **Secretos**: en `.env` / `.env.local` y en el gestor de contraseñas. `INFRA.md` dice *dónde*
  están y *quién* los tiene, nunca el valor.
- **En la doc versionada**: placeholders (`$VPS`, `botuser@IP_DEL_VPS`).
- **Chequeo antes de publicar un repo**: `gitleaks` + `grep` de IPs y tokens sobre los `.md` y
  `.tex` versionados. Si algo aparece en el historial, se anota y se rota; el historial no se
  reescribe.

## 8. Lo que vive fuera de los repos

| Qué | Dónde |
|---|---|
| Reglas universales (el qué y el porqué, con sus casos) | `standards/00_RULES.md` |
| Arquetipos | `standards/10_*` … `40_*` |
| Este protocolo | `standards/50_DOCUMENTATION.md` |
| Convención de nombres de tests | `standards/55_TEST_NAMING.md` |
| Protocolos transversales (por ejemplo, alta de un sitio nuevo: cuentas y SEO) | `standards/60_*.md` cuando se escriban |
| Perfil y preferencias del dueño | solo la configuración global de Claude (`~/.claude/CLAUDE.md`). Ningún repo lo repite |
| Hechos de cada proyecto | en su repo; la memoria de Claude solo enlaza |

Si `standards` se publica, los `CLAUDE.md` enlazan por URL y no por ruta local.

## 9. Cómo se mantiene

- La tabla "Cuando cambiás algo, actualizá" de cada `CLAUDE.md` es la regla: **la doc se toca en
  el mismo commit** que el código.
- Una vez por mes, o antes de publicar: pasada de auditoría (cada número contra su fuente;
  clasificar VIVO / REGLA / HISTÓRICO; los históricos no se tocan).
- *(Futuro, no ahora)*: un script `docs-check` en la plantilla que verifique que existan los
  archivos obligatorios, que no haya enlaces rotos, que `README.md` y `README.es.md` tengan la misma
  fecha de revisión, y que no haya IPs ni tokens en los `.md` versionados. Se correría en
  `npm run check` / `make ci`.
