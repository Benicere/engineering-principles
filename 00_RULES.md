# Reglas de trabajo

> **Para:** quien arranca o mantiene cualquier proyecto (persona o IA) · **Clase:** REGLA ·
> **Revisado:** 03/12/2026
> **Responde:** ¿qué reglas valen en todos los proyectos, sin importar lenguaje ni framework?

> **Una sola fuente.** Este archivo reemplaza a dos documentos anteriores (`REGLAS.md` y
> `00_PRINCIPIOS_DE_ORO.md`) que decían cosas parecidas en dos lugares. Los dos quedaron
> archivados con fecha y motivo (fuera de este repo).
>
> Cada regla tiene cuatro partes: **la regla**, **por qué** (el error que la originó),
> **cómo se rompe** y **cómo se verifica en un proyecto**. La última parte es la que
> acerca la regla a lo que se hace de verdad: si no se puede verificar, es una opinión.

---

## Cómo se usa

1. Rigen siempre estas reglas, sin importar lenguaje ni framework.
2. Cada proyecto declara en su `CLAUDE.md` **qué arquetipo es** (`10` bot/CLI Python,
   `20` servicio FastAPI + Next, `30` landing estática, `35` landing transaccional,
   `40` web app con DB) y lee ese archivo.
3. La documentación sigue `50_DOCUMENTATION.md` y los nombres de los tests,
   `55_TEST_NAMING.md`.
4. **Excepciones declaradas, nunca silenciosas.** Si un proyecto no cumple una regla a
   propósito, lo dice en su `CLAUDE.md` con el motivo. Una excepción sin motivo escrito
   es un incumplimiento.
5. Una vez por proyecto (y cuando cambia mucho) se pasa la lista de verificación del
   final. Lo que falla se arregla o se declara como excepción.

---

# Parte I · Cómo se organiza

## 1 · Cada dato vive en un solo lugar, y cada trabajo se hace una sola vez

**La regla, en dos mitades.**

- **Datos:** el horario, un precio, un mail de contacto, una IP, un umbral: una sola
  fuente. Todo lo demás la consulta.
- **Trabajo:** una medición, una lectura de archivo, un pedido a una API o un cálculo
  costoso se hace una vez y su resultado se pasa a quien lo necesita. No se repite el
  mismo proceso en cada paso.

**Lo que NO dice.** Repetir un patrón de código que cumple la misma función en contextos
distintos está bien. Lo que importa es que no haya dos verdades sobre un dato ni dos
veces el mismo trabajo.

**Por qué.** Un dato duplicado son dos verdades esperando contradecirse. Un trabajo
duplicado no se nota en un proyecto chico y se vuelve el cuello de botella cuando crece.

**Cómo se rompe.**
- Cambiás el horario en la configuración y el mail de confirmación sigue mostrando el
  viejo, porque estaba escrito ahí también.
- El radar de ofertas medía la GPU tres veces por minuto y normalizaba el mismo texto
  cuarenta veces por oferta. Nadie lo veía, porque cada vuelta tardaba poco.

**Cómo se verifica.**
- Buscá cualquier constante del negocio (IP, precio, umbral, mail) en todo el repo: si
  aparece dos veces, una sobra.
- En el camino que más se ejecuta (el ciclo, el request, el render), contá cuántas veces
  se lee, se mide o se pide lo mismo. Más de una vez sin motivo escrito es un hallazgo.

---

## 2 · Lo que calcula va separado de lo que habla con el mundo

| Tipo | Qué hace | Ejemplo |
|---|---|---|
| **Puro** | Recibe datos, devuelve datos | "¿Este turno se superpone con otro?" |
| **Adaptador** | Habla con la base, la red, el mail | "Traé los turnos de mañana" |

**Por qué.** La función pura se prueba en un segundo. La que consulta la base necesita
una base. Mezcladas, no se puede probar ninguna de las dos.

