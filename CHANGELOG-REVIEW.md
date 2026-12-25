# Revisión del changelog de pi: 1.8.0 → 1.11.0

El curso se contrastó con los docs de pi 1.8.0. Este documento revisa **cada entrada** del
changelog de pi entre 1.8.0 y 1.11.0 que toca una afirmación del curso, y dice si la afirmación
**cambió** (se corrigió el material) o **sigue válida** (con la fuente que lo confirma contra
1.11.0).

Fuentes:

- `CHANGELOG.md` de `@earendil-works/pi-coding-agent` 1.11.0 (secciones 1.9.0, 1.9.1, 1.10.0 y
  1.11.0), instalado en `~/.pi/agent/install/releases/1.11.0/`.
- Los docs oficiales en <https://docs.pi.dev/latest> (tag `v1.11.0` del repositorio
  [earendil-works/pi](https://github.com/earendil-works/pi/releases/tag/v1.11.0)).

Leyenda: **cambiada** = el material se corrigió; **válida** = la afirmación del curso sigue
siendo cierta contra 1.11.0.

## [1.9.0] — 2026-12-09

| Entrada del changelog | Afirmación del curso | Veredicto | Fuente |
|---|---|---|---|
| **Codemode `api()` lookup and a shorter description**: scripts look up namespaces and tools with `api()`, and the tools scripts can call, MCP servers included, are listed in a `codemode` system prompt section | Lección 3 y apéndice B describen codemode como scripts que llaman a las tools | **cambiada**: la lección 3 ahora menciona que las APIs se descubren con `api()` | `docs/codemode.md#find-tools` |
| **Ranked and labelled models**: `/model` shows labels and ranks matches | Lección 1 (`/model`) y lección 3 (providers) | válida | `docs/llama-cpp.md#manage-models` |
| Added: `pi.getAllTools()` reports each tool's `outputSchema` | Apéndice B (API de extensiones) | válida (el curso no lo enumera) | `docs/extensions.md` |
| Added: Codemode scripts can call `api(...)` | Lección 3 / apéndice B | **cambiada** (mismo cambio que la primera fila) | `docs/codemode.md#find-tools` |
| Added: `/model` and `/scoped-models` show a model's `label` and rank | Lección 1 / lección 3 | válida | `docs/llama-cpp.md` |
| Changed: the `codemode` description is about a third as long; the tools scripts can call move to a `codemode` system prompt section; `codemode.inlineBudget` defaults to 0 | Lección 3 / apéndice B | **cambiada** (mismo cambio: se nombra `api()` y la sección `codemode`) | `docs/settings.md#tools` |
| Changed: codemode scripts that write a tool's name in another case or punctuation call the one tool it names | Lección 3 / apéndice B | válida | `docs/codemode.md#call-tools` |
| Changed: `/model` and `/llama` label llama.cpp models and list loaded models first | Lección 3 (providers) | válida | `docs/llama-cpp.md#manage-models` |
| Fixed: codemode's `searchTools(query, { namespace })` ranking | Lección 3 / apéndice B | válida (corrección de comportamiento) | `docs/codemode.md#find-tools` |
| Fixed: an MCP tool with `direct` exposure whose parameter name providers reject is reached from codemode instead | Lección 3 (MCP con exposures) | válida | `docs/mcp.md#control-tool-exposure` |
| Fixed: llama.cpp catalog when configured only through `LLAMA_BASE_URL` | Lección 3 (providers, llama.cpp local) | válida | `CHANGELOG.md` 1.9.0 |
| Fixed: invalid `keybindings.json` warns at startup and after `/reload` | Lección 1 (configuración) | válida | `CHANGELOG.md` 1.9.0 |
| Fixed: `pi update` and project package entries with `autoload: false` | Lección 3 (paquetes) | válida | `CHANGELOG.md` 1.9.0 |
| Fixed: a stdio MCP server's wrapper or helper processes outliving the server | Lección 3 (MCP) | válida | `CHANGELOG.md` 1.9.0 |
| Fixed: the MCP OAuth callback server throwing on a non-URL request target | Lección 3 (MCP OAuth) | válida | `CHANGELOG.md` 1.9.0 |

## [1.9.1] — 2026-12-10

| Entrada del changelog | Afirmación del curso | Veredicto | Fuente |
|---|---|---|---|
| **Shipped Radius memberships**: Radius extends Pi, starting with Inference | Lección 2 (`/share` viewer Radius) y lección 3 (providers) | válida | `docs/providers.md#radius` |
| Changed: the system prompt now names the model it is sent to in a `model` section | Sin afirmación en el curso | — | `CHANGELOG.md` 1.9.1 |
| Changed: Radius now defaults to `deepseek-v4.1-flash`; the `balanced` virtual model was retired | Lección 3 (virtual models) | válida (el curso no nombra `balanced`) | `docs/virtual-models.md` |
| Changed: exported session header counts the same token and cost usage as `/session` | Lección 3 (usage) | válida | `CHANGELOG.md` 1.9.1 |
| Fixed: slow resizes and redraws of long transcripts | Sin afirmación en el curso | — | `CHANGELOG.md` 1.9.1 |
| Fixed: `pi update` on Bun global installs keeps the Bun shebang | Lección 3 (paquetes) | válida | `CHANGELOG.md` 1.9.1 |
| Fixed: pi hanging on exit or `/reload` when a stdio MCP server leaves a process holding output | Lección 3 (MCP) | válida | `CHANGELOG.md` 1.9.1 |
| Fixed: MCP servers started through a wrapper left running on Windows on exit | Lección 3 (MCP) | válida | `CHANGELOG.md` 1.9.1 |

## [1.10.0] — 2026-12-11

| Entrada del changelog | Afirmación del curso | Veredicto | Fuente |
|---|---|---|---|
| **GPT-6.3 Astra** on `openai` and `openai-codex` | Lección 3 (providers multi) | válida | `docs/providers.md` |
| **llama.cpp thinking levels from the chat template** | Lección 1 (`Shift+Tab`, thinking) y lección 3 | válida | `docs/llama-cpp.md#thinking-levels` |
| **Faster rendering of long transcripts** | Sin afirmación en el curso | — | `CHANGELOG.md` 1.10.0 |
| **Breaking**: the `codemode` tool's `reachesTools` returns no tools; scripts wait for tools still coming through pending namespaces; declare them with `pi.registerPendingNamespace()` | Lección 3 (codemode/extensions) y lección 2 (`PI_CODEMODE_MAX_WORKERS`) | válida (el curso no afirma `reachesTools`) | `docs/extensions.md#piregisterpendingnamespacenamespace-ready--pigetpendingnamespaces` |
| Added: `pi.registerPendingNamespace(namespace, ready)` and `pi.getPendingNamespaces()` | Apéndice B (API de extensiones) | válida (el curso no lo enumera) | `docs/extensions.md` |
| Changed: codemode scripts no longer wait for MCP servers they might reach before they start; such a server is a pending namespace, listed as `connecting` in the `codemode` section, and only the calls that name it wait | Lección 3 (MCP y codemode) | **cambiada**: la lección 3 ahora dice que un servidor que aún conecta no bloquea el arranque | `docs/mcp.md`, `docs/codemode.md#find-tools` |
| Changed: the one-time Pi to Radius intro no longer plays on startup | Sin afirmación en el curso | — | `CHANGELOG.md` 1.10.0 |
| Fixed: the system prompt's `model` section naming the previous model after a switch | Sin afirmación en el curso | — | `CHANGELOG.md` 1.10.0 |
| Fixed: llama.cpp thinking levels offering exactly the template's levels | Lección 1 (thinking) | válida | `docs/llama-cpp.md#thinking-levels` |
| Fixed: the cache miss notice blaming a model switch | Sin afirmación en el curso | — | `CHANGELOG.md` 1.10.0 |
| Fixed: the same `AGENTS.md` added twice through a symlink; extension discovery loads a symlinked extension once | Lección 1 (context files, recursos) | válida | `CHANGELOG.md` 1.10.0 |
| Fixed: Qwen Token Plan models turning thinking `off` into `low` | Lección 1 (thinking) | válida | `CHANGELOG.md` 1.10.0 |

## [1.11.0] — 2026-12-21

| Entrada del changelog | Afirmación del curso | Veredicto | Fuente |
|---|---|---|---|
| **Decision and image models in `models.json`**: declare them with `"type": "classifier"` or `"type": "image"`; adjust built-in ones with `classifierModelOverrides` and `imageModelOverrides` | Lección 3 (codemode, modelos no-LLM) | **cambiada**: la lección 3 ahora dice que se declaran en `models.json` | `docs/models.md#declare-decision-and-image-models` |
| **New models**: Claude Opus 5.6, Claude Sonnet 5.6, Gemini Helium | Lección 3 (providers multi) | válida | `docs/providers.md` |
| **Radius picks your default model and shows your billing**: footer shows `(sub)` or `(payg)`, Pi warns on a switch to pay-as-you-go | Lección 3 (providers y usage) | válida | `docs/providers.md#radius` |
| **`@` file completion inserts plain paths** | Lección 1 (atajos: `@`) | válida | `CHANGELOG.md` 1.11.0 |
| **Faster long transcripts and long prompts** | Sin afirmación en el curso | — | `CHANGELOG.md` 1.11.0 |
| **Clickable Markdown file links** and `markdown.showLinkUrls` | Sin afirmación en el curso | — | `CHANGELOG.md` 1.11.0 |
| Added: `ModelRuntime.dispose()` | Apéndice B (API de extensiones) | válida | `docs/extensions.md` |
| Added: decision and image models to `models.json`; an entry on a built-in API of another model type is rejected | Lección 3 (codemode, modelos no-LLM) | **cambiada** (mismo cambio que la primera fila) | `docs/models.md` |
| Added: `imageModelOverrides` and `classifierModelOverrides` | Lección 3 (codemode, modelos no-LLM) | **cambiada** (mismo cambio) | `docs/models.md` |
| Added: `ToolDefinition.directCallError(name, loadout)` | Apéndice B (API de extensiones) y lección 5 (`tool_call`) | válida | `docs/extensions.md` |
| Added: Claude Opus 5.6 and Sonnet 5.6, with effort levels | Lección 3 (providers) | válida | `docs/providers.md` |
| Added: Cloudflare's Clef 2 decision model | Lección 3 (modelos no-LLM) | válida | `docs/models.md` |
| Added: the Radius browser sign-in takes a pasted redirect URL and falls back to a free port | Lección 3 (providers) | válida | `docs/providers.md#radius` |
| Added: the footer shows `(sub)` or `(payg)` for Radius credits | Lección 3 (usage) | válida | `docs/providers.md#radius` |
| Changed: `@` file completion inserts plain paths without the `@` | Lección 1 (atajos: `@`) | válida | `CHANGELOG.md` 1.11.0 |
| Changed: the `powershell` tool sets `POWERSHELL_TELEMETRY_OPTOUT` | Sin afirmación en el curso | — | `CHANGELOG.md` 1.11.0 |
| Changed: extension and resource paths no longer have Unicode spaces replaced | Apéndice B (dónde vive una extensión) | válida | `CHANGELOG.md` 1.11.0 |
| Changed: the `read` tool names the file in an image result | Sin afirmación en el curso | — | `CHANGELOG.md` 1.11.0 |
| Changed: while `codemode` is active, a direct call of a tool only scripts reach fails saying to call it from a codemode script | Lección 3 (codemode) y lección 5 (`tool_call`) | válida | `docs/codemode.md` |
| Changed: the `codemode` tool's description says scripts have no Node or browser APIs (`process`, `require`, `fs`, `fetch`, timers) | Lección 3 (codemode) | **cambiada**: la lección 3 ahora lo dice | `docs/codemode.md#scripts` |
| Changed: the Google AI Ultra plan's default model is Gemini Helium | Lección 3 (providers) | válida | `docs/subscriptions.md#google-ai-ultra-plan` |
| Changed: Pi defaults to the model Radius recommends | Lección 3 (providers) | válida | `docs/providers.md#radius` |
| Changed: the OAuth sign-in landing page follows the system appearance | Sin afirmación en el curso | — | `CHANGELOG.md` 1.11.0 |
| Fixed: thinking level selectors showing token budgets most models do not use | Lección 1 (thinking) | válida | `CHANGELOG.md` 1.11.0 |
| Fixed: the chat gives no sign that earlier messages were compacted | Apéndice A (auto-compact) | válida | `docs/compaction.md` |
| Resto de correcciones de 1.11.0 (Windows, render, editor, OAuth, modelos llama.cpp/Gemini, selector de modelos) | Sin afirmación en el curso | — | `CHANGELOG.md` 1.11.0 |

## Las afirmaciones de «lo que pierdes» contra 1.11.0

Ninguna entrada de 1.9.0–1.11.0 cambia estas afirmaciones de la lección 2 y la matriz; se
confirman contra 1.11.0:

| Afirmación del curso | Veredicto | Fuente |
|---|---|---|
| pi omite por diseño subagentes y plan mode; existen como ejemplos de extensión | válida | README de pi 1.11.0: «skips features like sub-agents and plan mode»; `docs/extensions.md`, tabla de ejemplos (`subagent/`, `plan-mode/`) |
| Sin advisor | válida | README de pi 1.11.0 (no lo añade) |
| Sin dashboard de insights/recap; `/session` da las estadísticas | válida | `docs/usage.md` |
| Sin powerup/planificador; cron + `pi -p`/RPC, o una extensión con temporizador | válida | README de pi 1.11.0; `docs/cli.md` |
| Sin push/btw; una extensión puede notificar al terminar | válida | `examples/extensions/notify.ts` |
| Sin `MEMORY.md` automática; contexto por `AGENTS.md`/`CLAUDE.md`/`AGENTS.override.md` y estado de extensión (`appendEntry`) | válida | `docs/configuration.md` |
| LSP no integrado en el harness | válida | README de pi 1.11.0; `docs/index.md` |
| Sin artefactos HTML interactivos; `/export` (HTML/JSONL) y `/share` (artefacto Radius o gist privado) | válida | `docs/sessions.md` |
| Sin marketplace; galería `pi.dev/packages` + `pi install npm:`/`git:` | válida | `docs/packages.md` |
| Sin permisos por tool por defecto; trust + aislamiento + gates de extensión | válida | `docs/security.md`, `docs/extensions.md#tool-call-events` |
| Sin rewind; `/tree`, `/fork`, `/clone` y labels | válida | `docs/sessions.md` |

## Lección 5 contra 1.11.0

El gate de la lección 5 se comprobó contra la API de 1.11.0:

- `pi.on("tool_call", …)`, `isToolCallEventType("bash", event)`, `event.input.command`,
  `{ block: true, reason }`, `ctx.hasUI` y `ctx.ui.confirm()` siguen siendo el contrato vigente
  (`docs/extensions.md#tool_call`).
- **`tool_call` sí se dispara para las tools que llama un script de codemode.** Las llamadas
  anidadas pasan por validación de argumentos y por los handlers `tool_call`/`tool_result` como
  las llamadas del modelo, y llevan el id de la llamada al script en `parentToolCallId`
  (`docs/extensions.md#calling-other-tools`). Para MCP lo repite `docs/mcp.md`: «Every MCP call
  passes through Pi's tool pipeline… Calls made from codemode scripts carry the codemode call ID
  as `parentToolCallId`». La lección 5 dice lo encontrado en un aviso.
- En `-p` y `--mode json`, `ctx.hasUI` sigue siendo `false`; en TUI y `--mode rpc`, `true`
  (`docs/extensions.md#mode-behavior`).
- Un error de un handler de `tool_call` sigue bloqueando la tool (fail-safe), como afirma la tabla
  de «Trampas conocidas».

## Enlaces `v1.11.0` verificados

Todos resuelven (comprobados uno a uno y por la API de contenidos del repositorio):

- <https://github.com/earendil-works/pi/blob/v1.11.0/README.md>
- <https://github.com/earendil-works/pi/tree/v1.11.0/packages/coding-agent/examples/extensions>
- <https://github.com/earendil-works/pi/blob/v1.11.0/packages/coding-agent/examples/extensions/permission-gate.ts>
- <https://github.com/earendil-works/pi/blob/v1.11.0/packages/coding-agent/examples/extensions/protected-paths.ts>

Los ejemplos que el curso nombra (`subagent/`, `plan-mode/`, `confirm-destructive.ts`,
`dirty-repo-guard.ts`, `file-trigger.ts`, `notify.ts`, `custom-compaction.ts`, `git-checkpoint.ts`)
existen en `packages/coding-agent/examples/extensions/` del tag `v1.11.0`.

## Generador y comprobación

`course.md` se regenera con `python3 tools/build_course_md.py` y su `--check` pasa. El workflow
`.github/workflows/course.yml` lo ejecuta en cada `pull_request` y en cada push a `master`.

## Nota sobre la única mención a 1.8.0 que queda

El apéndice B conserva «`pi.appendUsage()` … nuevo en 1.8.0». No es una verificación ni un enlace
caducado: es la fecha de introducción de la API, y el changelog de 1.8.0 la confirma. Ninguna otra
parte del curso afirma estar verificada contra 1.8.0 ni enlaza a `v1.8.0`.
