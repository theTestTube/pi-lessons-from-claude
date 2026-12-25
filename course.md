# Adopción de pi-agent — curso completo (texto para entrenamiento)

> **Aviso.** Material educativo público y sin garantía, contrastado con los docs de pi 1.11.0.
> El código de ejemplo se ejecuta con los permisos del usuario y no está auditado para producción.
> Este documento no contiene configuración, credenciales ni datos personales de nadie.
> Advertencias completas: `DISCLAIMER.md`. Documentación oficial: <https://docs.pi.dev/latest>.
>
> Generado desde las lecciones HTML con `tools/build_course_md.py`. La versión canónica
> —con quizzes y ejercicios interactivos— son los HTML de `lessons/` y `reference/`.

## Índice

1. Lección 1 — Generalidades
2. Lección 2 — Lo que pierdes
3. Lección 3 — Lo que ganas
4. Lección 4 — Resumen
5. Lección 5 — Tu primer gate
6. Apéndice A — Matriz pi ↔ Claude Code
7. Apéndice B — Extensiones de pi
8. Apéndice C — Programa y alcance

---

# Lección 1 — Generalidades

Qué es pi, qué piezas lo forman, dónde vive la configuración y cómo arrancar una sesión real. Al terminar sabrás orientarte en la TUI sin consultar la doc.

El objetivo del curso: adoptar **pi-agent** sin perder productividad viniendo de Claude Code. El truco es cambiar la pregunta de «¿tiene lo de Claude?» a «¿qué piezas forman pi y cómo las ensamblo?» — porque en pi casi todo es composición, no una caja cerrada.

## La identidad: minimal, extensible, tuyo

El README de pi lo dice literal:

> “Pi ships with powerful defaults but **skips features like sub-agents and plan mode**. Ask Pi to build what you want, or install a package that does it your way.”

Donde Claude te vende funciones hechas (README), pi te da una **máquina de ensamblar**: mismo núcleo, cinco interfaces, y un sistema de recursos que compones a tu gusto. Esto define límites reales (lo verás en la lección 2) y ventajas reales (lección 3).

## La arquitectura mental (5 ideas)

### 1 · La sesión es un árbol, no una línea