**Cómo se rompe.** `validar_turno()` que además manda el WhatsApp de confirmación.

**Cómo se verifica.** Las funciones de reglas de negocio no importan clientes de red,
base ni mail. Los tests de esas funciones corren sin red.

---

## 3 · Los nombres no mienten

- `confirmar_turno()` y `confirmar_turno_v2()`: uno sobra.
- `nuevo`, `final`, `v2`, `_old`, `definitivo`: nadie decidió.
- `calcular_total()` calcula el total; no guarda, no manda mails.
- **Vale para los tests:** el nombre del test dice qué verifica (`test_rechaza_senior`),
  no un número (`HC07`). Convención en `55_TEST_NAMING.md`.

**Cómo se verifica.** Leé solo los nombres de un módulo y de sus tests. Si algo te
sorprende al abrirlo, el nombre está mal.

---

## 4 · Antes de borrar, archivar. Excepto los datos personales de terceros

**Dos regímenes, según de quién es el dato.**

| Qué es | Qué se hace | Ejemplo |
|---|---|---|
| **Lo propio**: código, decisiones, experimentos, configuraciones, clientes dados de baja como relación comercial | Se archiva con fecha y motivo. No se borra. | Una estrategia de trading descartada queda documentada con su resultado. |
| **Datos personales de terceros**: salud, contacto, documentos de pacientes o compradores | **Política de retención**: qué se guarda, para qué, cuánto tiempo. Al vencer o si la persona lo pide, se borra o se anonimiza. Se registra que se borró, no lo borrado. | Un paciente pide la baja: se borran sus datos y queda "baja del paciente #123, 03/12/2026". |

**Por qué.** "¿Por qué este cliente no aparece?" es imposible de responder sobre un dato
borrado. Pero guardar datos de salud ajenos "por las dudas" viola la Ley 25.326 (y el
GDPR si el cliente es de afuera): ahí el riesgo es guardar, no borrar.

**Cómo se verifica.** Si el proyecto guarda datos personales de terceros, su `CLAUDE.md`
dice qué datos, cuánto tiempo y cómo se borran. Si no lo dice, es un hallazgo.

---

## 5 · Lo que no está escrito, no existió

Todo cambio a datos o esquema de producción se escribe primero como script o migración
versionada, se guarda, y después se ejecuta. Tiene que poder correrse dos veces sin
romper nada.

**Cómo se rompe.** Corregís algo a mano en la base un domingo. El lunes nadie sabe qué
cambió, por qué, ni cómo volver atrás.

**Cómo se verifica.** El esquema de la base sale entero de las migraciones del repo. Las
cargas usan `ON CONFLICT` o equivalente.

---

## 6 · Configuración y secretos fuera del código

- Lo que toca el dueño o el cliente, lo de infraestructura y los secretos van separados.
- **Secretos, IPs y datos personales: nunca en git.** `.env` ignorado + `.env.example`
  con valores de relleno.
- Ningún dato del negocio o de una persona escrito dentro del código.

**Cómo se rompe.** Una llave SSH commiteada "para que la instalación no pida nada". Un
token de Telegram dentro de un PDF de documentación.

**Cómo se verifica.** `gitleaks detect` sobre el árbol **y el historial**. `git grep` de
la IP del servidor da vacío. Si algo aparece en el historial, se anota y se rota el
secreto; el historial no se reescribe.

---

## 7 · Todo dato de afuera se valida antes de usarse

`Fuente → Validador → App`. Request, variables de entorno, respuesta de una API, salida
de un modelo de IA: nada se usa crudo. El error es claro y temprano.

**Cómo se verifica.** Cada borde (env, request, API de terceros, LLM) pasa por un
esquema (Zod, Pydantic) antes de llegar a la lógica.

---

# Parte II · Cómo no se pudre

## 8 · Ningún error se traga en silencio

Si capturás un error, lo registrás con su detalle. Si no lo vas a registrar, no lo
capturés: que explote. Un proceso que no puede seguir termina con código distinto de 0.

