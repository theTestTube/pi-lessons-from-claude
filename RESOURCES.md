# Recursos

Fuentes usadas para escribir el curso, ordenadas por utilidad. Todas las afirmaciones sobre pi se contrastan aquí antes de entrar en una lección.

## Knowledge — pi

- [Documentación oficial de pi](https://github.com/earendil-works/pi/blob/main/docs/index.md)
  Índice de todos los docs. Los más usados en el curso: `how-pi-works.md`, `extensions.md`, `skills.md`, `mcp.md`, `cli.md`, `compaction.md`, `security.md`, `settings.md`.
- [README de pi](https://github.com/earendil-works/pi/blob/main/README.md)
  La declaración de identidad: *minimal, extensible agent harness*, y la frase que define el curso: **skips sub-agents and plan mode**.
- [docs/extensions.md](https://github.com/earendil-works/pi/blob/main/docs/extensions.md)
  Fuente primaria de la lección 5. Para empezar: *Quick Start* y *Tool Events → tool_call*; después *Handler Composition*, *Mode Behavior* y *Lifecycle Overview*.
- [examples/extensions/](https://github.com/earendil-works/pi/tree/main/examples/extensions)
  Implementaciones reales de los huecos: `permission-gate.ts`, `protected-paths.ts`, `confirm-destructive.ts`, `dirty-repo-guard.ts`, `subagent/`, `plan-mode/`, `notify.ts`, `custom-compaction.ts`.
- [Agent Skills specification (agentskills.io)](https://agentskills.io/specification)
  La especificación que pi implementa; explica por qué las skills existentes son portables.
- [Pi package gallery](https://pi.dev/packages)
  Repositorio de paquetes (extensiones, skills, templates, temas): el equivalente más cercano a un marketplace.
- [docs/security.md](https://github.com/earendil-works/pi/blob/main/docs/security.md) y [docs/containerization.md](https://github.com/earendil-works/pi/blob/main/docs/containerization.md)
  El modelo de seguridad: trust, ejecución con permisos de sistema y aislamiento.
- [docs/tui.md](https://github.com/earendil-works/pi/blob/main/docs/tui.md)
  Cuando una extensión necesita interfaz propia: `ctx.ui.custom()`, widgets, componentes.
- [OpenRouter — provider selection](https://openrouter.ai/docs/guides/routing/provider-selection)
  Routing por proveedor aguas arriba; se configura en `models.json` (`openRouterRouting`).

## Knowledge — contraste

- [Documentación de Claude Code](https://docs.anthropic.com/en/docs/claude-code/overview)
  Referencia para contrastar cada función: subagentes, memoria, hooks, settings, plan mode, permisos.
- [badlogic/pi-skills](https://github.com/badlogic/pi-skills)
  Colección comunitaria de skills para pi: muestra qué es instalable y cómo se empaqueta.

## Wisdom (communities)

- [Discord de pi](https://discord.com/invite/3cU7Bz4UPx)
  Canal oficial de los autores (Earendil Works): dudas de extensiones, bugs, qué construye la comunidad.
- [GitHub earendil-works/pi](https://github.com/earendil-works/pi/issues)
  Issues y PRs: la forma más fiable de confirmar si una función falta o existe como ejemplo.
- [badlogicgames/pi-mono (Hugging Face)](https://huggingface.co/datasets/badlogicgames/pi-mono)
  Sesiones reales de desarrollo publicadas: pi en acción, no en teoría.

## Gaps

- No existe una comparativa mantenida y fiable pi ↔ Claude Code función a función; la matriz de `reference/` es un intento acotado a las funciones que cubre el curso.
- La experiencia de producción a largo plazo con pi, publicada por terceros, todavía es escasa; el Discord y las sesiones publicadas compensan en parte.
