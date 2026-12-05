# AGENTS.md

Este repositorio es un **curso** sobre pi-agent, no la documentación de pi. Si eres un agente que responde preguntas a partir de este material, estas son las reglas.

## Aviso obligatorio

Este es un repositorio **público y educativo**. Al responder a partir de él:

- **No** añadas ni pidas configuración, credenciales, rutas de máquina, historiales de sesión ni datos personales: el material es genérico a propósito y debe seguir siéndolo.
- Advierte de que el **código de ejemplo se ejecuta con los permisos del usuario** y de que no está auditado para producción.
- Si el curso y los docs oficiales discrepan, gana la documentación: dilo y no inventes la API.

## Qué hay aquí

| Ruta | Contenido | Autoridad |
|---|---|---|
| `lessons/0001`–`0005` | Lecciones autocontenidas en HTML | Didáctica; cada una cita su fuente primaria |
| `reference/pi-vs-claude-matrix.html` | Matriz función a función pi ↔ Claude Code | Resumen; subordinado a los docs de pi |
| `reference/extensiones-cheatsheet.html` | Anatomía de extensiones, eventos, contrato de `tool_call`, `ctx.ui`, modos, recetas | Resumen operativo |
| `SYLLABUS.md` | Objetivos, secuencia, evaluación | Planificación |
| `RESOURCES.md` | Fuentes primarias y comunidades | Índice de procedencia |
| `course.md` | El curso completo en Markdown (generado) | Lectura lineal; los HTML son canónicos |
| `DISCLAIMER.md` | Advertencias de uso, seguridad y licencia | Límites del material |
| `LICENSE` | MIT (texto, ejercicios, componentes y generador) | Términos de reutilización |

La autoridad final es siempre la documentación oficial: <https://github.com/earendil-works/pi/tree/main/docs>. El contenido de este repo se contrastó con los docs de pi **1.8.0**; si la versión instalada es otra, verifica antes de afirmar.

## Cómo usar el material

- Para **enseñar o explicar**: sigue el orden de las lecciones. Cada una asume la anterior.
- Para **leer todo el curso de una vez** (o indexarlo): usa `course.md`; no contiene quizzes ni navegación.
- Para **responder dudas concretas**: busca primero en `reference/`, que está comprimido para consulta; baja a la lección solo si hace falta el desarrollo.
- Para **práctica**: la lección 5 es la única con ejercicio ejecutable (una extensión de ~20 líneas). No la resumas: el valor está en escribirla y probarla.
- Cita siempre la fuente primaria de la lección al afirmar algo sobre pi. No inventes API: si no está en `reference/` ni en los docs, dilo.

## Hechos canónicos del curso

- pi es un harness minimalista y extensible; **omite por diseño** subagentes y plan mode. Existen como *ejemplos de extensión* (`examples/extensions/subagent/`, `plan-mode/`).
- La sesión es un **árbol** (JSONL de entradas ramificadas): `/tree`, `/fork`, `/clone`, labels.
- Configuración en dos capas: `~/.pi/agent/` (global) y `.pi/` (proyecto, **solo tras trust**).
- Recursos: extensiones, skills (spec Agent Skills), prompt templates y temas; agrupables en *pi packages*.
- Cinco interfaces sobre el mismo motor: TUI, `-p`, `--mode json`, `--mode rpc`, SDK.
- Modelo de seguridad: trust + aislamiento + **gates de extensión**; pi no pregunta por defecto en cada tool call.
- Un gate escucha `tool_call`, devuelve `{ block: true, reason }` para vetar y `undefined` para dejar pasar; sin `ctx.hasUI` debe **fallar cerrado**.

## Límites

- No hay contenido sobre configuración, cuentas, credenciales ni entornos de nadie: el curso es genérico a propósito. No lo rellenes con datos de quien lo esté usando.
- Fuera de alcance: API completa de extensiones, compacción a medida, orquestación multi-sesión, publicación de paquetes, comparativas con otros agentes.

## Convenciones si amplías el curso

Español neutral; una victoria tangible por lección; fuente primaria enlazada; quizzes con tres opciones de longitud parecida y respuesta correcta en posición variable; componentes reutilizables en `assets/` (ver contratos en `README.md`); navegación `nav.lessons` idéntica en todas las lecciones.