**Por qué.** Un error tragado dejó cuatro de cinco componentes muertos durante 42 días,
con todo reportando que funcionaba.

**Cómo se verifica.** `grep` de `except: pass`, `except Exception: pass`, `catch {}`
vacío: da cero.

---

## 9 · Los tests protegen; encontrar errores es otro trabajo

**Qué hace un test.** Impide que un error ya arreglado vuelva. Eso vale mucho, pero no
confundas cobertura con ausencia de errores: un test escrito con los mismos supuestos
que el código (por la misma persona o la misma IA) pasa en verde aunque el supuesto
esté mal.

**Qué test usar, con criterio:**

| Situación | Tipo de test |
|---|---|
| Código crítico o esencial con casos conocidos (una regla de negocio, un bug ya arreglado) | **Test puntual**: un caso concreto, nombre preciso. |
| Entradas con muchas formas posibles (parsers, filtros de texto, fechas, montos) | **Test generativo**: casos al azar o bordes generados (Hypothesis, fast-check) para ver cómo responde. |
| Integración con un tercero | Comparar contra **algo externo** (la respuesta real guardada, la documentación del proveedor), no contra otra parte del propio sistema. |

**Cómo se encuentran errores de verdad**, de más barato a más caro: probar de verdad lo
que asumís que funciona; comparar contra una fuente externa; buscar contradicciones entre
dos cosas que deberían coincidir; desconfiar de lo demasiado prolijo; medir en momentos
distintos.

**Y una que casi nadie hace:** todo comentario que afirma un número lleva un test que lo
verifica.

**"Healthcheck" no es un test.** La palabra se reserva para chequear un sistema que está
corriendo (`/health`, un `healthcheck.py`). Lo que vive en `tests/` son tests.

**Cómo se verifica.** La suite corre offline y en verde antes de cada commit, y el CI
corre lo mismo que el comando local.

---

## 10 · Antes de arreglar algo, leelo

Puede que no esté roto. De seis problemas diagnosticados en una revisión, dos no
existían. Saber qué está bien te dice qué proteger del próximo cambio.

---

## 11 · Los comentarios explican el porqué, no el qué

Si el comentario describe lo que hace el código, sobra. Si explica por qué se eligió ese
camino o qué no hay que tocar, se queda.

**El código explica sus invariantes.** Si el orden de algo importa, o algo parece
redundante pero no lo es, va un comentario que lo diga. Es el comentario que más evita
que alguien "lo arregle" y lo rompa.

---

## 12 · Los documentos no mienten

Un README desactualizado es peor que no tener README. Si cambia la arquitectura, el
documento se actualiza en el mismo commit. Los números que cambian (cuántos tests,
cuántos clientes) no se escriben a mano: se dice dónde mirarlos. El conjunto de
documentos y el formato de cada uno están en `50_DOCUMENTATION.md`.

**Cómo se verifica.** Los comandos del README corren tal cual en un clon limpio.

---

## 13 · Un idioma por capa, no un proyecto por idioma

| Capa | Idioma |
|---|---|
| Código: identificadores, nombres de tests, mensajes de commit | **Inglés** en todo proyecto que vaya a ser público o mostrado. Español aceptable en proyectos solo para clientes locales. **Los tests van en el idioma del código que prueban.** |
| Documentación pública: `README.md` | **Inglés.** `README.es.md` es su espejo en español, con fecha de revisión. Va en todos los repos, también en los de clientes (corto). |
| Interfaz para el usuario final | La del público del producto; i18n si sirve a los dos. |
| Documentación interna (`CLAUDE.md`, `docs/` internos, sesiones) | Español. |

Los nombres de los archivos de documentación van en inglés (`docs/ARCHITECTURE.md`,
`docs/ROADMAP.md`); su contenido, en el idioma de su audiencia (ver
`50_DOCUMENTATION.md`).