Una sesión es un fichero JSONL de **entradas en árbol**. Cada rama es una historia alternativa; varias ramas viven en la misma sesión. La rama activa alimenta el siguiente turno del modelo ([how-pi-works](https://docs.pi.dev/latest/how-pi-works)). Por eso `/tree`, `/fork` y `/clone` son de primera clase: volver «atrás» no borra la rama que dejas, la resume.

### 2 · El contexto se compone de cuatro fuentes

- **La rama activa** de la sesión (mensajes, tools).
- **Context files**: pi lee `AGENTS.md`, `CLAUDE.md` y `AGENTS.override.md` desde el agent-dir y los ancestros. `un CLAUDE.md se lee igual`
- **Skills**, cargadas “perezosas”: solo el nombre y descripción van en el prompt; el contenido completo se lee cuando la tarea lo pide (`/skill:nombre` lo fuerza).
- **Tool declarations** + prompt templates expandidos antes de enviar.

### 3 · Los recursos son composición

Cuatro tipos de recurso, cada uno con su directorio en `~/.pi/agent/` (global) y `.pi/` (proyecto): **extensiones** (`extensions/`), **skills** (`skills/`), **prompt templates** (`prompts/`), **themes** (`themes/`). Se pueden agrupar en **pi packages** instalables con `pi install`.

### 4 · Cinco interfaces sobre el mismo motor

| Interfaz | Cuándo |
| --- | --- |
| TUI `pi` | Tú en el terminal, sesión interactiva (por defecto). |
| Print `pi -p "…"` | Un prompt, el texto final a stdout, y sale. Para pipelines y scripts. |
| JSON `pi --mode json "…"` | Eventos JSONL a stdout (progreso estructurado). |
| RPC `pi --mode rpc` | Subproceso de larga vida, control bidireccional por JSONL stdin/stdout. |
| SDK (`@earendil-works/pi-coding-agent`) | pi embebido en un proceso Node/Bun, API TypeScript directa. |

El mismo agente, sesiones, recursos y tools en las cinco. Esto es nueva superficie que Claude no te da igual de abierta ([cli-integration](https://docs.pi.dev/latest/cli-integration)).

### 5 · Configuración en dos capas + trust

Usuario: `~/.pi/agent/settings.json`, `keybindings.json`, `mcp.json`, `models.json`, `auth.json`. Proyecto: `.pi/settings.json` y demás, que **solo cargan tras darle trust al proyecto**. El trust se decide con el prompt inicial, con `/trust`, o con `--approve`. La config global se edita con `/settings` o pidiéndole a pi que la cambie (hay esquema JSON en `pi.dev/schemas/settings.schema.json`).

## Comandos y teclas que usas sí o sí

| Acción | pi | Análogo mental |
| --- | --- | --- |
| Abrir selector de modelo | `/model` · `Ctrl+L` | claude `/model` |
| Ciclar modelo / thinking | `Ctrl+P` · `Shift+Tab` | cambiar modelo |
| Expandir/comprimir salida de tools | `Ctrl+O` | ver tool calls |
| Mostrar/ocultar thinking | `Ctrl+T` | ver razonamiento |
| Añadir fichero/imagen al prompt | `@` · pegar imagen | `@path` |
| Run de terminal con/sin output | `!` / `!!` | `!cmd` |
| Editor externo | `Ctrl+G` | `/editor` |
| Interrumpir | `Esc` | Esc |
| Cola de follow-up | `Alt+Enter` · devolver `Alt+Up` | steering/follow-up |
| Menú de comandos | `/` | `/` |

Sesiones y contexto: `/new` `/resume` `/name` `/session` (fichero, id, mensajes, tokens, coste) `/tree` `/fork` `/clone` `/compact` `/export` `/share` `/import`. Sistema: `/settings` `/model` `/login` `/mcp` `/trust` `/reload` `/hotkeys` `/bug`. Referencia completa en [slash-commands](https://docs.pi.dev/latest/slash-commands).

> **Migración fácil:** las skills que ya tengas (`~/.agents/skills/*`) son la misma [spec Agent Skills](https://agentskills.io/specification) que pi implementa, y pi las descubre; tu `CLAUDE.md` se lee tal cual. No reescribes nada *de entrada*.

## Práctica · comprueba que el mapa te queda

> **Desafío (5 min):** entra en un repo real de tu elección y corre `pi`. Haz `/session`, `/hotkeys`, `@` para adjuntar un fichero, y `/export` a HTML. Luego `pi -p "resume este repo en 3 frases"` para ver el modo print.

## Fuente primaria

> **[How Pi Works](https://docs.pi.dev/latest/how-pi-works)** — 49 líneas, léelo entero. Explica el bucle de agente, el árbol de sesión, el armado del contexto y las interfaces. Es el modelo mental que usan todas las lecciones siguientes.

---

# Lección 2 — Lo que pierdes

Las funciones de Claude sin equivalente directo en pi: qué eran, por qué faltan en pi y qué opción real tienes. La regla de oro: en pi casi todo hueco se tapa con una extensión o un paquete.

El README de pi es transparente: *“skips features like sub-agents and plan mode.”* Esta lección recorre los huecos reales. Legenda para esta página: `hueco` tapa con extensión/paquete · `cambia de paradigma` hay otra manera.

## Huecos por diseño (sin equivalente)

| Función Claude | Estado en pi | Qué hacer |
| --- | --- | --- |
| **Advisor** | `hueco` No existe. | Elije tú modelo y thinking por sesión (`/model`, `/thinking`) o usa un **virtual model** que rutee por tarea. |
| **Insights / Recap** (dashboard web) | `hueco` Sin dashboard. | `/session` da opción mensajes/tokens/coste; una extensión puede volcar estadísticas a donde quieras. |
| **Powerup** (agendar «mira esto luego») | `hueco` No. | cron + `pi -p`/RPC, o una extensión con temporizador (`examples/extensions/file-trigger.ts` es la dirección). |
| **btw** (aviso asíncrono) | `hueco` No hay push. | Extensión que notifica al terminar (`examples/extensions/notify.ts`, OSC/native). Sin canal tipo móvil. |
| **Memoria automática** (`MEMORY.md`) | `hueco` No hay fichero que se autoactualice. | Contexto con `AGENTS.md`/`CLAUDE.md`/`SYSTEM.md`; si quieres memoria «viva», una extensión con `pi.appendEntry()` guarda estado persistente. |
| **LSP** | `hueco` Ni Claude ni pi lo traen en el harness estándar. | Solo si lo usabas vía MCP/plugin: reprodúcelo como extensión o servidor MCP. |
| **Artefactos HTML** (web interactiva) | `hueco` No renderiza artefactos en web. | `/export` (HTML de la sesión) y `/share` (viewer Radius o gist) sirven para compartir, no para el play-mode de Claude. |
| **Marketplace** centralizado | `distinto` No hay marketplace; sí **galería** `pi.dev/packages` + `pi install npm:…`/`git:…`. | Busca en la galería (`pip` keyword) o en GitHub; pi.dev/packages es más joven que el ecosistema de Claude. |
| **Permisos por tool** (allow/deny prompt) | `cambia` pi **no pregunta antes de cada tool call**. | Seguridad por **trust** + aislamiento real (contenedor/VM) + **gates de extensión**: ve el deep-dive abajo. |

## Los tres «grandes» que más te van a doler

### 1 · Sin subagentes (`list-agents`) ni `MEMORY.md` por subagente

pi ejecuta **una sesión** por proceso; no hay Jobs ni tarea en paralelo gestionada por pi. Memoria por subagente, innegociable como tal.

- **Alternativa A — la filosofía pi:** en vez de subprocesos, usa el **árbol de sesión**: una sesión, ramas por línea de trabajo, resúmenes de rama. Menos paralelismo, más coherencia.
- **Alternativa B — código:** ejemplo oficial `examples/extensions/subagent/` (spawnea agentes desde una tool) y `PI_CODEMODE_MAX_WORKERS` para trabajadores; **SDK/RPC** con varias sesiones en paralelo si vas en serio.

### 2 · Sin plan mode

No hay modo «lee y propón sin tocar». La salida oficial es literal: *“Ask Pi to build what you want”*. Hay un ejemplo completo `examples/extensions/plan-mode/` que implementa plan mode con `registerCommand` + `registerShortcut` + `registerFlag` + `setActiveTools` (desactiva tools de escritura). Puedes copiarlo, instalarlo como paquete, o pedirle a pi que te lo escriba.

### 3 · Sin permisos por herramienta — modelo de seguridad distinto

Claude te frena en cada tool call; pi asume que **tú decides el límite antes de arrancar**. Las tres capas:

1. **Project trust**: no carga config/recursos de un proyecto sin tu OK (`/trust`, `--approve`).
2. **Riesgo de sistema**: pi corre con tus permisos de SO; para trabajo no confiable, **contenedor/VM/sandbox** (docs/containerization.md). Es la barrera real.
3. **Gates de extensión**: una extensión escucha `tool_call` y bloquea/convierte a `ctx.ui.confirm(...)` (`examples/extensions/permission-gate.ts`, `protected-paths.ts`, `confirm-destructive.ts`). Puedes reconstruir tu «claude-permite/deniega» exacto.

> Conclusión honesta: es cuestión de **confianza de configuración + barrera externa** en vez de aprobación por click. Más rápido cuando confías, más fino si no: pártelo con una gate.

## Un hueco que no es hueco: rewind

`/rewind` no existe, pero la arquitectura de sesión-árbol lo reemplaza con **ventaja**: `/tree` navega ramas, `/fork`/`/clone` materializan alternativas, y los **labels** (bookmarks) marcan checkpoints. No hay «deshacer unidireccional»; hay historia ramificada. Pertenece a la lección 3 como ganancia.

> **Regla mental:** hueco ≠ imposible. En pi, un hueco son 10–80 líneas de TypeScript en `~/.pi/agent/extensions/` o un `pi install`. Lo que sí pierdes de verdad es el *primer y segundo* de madurez de esas funciones… y el ecosistema comercial que las acompaña.

## Práctica · distingue hueco de «otra manera»

> **Desafío (10 min):** abre el ejemplo `examples/extensions/plan-mode/` en el repo de pi y léelo 5 minutos. Identifica qué events usa (`tool_call`, `turn_end`…) y cómo desactiva `edit`/`write`. Ese es tu modelo para casi cualquier «feature que le falta a pi».

## Fuente primaria

> **README de pi** — la sección que declara qué se omite, y los ejemplos **[examples/extensions](https://github.com/earendil-works/pi/tree/v1.11.0/packages/coding-agent/examples/extensions)** (subagent, plan-mode, permission-gate, notify). Cierra esta lección: ver el código es *la* manera de medir el tamaño real de cada hueco.

---

# Lección 3 — Lo que ganas

El contra-ataque sólido: dónde pi es más profundo, más abierto y más automatizable que Claude. Aquí es donde la adopción deja de ser una renuncia y se vuelve una ganancia estructural.

## 1 · Extensiones: el plug-in más profundo que hay

Los **hooks** de Claude te dan categorías discretas por shell-out (JSON stdin/stdout). Las **extensiones** de pi corren **dentro del proceso**, en TypeScript, con el API entero ([extensions.md](https://docs.pi.dev/latest/extensions)). Puedes en una extensión:

- `pi.registerTool()` / `registerCommand()` / `registerShortcut()` / `registerFlag()`.
- `pi.registerProvider()` (añade/cambia proveedores y modelos) y `registerMcpServer()`.
- Escuchar **eventos**: `tool_call` (bloquear/mutar), `session_before_compact` (compacción custom), `turn_end`/`agent_settled` (post-procesar), `input` (transformar prompts), `message_end`, `model_select`…
- Interactuar con el humano: `ctx.ui.select()`, `confirm()`, `input()`, `editor()`, e incluso **UI propia** con `ctx.ui.custom()` y componentes.
- Render: transformers de Markdown, renderers de mensajes/entradas, footer/status/widgets custom.

Un ejemplo de referencia: `permission-gate.ts` (bloquear `rm -rf`), `git-checkpoint.ts` (stash cada turno), `custom-compaction.ts`. Lo que en Claude es «no hay hook para eso» en pi es otro handler de evento.

> Carga inmediata: ponlas en `~/.pi/agent/extensions/` (global) o `.pi/extensions/` (proyecto) y recarga con `/reload` sin salir.

## 2 · Paquetes + galería (≈ tu marketplace)

`pi install npm:@scope/x`, `git:github.com/…` o `./local`; `pi list`, `pi remove`, `pi update --extensions`. Un paquete agrupa extensiones/skills/templates/temas y puede tener dependencias y changelog. La [galería pi.dev/packages](https://pi.dev/packages) (keyword `pi-package`) es el análogo joven del marketplace. Distribuye los tuyos por npm/git.

## 3 · Automatización headless y codemode

- **cinco interfaces**: `pi -p` (texto final), `--mode json` (eventos JSONL), `--mode rpc` (bidireccional), SDK (embebido). Claude no te expone un API de eventos tan completo ([cli-integration.md](https://docs.pi.dev/latest/cli-integration)).
- **codemode**: scripts JS en sandbox QuickJS (**sin** `process`, `require`, `fs`, `fetch` ni timers) que llaman a las tools (`tools.*`) en paralelo y filtran antes de que el modelo vea el resultado; las APIs se descubren con `api()`. Además **modelos no-LLM** (`models.classify()`, `generateImages()`), que se declaran en `models.json` con `"type": "classifier"` o `"type": "image"`.
- **Ambiente del sesión para scripts**: las tools `bash` inyectan `PI_SESSION_ID`, `PI_SESSION_FILE`, `PI_PROVIDER`, `PI_MODEL`…

## 4 · Providers multi y OpenRouter nativo

40+ proveedores con `/login` o API key (`ANTHROPIC_API_KEY`, `OPENROUTER_API_KEY`, Gemini, Groq, llama.cpp local…), **virtual models** que rutean por tarea, y un `models.json` para endpoints compatibles. Si usas OpenRouter, `openRouterRouting` controla el routing por proveedor aguas arriba. Cambiar de proveedor no cambia sesión, recursos ni ficheros.

## 5 · Sesión-árbol, /share y export (rewind mejorado)

El árbol de sesión es la mayor diferencia de paradigma: `/tree` navega ramas (con **labels** como bookmarks y resúmenes de la rama que dejas), `/fork`/`/clone` copian historial a un fichero nuevo. Compartes con `/share` (viewer Radius o gist privado) o `/export` HTML/JSONL. La rama abandonada no se pierde: se resume.

## 6 · El resto del lote

- **Prompt templates**: un `.md` crea un comando `/revisar` con argumentos `$1`, `${@:-…}`.
- **Themes**: paleta JSON por rol de color, también en las exportaciones HTML.
- **Cache warming**: mantiene el prompt cache caliente hasta 30 min ocioso cuando compensa (`cacheWarming`).
- **MCP con exposures**: cada servidor en `codemode`/`deferred`/`direct`/`hidden`, OAuth, `pi mcp add/list/login` desde shell, y migración copiando tu `mcpServers` de Claude Code. Un servidor que aún conecta no bloquea el arranque: aparece como namespace en `connecting` y solo esperan las llamadas que lo usan.
- **Usage**: footer con tokens/coste en vivo + `/session` con el detalle de la sesión.
- **Contexto inspeccionable**: `ctx.getContextUsage()` y el terreno de los event files para extensiones.

## Práctica · la extensión que demuestra el poder

> **Desafío (15 min):** escribe una extensión mínima `gate.ts`: en `tool_call`, si `bash` contiene `rm -rf`, devuelve `{ block: true, reason: "bloqueado" }`. Pruébala con `pi -e ./gate.ts`. Es el mismo esqueleto de algún gate que ya quieras.

## Fuente primaria

> **[Extensions](https://docs.pi.dev/latest/extensions)** y **[CLI Integration](https://docs.pi.dev/latest/cli-integration)**. La primera es larga (páginas de eventos), léela en dos sentadas: la sección *Events* y la tabla de ejemplos al final. La segunda te da la decisión interfaz por tarea.

---

# Lección 4 — Resumen

Cierre del curso: la síntesis de qué te pone pi fácil, qué te pone difícil, una regla para decidir cuándo usar qué, y tu checklist de migración.

## Lo que pi te pone fácil

- **Extender lo que no te gusta**: una extensión de 10–80 líneas (`tool_call`, `session_before_compact`, `turn_end`) tapa la mayoría de diferencias; hot-reload con `/reload`.
- **Automatizar de verdad**: `pi -p` / `--mode json` / `--mode rpc` / SDK — progreso estructurado para CI, cron, pipelines (Claude no te da eventos tan completos).
- **Ser agnóstico de modelo**: 40+ providers, OpenRouter nativo, `/model` al vuelo sin tocar nada.
- **Reordenar la historia**: sesión-árbol (`/tree`/`/fork`/`/clone` + labels) — el “rewind” ramificado de la lección 3.
- **Trabajar a la velocidad de la TUI**: footer de usage en vivo, `Ctrl+L`/`Ctrl+P`/`@`, editor external, MCP integrado con exposures y OAuth.
- **Portar skills tal cual**: misma spec Agent Skills; `~/.agents/skills` se lee directo.
- **Enclausurar el riesgo**: trust por proyecto + contenedor + gates = una política de seguridad explícita.

## Lo que pi te pone difícil

- **Hacer lo que ya hacía Claude**: subagentes, plan mode, advisor y las funciones “de asistencia” no vienen; hay que montarlas (existen ejemplos) y son tuyas para mantener.
- **Memoria y asistencia proactiva**: sin MEMORY.md automático, sin btw, sin powerup: no te avisa en segundo plano.
- **Rendición de cuentas centralizada**: sin dashboard ni insights/recap tipo Claude; `/session` es por sesión.
- **Ecosistema joven**: galería y comunidad que maduran; menos marketplace, menos “just works” que Claude.
- **Permisos “por click”**: sin aprobación tool a tool; exige una decisión de confianza/aislamiento antes.
- **TypeScript como precio de la potencia**: lo fino se escribe (o se pide a pi) en extensiones TS; los hooks JSON de Claude eran agnósticos de lenguaje.

## Regla de decisión rápida

| Tarea | Elige | Por qué |
| --- | --- | --- |
| Automatización, CI, pipelines, integración | **pi** | Modos headless + SDK + codemode + script env vars. |
| Trabajo multi-fuente no asistido | **pi** | Sesión-árbol, multi-provider, compacción, MCP. |
| Sesión lineal con plan/subagentes ladera lista | **Claude** (o monta el ejemplo) | Plan mode y subagentes solo si no quieres construirlos. |
| Necesitas artefactos web / panel de uso global | **Claude** | Ese ecosistema web no lo hereda pi. |
| Aprobar cada acción a mano | **Claude** o **pi + gate** | Reproduce la confirmación con una extensión si la quieres. |
| Quieres poner a punto *tu* agente | **pi** | Toda la superficie es tuya para componer. |

## Checklist de migración

1. `pi` en un repo real; revisa project trust (`/trust`).
2. Confirma que `CLAUDE.md` y las skills se cargan (header de arranque, `/skill:…`).
3. Copia tu `mcpServers` de Claude a `~/.pi/agent/mcp.json`; valida con `pi mcp list`.
4. Decide el provider (`/login`) — p. ej. OpenRouter.
5. Revisa `settings.json` (modelo por defecto, thinking, compaction, cacheWarming).
6. Prioriza los huecos que te duelen y tápalo con la extensión de ejemplo.
7. Enruta un flujo real a `--mode json`/`-p`.

## Repaso interleaved (mezcla de las cuatro lecciones)

> **Desafío final (15 min):** con la matriz (referencia) delante, escribe en 5 líneas tu propia decisión «pi vs Claude» para una semana de trabajo típica: qué tareas mandas a pi y por qué. Ese mini-plan es el activo real de salida del curso.

## Fuente primaria

> **[Documentación de pi (índice)](https://docs.pi.dev/latest)** — ya no necesitas solo una página: aquí está todo el cimiento (sessions, compaction, security, models) para cuando la práctica exija profundidad. Y la matriz de esta wiki como chuleta.

## Siguiente tanda (propuesta)

- Profundizar el API de extensiones (estado, UI custom, eventos de sesión).
- Compaction a medida (resúmenes custom con tu modelo).
- Multi-sesión y orquestación con SDK/RPC.
- Empaquetar y publicar tu propia extensión en la galería.

Cuando quieras, anota en tus propias notas la decisión o el «aha» que saques de tu uso real: el curso se vuelve útil cuando lo contrastas con trabajo de verdad.

---

# Lección 5 — Tu primer gate

Objetivo de hoy, uno solo: recuperar la confirmación «¿seguro?» de Claude Code escribiendo **tú** una extensión de 20 líneas, y verla funcionar en tu propio repo. Es el primer entregable del curso.

Las cuatro lecciones anteriores te dieron el mapa. Esta es la primera que se aprueba **con las manos**. Y no es un ejercicio de juguete: el hueco que más te dolía en la lección 2 — «pi no te pregunta antes de actuar» — se tapa exactamente con esto.

## Lo único que necesitas saber

Una extensión es un módulo TypeScript que pi carga **dentro de su propio proceso** y que se suscribe a eventos del ciclo de vida ([docs/extensions.md](https://docs.pi.dev/latest/extensions)). Para un gate bastan tres piezas:

| Pieza | Qué hace |
| --- | --- |
| `export default function (pi)` | El punto de entrada. Pi lo llama al cargar el archivo. |
| `pi.on("tool_call", …)` | Se dispara **antes** de ejecutar cualquier herramienta. Devolver `{ block: true, reason }` la cancela; no devolver nada la deja pasar. |
| `ctx.ui` / `ctx.hasUI` | Preguntar al humano… o saber que no hay humano delante. |

Eso es todo el conocimiento nuevo. El resto de la API (registrar tools, comandos, UI propia, compacción) lo verás cuando lo necesites: está comprimido en la chuleta de extensiones.

> **Regla de oro del gate:** un gate **calla** salvo cuando le importa. Si tu extensión comenta cada llamada, la vas a desactivar en dos días. Dos `return` tempranos —«no es bash», «no coincide con ningún patrón»— y solo después la decisión.

## Ronda 1 · El espía (5 min)

Primero comprueba que sabes cargar una extensión. Crea `.pi/extensions/gate.ts` en **el repo** donde estés trabajando y escribe esto a mano —teclearlo es parte del ejercicio, no lo pegues—:

```ts
import { type ExtensionAPI } from "@earendil-works/pi-coding-agent";

export default function (pi: ExtensionAPI) {
  pi.on("tool_call", (event, ctx) => {
    ctx.ui.notify(`→ ${event.toolName}`, "info");
  });
}
```

Ahora ábrelo en caliente:

```bash
mkdir -p .pi/extensions     # si aún no existe
pi                          # arranca pi en la raíz de ese repo
```

Al arrancar, pi te pedirá **confiar en el proyecto**: sin ese «sí», `.pi/extensions` no se carga (el `.pi/` de un repo es código arbitrario; ver [security.md](https://docs.pi.dev/latest/security)). Después pídele algo trivial: *«lee el README del repo y dime en una línea de qué va»*. Deberías ver un aviso `→ read` cada vez que el agente toca una herramienta.

> **Victoria de la ronda 1:** acabas de inyectar código en el bucle del agente y recargarlo sin reiniciar. Eso es lo que Claude llamaba «hooks», pero en proceso y con tipos.

## Ronda 2 · El gate (10 min)

Ahora el espía se convierte en portero. Reescribe el archivo así:

```ts
import { isToolCallEventType, type ExtensionAPI } from "@earendil-works/pi-coding-agent";

const PELIGRO = [
  /\brm\s+-[a-z]*[rf]/i,
  /\bsudo\b/i,
  /git\s+push\b.*--force/i,
  /\bchmod\b.*777/i,
];

export default function (pi: ExtensionAPI) {
  pi.on("tool_call", async (event, ctx) => {
    if (!isToolCallEventType("bash", event)) return;        // no es bash: no opinamos
    const cmd = event.input.command;
    if (!PELIGRO.some((re) => re.test(cmd))) return;        // no es peligroso: no opinamos

    if (!ctx.hasUI) {                                       // sin humano: cerrar, no abrir
      return { block: true, reason: "Comando peligroso en modo sin UI" };
    }

    const ok = await ctx.ui.confirm("Comando peligroso", cmd);
    if (!ok) return { block: true, reason: "Bloqueado por el usuario" };
  });
}
```

Tres detalles que son *la lección*:

- `event.input` es el argumento real de la herramienta (y es mutable: podrías reescribir el comando antes de que se ejecute).
- `reason` no es decoración: se le devuelve al modelo, que se entera de que le has dicho que no y puede proponer otra cosa.
- `!ctx.hasUI` → bloquear. Si te lo saltas, tu gate es **fail-open**: en `pi -p` el `confirm` no puede preguntar y el comando peligroso pasa. En los [modos sin UI](https://docs.pi.dev/latest/extensions#mode-behavior) (`-p`, `--mode json`) `hasUI` es `false`.

> **Comprobado contra 1.11.0:** las tools que llama un script de **codemode** también pasan por `tool_call`, con el id de la llamada al script en `parentToolCallId`; tu gate las ve igual que las llamadas directas del modelo ([docs/mcp.md](https://docs.pi.dev/latest/mcp), [docs/extensions.md](https://docs.pi.dev/latest/extensions)). El contrato de este gate no cambió al pasar a 1.11.0.

Guarda y recarga dentro de la sesión con `/reload` (solo recarga extensiones auto-descubiertas; `pi -e ./ruta.ts` es para pruebas rápidas y no se recarga).

## Laboratorio: caza el falso positivo

El error clásico no es olvidar `block`: es escribir un patrón demasiado ancho y bloquear trabajo legítimo. Prueba tus patrones aquí antes de sufrirlo en una sesión real. Cambia las líneas del cuadro, prueba los comandos de ejemplo y mira el veredicto:

Los casos trampa son `npm run firmware` y `sudoku --help`: contienen «rm» y «sudo» como subcadena. Con `\b` (límite de palabra) pasan; con un `/rm/` ingenuo, tu gate te bloquea un build. Ajusta, rompe, vuelve a probar: ese ciclo es la práctica.

## Prueba de fuego

Con el gate cargado y `/reload` hecho, comprueba los tres comportamientos. Marca cada casilla solo cuando lo hayas **visto**:

## Trampas conocidas

| Síntoma | Causa | Arreglo |
| --- | --- | --- |
| Editas el archivo y «no pasa nada» | La versión en memoria es la vieja | `/reload` (y no se puede recargar mientras el agente trabaja) |
| En `-p` el comando peligroso se ejecuta | Gate fail-open: no comprobaste `ctx.hasUI` | Sin UI, `block` por defecto |
| Bloquea builds normales | Patrón sin límites de palabra (`/rm/`) | `\brm\s+…`, y prueba en el laboratorio |
| El agente se queda raro tras un error tuyo | Un handler que lanza bloquea la tool (fail-safe), no se ignora | Mira el log; el error no es silencioso |

## Comprueba que lo tienes

## Fuente primaria

> **[docs/extensions.md](https://docs.pi.dev/latest/extensions)** — lee solo dos secciones hoy: *Quick Start* y *Tool Events → tool_call*. Cuando quieras el original en lugar de tu versión: ``[examples/extensions/permission-gate.ts](https://github.com/earendil-works/pi/blob/v1.11.0/packages/coding-agent/examples/extensions/permission-gate.ts) (usa `ctx.ui.select` con Sí/No) y ``[protected-paths.ts](https://github.com/earendil-works/pi/blob/v1.11.0/packages/coding-agent/examples/extensions/protected-paths.ts) (bloquea `write`/`edit` a `.env`, `.git/`, `node_modules/`).

## Qué has ganado y qué viene

- **Ganado:** la confirmación de Claude Code, pero tuya y portable — funciona igual en CI, en RPC y en cualquier repo. Y el patrón mental (evento → decisión → `block`) sirve para todos los demás huecos.
- **Siguiente ronda natural:** el mismo gate sobre `write`/`edit` (`.env`, `node_modules/`…), o el salto a `pi -p` / `--mode json` para automatizar un flujo real.

---

# Apéndice A — Matriz pi ↔ Claude Code

La esencia de las cuatro lecciones en una tabla: qué se conserva, qué se pierde y qué se gana. Vuelve aquí como chuleta de bolsillo. Fuente: docs oficiales de pi (redactada con 1.6.0; la práctica se verifica contra 1.11.0) y de Claude Code.

Leyenda: `igual` se conserva · `distinto` cambia de forma · `no hay` no existe en pi.

## Agente: extensibilidad y configuración

| Claude Code | pi | Estado |
| --- | --- | --- |
| **Skills** (spec Agent Skills) | Misma spec ([agentskills.io](https://agentskills.io/specification)); lee `~/.agents/skills`, `.agents/skills`, `~/.pi/agent/skills`, `.pi/skills`; `/skill:nombre` | `igual` |
| **Plugins** | **Extensiones** TypeScript en proceso: `registerTool`, `registerCommand`, `registerProvider`, `registerMcpServer`, eventos, TUI propia | `distinto` |
| **Marketplaces** | Sin marketplace; **paquetes** por npm/git/local (`pi install`) + galería [pi.dev/packages](https://pi.dev/packages) | `distinto` |
| **MCP** | Sí: `mcp.json` (global y proyecto), OAuth, `pi mcp add/list/login`, exposures (codemode/deferred/direct), migración desde Claude Code | `igual` |
| **Hooks** (shell out) | Eventos de extensión in-process (`tool_call`, `session_before_compact`, …) — más poder pero TypeScript y con `/reload` | `distinto` |
| **LSP** | No va integrado en el harness (tampoco en pi); se cubre con extensión/MCP si lo necesitas | `no hay` |
| **Settings** | `~/.pi/agent/settings.json` + `.pi/settings.json` (proyecto, tras trust) + `/settings`; keybindings, mcp.json, models.json, SYSTEM.md, APPEND_SYSTEM.md | `igual` |

## Ejecución no asistida

| Claude Code | pi | Estado |
| --- | --- | --- |
| **Auto-compact** | Sí: umbral (`compaction.reserveTokens` 16384, `keepRecentTokens` 20000), overflow, manual `/compact [instrucciones]`; configurable por modelo | `igual` |
| **Permisos** (prompts allow/deny) | No pregunta por herramienta: project trust + aislamiento (contenedor) + gates de extensión (`tool_call` + `ctx.ui.confirm`) | `no hay` |
| **Memoria** (`MEMORY.md` automático) | Sin memoria automática; contexto por `AGENTS.md`/`CLAUDE.md`/`SYSTEM.md` + estado persistente por extensión (`appendEntry`) | `no hay` |
| **Subagentes / `list-agents`** | No built-in; ejemplo de extensión `subagent/`; sin MEMORY.md por subagente | `no hay` |
| **Plan mode** | No built-in; ejemplo de extensión `plan-mode/` (instalable o copiable) | `no hay` |
| **Advisor** | No existe; el equivalente más cercano es elegir modelo/thinking por sesión o virtual models | `no hay` |
| **Background / Tasks** | Sin daemon ni scheduler; automatización por `--print`, `--mode json`, `--mode rpc` y SDK (cron/CI) | `distinto` |

## Valor con humano

| Claude Code | pi | Estado |
| --- | --- | --- |
| **Artefactos HTML** (web) | No; sí exportación `/export` (HTML/JSONL) y `/share` (viewer Radius o gist) de la sesión | `no hay` |
| **Context inspection** (`/context`) | Footer con uso de contexto en vivo, `/session`, `/tree`, y `ctx.getContextUsage()` en extensión | `igual` |
| **Rewind** | No hay rewind; lo cubren `/tree` (navegar ramas) + `/fork`/`/clone` — árbol de sesión real | `distinto` |
| **Usage** (`/usage`) | Footer (tokens y coste acumulado) + `/session` (mensajes, tokens, coste) por sesión; sin resumen diario global | `distinto` |
| **btw** (aviso asíncrono) | No hay push; una extensión puede notificar por terminal al terminar (`notify.ts`, OSC) | `no hay` |
| **Insights / Recap** (dashboard web) | No hay dashboard; `/session` da las estadísticas de la sesión | `no hay` |
| **Powerup** (agendar tareas) | No; equivale a cron + `pi --print`/RPC, o una extensión con temporizador | `no hay` |

## Lo que pi añade (no está en Claude)

| Capacidad | Qué es |
| --- | --- |
| **Modos headless** | `pi -p`, `--mode json`, `--mode rpc`, SDK TS in-process: la misma sesión en 5 interfaces (`cli-integration.md`) |
| **Codemode** | Scripts JS en sandbox QuickJS que llaman a las tools (`tools.*`) y a modelos no-LLM (clasificadores, imagen) |
| **Árbol de sesión** | Sesión = JSONL con entradas en árbol; `/tree` navega ramas, labels, resúmenes de rama; `/fork`/`/clone` |
| **Providers multi** | 40+ nativos (OpenRouter, Gemini, Groq, llama.cpp, Radius…), virtual models, `registerProvider` |
| **Prompt templates** | Ficheros Markdown que crean comandos `/nombre` con argumentos `$1`, `${@:-default}` |
| **Themes** | Tema JSON por rol de color; también aplicado a las exportaciones HTML |
| **Trust model** | Project trust decidido por `project_trust` (extensión), `trust.json`, `--approve`/`--no-approve` |
| **Cache warming** | Mantiene el prompt cache caliente hasta 30 min idle cuando compensa (`cacheWarming`) |
| **Hot reload** | `/reload` recarga extensiones, skills, templates, temas y context files sin salir |

## Mini-glosario Claude → pi

| Claude | pi |
| --- | --- |
| `CLAUDE.md` | `AGENTS.md` / `CLAUDE.md` / `AGENTS.override.md` (pi también lee `CLAUDE.md`) |
| `MEMORY.md` automático | — (context files + estado de extensión vía `appendEntry`) |
| plugins | extensiones (`~/.pi/agent/extensions`, `.pi/extensions`) |
| marketplace | galería `pi.dev/packages` + `pi install npm:…`/`git:…` |
| hooks | eventos de extensión (`pi.on("tool_call", …)`, etc.) |
| skills | skills (misma spec; `/skill:nombre`) |
| `/rewind`, checkpoints | `/tree`, `/fork`, `/clone`, labels |
| /context | footer + `/session` + `ctx.getContextUsage()` |
| /usage | footer + `/session` |
| tasks / background | `pi -p`, `--mode json`/`rpc`, SDK, cron/CI |
| plan mode | extensión de ejemplo `plan-mode/` |
| subagentes + MEMORY.md | extensión de ejemplo `subagent/`; sin memoria por subagente |
| artefactos HTML | `/export` (HTML/JSONL), `/share` (viewer) |

Documentos fuente de pi: [how-pi-works](https://docs.pi.dev/latest/how-pi-works) · [sessions](https://docs.pi.dev/latest/sessions) · [extensions](https://docs.pi.dev/latest/extensions) · [cli](https://docs.pi.dev/latest/cli) · [security](https://docs.pi.dev/latest/security) · [compaction](https://docs.pi.dev/latest/compaction).

← Lección 1 · Lección 5 · Tu primer gate · Chuleta · Extensiones

---

# Apéndice B — Extensiones de pi

Anatomía, eventos, contrato de `tool_call`, modos y tres recetas. Verificado contra los docs de pi 1.11.0 ([docs/extensions.md](https://docs.pi.dev/latest/extensions)). Vuelve aquí en cada práctica.

## Anatomía

```ts
import { isToolCallEventType, type ExtensionAPI } from "@earendil-works/pi-coding-agent";

export default function (pi: ExtensionAPI) {
  pi.on("tool_call", async (event, ctx) => { /* … */ });
}
```

- Una extensión corre **dentro** del proceso de pi, con tus permisos: solo fuentes de confianza.
- Errores: se registran y el agente sigue… salvo en `tool_call`, donde un error **bloquea** la tool (fail-safe).
- Fábrica async válida: `export default async function (pi) {}` para trabajo de arranque.

## API que usarás más tarde

| Llamada | Para |
| --- | --- |
| `pi.registerTool()` | Herramienta nueva para el LLM (con schema TypeBox y `renderResult`) |
| `pi.registerCommand()` | Comando `/mío` con handler |
| `pi.appendEntry()` | Estado propio que sobrevive a reinicios y respeta el árbol de sesión |
| `pi.appendUsage()` | Coste/tokens de trabajo externo (p. ej. un subagente) en footer y `/session` — nuevo en 1.8.0 |
| `pi.sendUserMessage()` / `pi.sendMessage()` | Inyectar turnos del usuario o mensajes propios |
| `ctx.compact()`, `ctx.fork()`, `ctx.navigateTree()` | Control programático de la sesión desde un comando |

## Dónde ponerla y cómo recargarla

| Ubicación | Alcance |
| --- | --- |
| `~/.pi/agent/extensions/*.ts` · `*/index.ts` · `*/package.json` con `pi.extensions` | Global, todos los proyectos |
| `.pi/extensions/…` (mismas formas) | Proyecto, **solo tras confiar** en el proyecto |
| `settings.json` → rutas extra | Lo que declares |

- Descubrimiento a un nivel de profundidad; los paquetes grandes declaran entradas en `package.json`.
- `/reload` recarga en caliente lo **auto-descubierto**; no se puede recargar mientras el agente trabaja.
- `pi -e ./ruta.ts` (o `--extension`) para probar sin instalar; `-ne` desactiva todo lo descubierto.
- `pi --help` muestra también los flags que registran tus extensiones.

## Eventos que importan (mapa mínimo)

| Evento | Cuándo | Puede |
| --- | --- | --- |
| `tool_call` | Antes de ejecutar una herramienta | **Bloquear**, mutar `event.input` |
| `tool_result` | Tras ejecutarla, antes de devolverla | Parchear el resultado (middleware) |
| `user_bash` | Comandos `!` / `!!` del humano | Interceptar y sustituir el backend |
| `input` | Texto del usuario, antes de skills/templates | Transformar o manejar sin LLM |
| `session_start` / `session_shutdown` | Arranque, reload, new, resume, fork | Cargar estado, avisar, limpiar |
| `session_before_compact` | Antes de compactar | Resumen propio (o vetar) |
| `turn_end` / `agent_end` / `agent_settled` | Fin de turno / de agente / de todo | Métricas, checkpoints, avisos |
| `project_trust` | Antes de cargar recursos del proyecto | Decidir confianza (o dejar decidir) |
| `model_select`, `thinking_level_select` | Cambio de modelo/nivel | Reaccionar, registrar |

El ciclo completo (con diagrama y orden de handlers) está en [Lifecycle Overview](https://docs.pi.dev/latest/extensions#lifecycle-overview). Los handlers corren en orden de carga y registro; un bloqueo corta la ejecución normal (nadie lo «des-bloquea» después). La doc lo dice explícito: *gate handlers should fail closed when their safety decision cannot be made*.

## Contrato de `tool_call`

```ts
pi.on("tool_call", async (event, ctx) => {
  // event.toolName · event.toolCallId · event.input (mutable)
  if (isToolCallEventType("bash", event)) { /* event.input.command tipado */ }

  event.input.command = `source ~/.profile\n${event.input.command}`;  // parchear
  return { block: true, reason: "…", terminate: true };               // o undefined = pasar
});
```

- Devolver `undefined` (nada) = **no opino** → se ejecuta.
- `reason` llega al modelo: úsalo para que pueda corregir el rumbo.
- `terminate: true` corta el agente antes, pero solo si **todas** las llamadas del lote terminan así.
- Las mutaciones de `event.input` son reales y no se re-validan; los handlers posteriores las ven.
- En paralelo, las llamadas hermanas se preflightan en secuencia pero `ctx.sessionManager` puede no ver sus resultados.

## Hablar con el humano: `ctx.ui`

| Necesitas | Usa |
| --- | --- |
| Preguntar sí/no (bloqueante) | `await ctx.ui.confirm(título, mensaje)` → boolean |
| Elegir de una lista | `await ctx.ui.select(título, opciones)` |
| Texto libre / multilínea | `ctx.ui.input()` / `ctx.ui.editor()` |
| Aviso no bloqueante | `ctx.ui.notify(msg, "info" \| "warning" \| "error")` |
| Estado persistente / widget / cabecera | `setStatus`, `setWidget`, factorías de componente |
| Pantalla propia | `ctx.ui.custom()` (solo `ctx.mode === "tui"`) |

## Modos: cuándo hay humano

| Modo | `ctx.mode` | `ctx.hasUI` | Nota |
| --- | --- | --- | --- |
| Interactiva | `"tui"` | true | Todo disponible |
| `--mode rpc` | `"rpc"` | true | Diálogos por protocolo JSON; `custom()` no |
| `--mode json` | `"json"` | false | UI = no-op |
| `-p` | `"print"` | false | Las extensiones corren, no pueden preguntar |

**Regla:** si tu extensión decide algo con un diálogo, añade la rama `!ctx.hasUI` y elige el lado seguro. Si no, es fail-open en CI.

## Tres recetas

### 1 · Gate de bash (confirmar lo peligroso)

```ts
const PELIGRO = [/\brm\s+-[a-z]*[rf]/i, /\bsudo\b/i, /git\s+push\b.*--force/i];

pi.on("tool_call", async (event, ctx) => {
  if (!isToolCallEventType("bash", event)) return;
  if (!PELIGRO.some((re) => re.test(event.input.command))) return;
  if (!ctx.hasUI) return { block: true, reason: "Peligroso sin UI" };
  if (!(await ctx.ui.confirm("Comando peligroso", event.input.command)))
    return { block: true, reason: "Bloqueado por el usuario" };
});
```

### 2 · Paths protegidos (write / edit)

```ts
const PROTEGIDOS = [".env", ".git/", "node_modules/"];

pi.on("tool_call", (event, ctx) => {
  if (event.toolName !== "write" && event.toolName !== "edit") return;
  const path = event.input.path as string;
  if (!PROTEGIDOS.some((p) => path.includes(p))) return;
  return { block: true, reason: `Path "${path}" protegido` };
});
```

### 3 · Auditoría (registrar cada llamada)

```ts
import { appendFileSync } from "node:fs";

pi.on("tool_call", (event) => {
  appendFileSync("/tmp/pi-audit.log",
    `${new Date().toISOString()}\t${event.toolName}\t${JSON.stringify(event.input)}\n`);
});
```

Devuelve `undefined` siempre: auditar no debe bloquear. Para cerrar recursos vivos (timers, sockets) escucha `session_shutdown`.

## Depurar

- `ctx.ui.notify()` para ver pasar eventos; `console.log` va al log del proceso, no a la TUI.
- ¿No carga? Proyecto sin confiar, archivo fuera de un directorio auto-descubierto, o falta `/reload`.
- ¿Bloquea de más? Prueba patrones en el laboratorio de la lección 5 antes de tocar la sesión.
- ¿Necesitas el original? [examples/extensions/](https://github.com/earendil-works/pi/tree/v1.11.0/packages/coding-agent/examples/extensions) — `permission-gate.ts`, `protected-paths.ts`, `dirty-repo-guard.ts`, `subagent/`, `plan-mode/`.

← Lección 5 · Tu primer gate · Lección 4 · Resumen

---

# Apéndice C — Programa y alcance

## Objetivo

Que una persona que ya trabaja a diario con un agente de código (Claude Code u otro) pueda **adoptar pi-agent sin perder productividad**: saber qué se conserva, qué se pierde, qué se gana, y tener montada al menos una pieza propia.

## Público y prerrequisitos

- Experiencia real con un agente de código en terminal: sesiones, herramientas, ficheros de contexto, permisos.
- Terminal y git a nivel de usuario.
- Node/Bun instalado si se quiere escribir extensiones (la lección 5 lo requiere).
- **No** se enseñan conceptos básicos de agentes (ventana de contexto, tool calling, sesiones): se dan por sabidos.

## Resultados de aprendizaje

Al terminar el curso, la persona:

1. Explica la arquitectura de pi en cinco ideas: sesión-árbol, composición del contexto, recursos, interfaces y configuración en dos capas con *trust*.
2. Distingue, para cada función que usaba en Claude Code, entre **se conserva**, **cambia de forma** y **no existe**, y sabe qué hacer en cada caso.
3. Arranca pi en un repo real y completa una sesión de trabajo sin consultar la documentación.
4. Escribe y recarga una extensión propia que intercepta `tool_call`, decide con `ctx.ui`/`ctx.hasUI` y falla cerrado en contextos sin humano.
5. Elige con criterio entre pi y otro agente para una tarea dada, y justifica la decisión.

## Secuencia

| # | Lección | Tipo | Duración |
|---|---|---|---|
| 1 | Generalidades | Conocimiento + quiz | ~20 min |
| 2 | Lo que pierdes | Conocimiento + quiz | ~20 min |
| 3 | Lo que ganas | Conocimiento + quiz | ~20 min |
| 4 | Resumen | Síntesis + repaso intercalado | ~15 min |
| 5 | Tu primer gate | **Práctica** con feedback | ~20 min |

Total: ~1 h 35 min de trabajo guiado, más la práctica libre.

## Método

- **Conocimiento sin dificultad añadida**: las lecciones 1–4 solo contienen lo necesario para decidir y actuar; la referencia guarda el detalle.
- **Dificultad como herramienta**: la práctica usa recuperación activa (escribir el código a mano, predecir el veredicto de un patrón) en vez de copiar y pegar.
- **Feedback inmediato**: quizzes con corrección al instante y un laboratorio que evalúa patrones regex contra comandos reales antes de tocar una sesión.
- **Espaciado e intercalado**: la lección 4 mezcla las tres anteriores en un repaso; la referencia está pensada para revisitas cortas y frecuentes.

## Evaluación

| Instrumento | Criterio |
|---|---|
| Quizzes (lecciones 1–4) | Acertar sin releer. Un fallo indica qué sección revisar. |
| Práctica (lección 5) | Las cuatro comprobaciones de la «prueba de fuego» observadas en una sesión real: pasa lo inocuo, pregunta lo peligroso, bloquea sin UI y no cae en falsos positivos. |
| Ejercicio de cierre | Escribir en cinco líneas la propia regla «pi vs otro agente» para una semana de trabajo típica. |

## Fuera de alcance

- API completa de extensiones (UI propia, providers, MCP servers programáticos).
- Compacción a medida y orquestación multi-sesión con SDK/RPC.
- Publicación de paquetes en la galería.
- Comparativas con otros agentes e infraestructura (CI, contenedores) más allá de lo que tocan las lecciones.