**Por qué no dos copias del proyecto.** Dos repos con el mismo código traducido son dos
fuentes de verdad (regla 1): cada arreglo hay que hacerlo dos veces y tarde o temprano
uno queda atrás. Lo que se traduce es lo que se lee (README e interfaz), no lo que se
ejecuta.

**Cómo se rompe.** Un test en inglés contra una función en español obliga a traducir de
cabeza para entender qué prueba. Traducir el código existente "de paso" mezcla un cambio
de nombres con cambios de lógica.

**Cómo se verifica.** `README.md` en inglés y `README.es.md` con la misma fecha de
revisión. En un mismo archivo de código no conviven los dos idiomas en los
identificadores. El código existente no se traduce sin una decisión explícita.

---

# Parte III · Cuando corre sin que lo mires

## 14 · Que esté vivo no significa que funcione

En orden de valor: ¿hace cuánto que no pasa lo que tiene que pasar? ¿Los datos son
correctos, no solo recientes? ¿Hizo hoy su tarea principal? ¿El proceso está vivo? (el
menos útil).

**Lo mínimo de todo lo que corre solo** (no es "nivel pro"):

- **Un comando de estado** con todo el sistema en una pantalla (`--json` para leerlo desde
  otro programa). Nadie debería mirar cinco lugares para saber si anda.
- **Latido por componente:** si un ciclo no produjo nada en N horas, alguien se entera.
  "El servicio está activo" no dice nada de la salud interna.
- **Alertas con enfriamiento guardado** (en la base o en un archivo): un reinicio no
  vuelve a mandar la misma alerta.
- **Logs estructurados:** texto para personas y JSON a elección. Nada de `print` como
  forma de diagnosticar.

**Cómo se verifica.** El comando de estado existe y responde las tres primeras preguntas.
Cada componente tiene su latido.

---

## 15 · Una alerta que salta de más es peor que ninguna

Ventana (un pico no alerta), mínimo de casos y calibración contra datos reales. Un
chequeo que falla sobre lo bueno se desactiva solo.

> Un umbral que no puede decir de dónde salió es una superstición.

**Cómo se verifica.** Cada umbral de alerta tiene escrito de dónde salió (la calibración,
el dato real).

---

## 16 · La protección también se verifica

Un backup que nunca se restauró no es un backup. Una alerta que nunca viste saltar no
sabés si salta. Forzá la condición, restaurá el backup, mirá que la protección actúe.

---

# Parte IV · Tecnología según la naturaleza del proyecto

## 17 · Se exige la necesidad, no la herramienta

Los arquetipos dicen **qué necesita** cada tipo de proyecto (migraciones versionadas,
validación de borde, auth con librería probada), **una elección por defecto** y **cuándo
conviene elegir otra**. Si el proyecto elige otra cosa, lo anota en su `CLAUDE.md` con el
porqué.

**Ejemplo.** "Migraciones versionadas" se cumple con Prisma o con migraciones SQL de
Supabase. Para un producto con datos aislados por cliente vía RLS, las de Supabase
son mejor elección, y el arquetipo no debería prohibirlas.

---

# Parte V · Detalles que no se negocian

## 18 · Un archivo, una responsabilidad; se abstrae con la segunda implementación

- Si para describir un archivo necesitás un "y", son dos archivos.
- No se inventan capas "para el día que haya N implementaciones": eso es deuda. Se
  abstrae cuando llega la **segunda implementación real**. Hasta entonces, repetir un
  patrón está bien (regla 1: lo que no se repite es el dato ni el trabajo).

**Cómo se verifica.** Ninguna interfaz o clase base tiene una sola implementación sin un
motivo escrito.

---

## 19 · Las fuentes externas se verifican, se vigilan y tienen respaldo

- **¿El dato es definitivo o provisorio?** Se averigua una vez, probando de verdad, y se
  deja un test o un candado que lo vigile.
- **Toda fuente externa crítica tiene refresco, validación y respaldo:** si cambia el
  formato, los límites o las tarifas, el sistema avisa y usa **el último valor válido
  conocido**. Nunca falla en silencio ni se corrige solo.

**Por qué.** El recolector de alpha_bot guardó durante meses predicciones creyendo que
eran datos finales.

**Cómo se verifica.** Cada fuente externa crítica dice en el código o en
`docs/ARCHITECTURE.md` si su dato es definitivo, y qué pasa cuando falla.

---

## 20 · El historial es la red de seguridad

Cada cambio coherente se commitea, con un mensaje que diga qué y por qué, y con la suite
en verde. No se acumulan cambios sin commitear.

**Cómo se verifica.** `git status` limpio al terminar una tarea. Commits chicos, cada
uno con un solo motivo.

---

## 21 · El tiempo va en UTC y cada número dice su unidad

- **Fechas y horas en UTC y con zona** (`TIMESTAMPTZ`, `datetime` con `tzinfo`). La hora
  local es asunto de lo que se muestra, no de lo que se guarda ni se calcula.
- **Cada dato numérico tiene una sola convención de unidad, escrita** (en el comentario
  de la columna o en el modelo): bruto o neto, con o sin IVA, pesos o dólares,
  segundos o minutos.

**Cómo se rompe.** turnos-wa arma el horario de atención (9 a 18) en UTC y ofrece turnos
de 6 a 15 hora argentina. En alpha_bot, un `pnl` que mezclaba bruto y neto descontó las
comisiones dos veces.

**Cómo se verifica.** `grep` de `datetime.now()` sin zona y de `new Date()` usado para
calcular: da cero o tiene motivo escrito. Las columnas de dinero dicen su unidad.

---

## Lista de verificación por proyecto

| # | Pregunta | Regla |
|---|---|---|
| 1 | ¿Alguna constante del negocio aparece dos veces? ¿Algún trabajo se repite en el camino caliente? | 1 |
| 2 | ¿La lógica de negocio se prueba sin red? | 2 |
| 3 | ¿Los nombres de funciones y tests dicen lo que hacen? | 3 |
| 4 | ¿Guarda datos personales de terceros? ¿Está escrita la política de retención? | 4 |
| 5 | ¿El esquema sale entero de las migraciones? | 5 |
| 6 | ¿`gitleaks` limpio en árbol e historial? ¿La IP fuera del repo? | 6 |
| 7 | ¿Todo borde valida con un esquema? | 7 |
| 8 | ¿Cero `catch` vacíos? | 8 |
| 9 | ¿Suite offline, verde, igual en CI y local? | 9 |
| 10 | ¿README actualizado y sus comandos corren? ¿Están los documentos que pide `50_DOCUMENTATION.md`? | 12 |
| 11 | ¿Idiomas según la capa? | 13 |
| 12 | Si corre solo: ¿comando de estado, latido por componente, alertas calibradas con enfriamiento? | 14-16 |
| 13 | ¿Arquetipo declarado y excepciones declaradas con motivo en `CLAUDE.md`? | Cómo se usa, 17 |
| 14 | ¿Alguna abstracción con una sola implementación sin motivo? | 18 |
| 15 | ¿Cada fuente externa crítica dice si su dato es definitivo y qué pasa cuando falla? | 19 |
| 16 | ¿`git status` limpio y commits con un solo motivo? | 20 |
| 17 | ¿Fechas en UTC con zona y unidades escritas? | 21 |

---

## Lo que estas reglas no cubren

- Si la idea del proyecto sirve.
- Errores de criterio en la regla de negocio: las reglas van a confirmar que está bien
  implementada.
- Lo que necesita que alguien mire con una sospecha. Eso no crece solo.

*Salieron de proyectos reales con errores documentados. Que funcionen en otro lado es
una suposición razonable, no un resultado probado.*
