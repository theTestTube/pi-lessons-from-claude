# Adopción de pi-agent — curso práctico

Curso autocontenido para aprender **pi-agent** ([pi](https://github.com/earendil-works/pi)), el *agent harness* minimalista y extensible de Earendil Works, viniendo de **Claude Code**.

No es documentación de pi: es una formación con lecciones, ejercicios y material de referencia. La pregunta que guía todo el curso no es «¿tiene lo de Claude?» sino «¿qué piezas forman pi y cómo las ensamblo?».

- **Formato**: HTML estático, sin build, sin dependencias, sin red.
- **Idioma**: español.
- **Contenido verificado** contra los docs oficiales de pi **1.11.0**.
- **Texto para entrenamiento**: [`course.md`](course.md), todo el curso en Markdown (generado desde el HTML).
- **Licencia**: [MIT](LICENSE) — reutiliza, modifica y entrena con el material conservando el aviso de copyright.

## Aviso antes de empezar

> **Material educativo público, sin garantía.** El contenido se contrastó con los docs de pi **1.11.0**; pi cambia rápido, así que la documentación oficial manda.
>
> **El código de las lecciones se ejecuta con tus permisos.** Las extensiones de pi corren dentro del proceso del agente y pueden leer ficheros y ejecutar comandos: revisa lo que instalas y no uses el gate de la lección 5 como única barrera de seguridad.
>
> **Este repositorio no contiene configuración, credenciales, rutas ni datos personales de nadie**, y no debería contenerlos. Los comandos destructivos que aparecen (`rm -rf`, `sudo`) son material de ejemplo: no los ejecutes.
>
> Detalle completo en [DISCLAIMER.md](DISCLAIMER.md).

## Empezar

```bash
git clone <este-repo>
xdg-open lessons/0001-generalidades.html   # o abre el fichero en tu navegador
```

Cada lección es autónoma y enlaza a las demás y a la referencia. Los quizzes y el laboratorio de patrones funcionan sin conexión.

## Programa

| # | Lección | Qué te llevas |
|---|---|---|
| 1 | [Generalidades](lessons/0001-generalidades.html) | Las 5 piezas de pi, dónde vive la configuración, las 5 interfaces, comandos y teclas que usarás. |
| 2 | [Lo que pierdes](lessons/0002-lo-que-pierdes.html) | Mapa honesto de huecos frente a Claude Code: subagentes, plan mode, memoria, advisor, artefactos, permisos. |
| 3 | [Lo que ganas](lessons/0003-lo-que-ganas.html) | Extensiones, sesión-árbol, multi-provider, modos headless, MCP, skills portables. |
| 4 | [Resumen](lessons/0004-resumen.html) | Fácil vs difícil, regla de decisión y checklist de migración. |
| 5 | [Práctica: tu primer gate](lessons/0005-tu-primer-gate.html) | Escribes una extensión de ~20 líneas que confirma comandos peligrosos y falla cerrado sin humano. |

Referencia:

- [Matriz pi ↔ Claude Code](reference/pi-vs-claude-matrix.html) — la chuleta de bolsillo: qué se conserva, qué se pierde, qué se gana.
- [Extensiones de pi](reference/extensiones-cheatsheet.html) — anatomía, eventos, contrato de `tool_call`, `ctx.ui`, modos y recetas.

Objetivos, prerrequisitos y criterios de evaluación: [SYLLABUS.md](SYLLABUS.md).

## Estructura

| Ruta | Contenido |
|---|---|
| `lessons/` | Las cinco lecciones, en orden. |
| `reference/` | Material comprimido para consulta recurrente. |
| `assets/` | Componentes compartidos: `course.css`, `quiz.js`, `gate-lab.js`. |
| `SYLLABUS.md` | Programa, prerrequisitos y evaluación. |
| `AGENTS.md` | Índice para agentes: qué hay aquí y cómo usarlo. |
| `RESOURCES.md` | Fuentes primarias y comunidades. |
| `course.md` | El curso completo en Markdown, para lectura lineal o entrenamiento de agentes. |
| `tools/` | `build_course_md.py`: regenera `course.md` desde las lecciones. |
| `DISCLAIMER.md` | Advertencias: vigencia, seguridad de extensiones, datos, licencia y uso por agentes. |
| `LICENSE` | MIT: texto, ejercicios, componentes y generador. |

## Uso por parte de agentes

Este repositorio está pensado también como material de entrenamiento: `AGENTS.md` describe la estructura y las reglas para responder a partir del curso, y cada lección incluye su fuente primaria para verificar afirmaciones.

## Regenerar `course.md`

El HTML es la fuente canónica; `course.md` se genera:

```bash
python3 tools/build_course_md.py          # reescribe course.md
python3 tools/build_course_md.py --check  # falla si está desactualizado
```

El generador descarta navegación, quizzes, laboratorio y pies de página, y conserva texto, tablas, código y enlaces a fuentes primarias.

## Convenciones de autoría

- **Una victoria por lección**: el conocimiento se limita a lo necesario para la práctica; lo demás va a `reference/`.
- **Fuente primaria obligatoria** al final de cada lección, enlazada a los docs oficiales.
- **Quizzes**: tres opciones de longitud parecida, sin pistas de formato, con la respuesta correcta rotando de posición.
- **Práctica sobre repos reales**, no ejemplos de juguete.
- **Componentes, no copias**: lo reutilizable vive en `assets/`.

### Añadir una lección

1. Crea `lessons/000N-<dash-case>.html` partiendo de la anterior.
2. Enlaza `../assets/course.css` y, si hay quiz, `../assets/quiz.js` (`defer`).
3. Marca la lección con `class="here"` en `nav.lessons` y añade el enlace en **todas** las demás: la navegación es idéntica en todo el curso.
4. Si aparece un patrón reutilizable, conviértelo en componente de `assets/`.

### Contratos de los componentes

- `quiz.js`: `.quiz-item` con `data-ok`, `data-no`, `data-hint` opcionales; botones `<button data-correct="true|false">`; un `.fb` para el feedback.
- `gate-lab.js`: `<div class="lab" id="gate-lab" data-patterns="…" data-commands="…">`, una regex por línea y un comando de ejemplo por línea; muestra si un gate preguntaría, bloquearía o dejaría pasar.

## Licencia

[MIT](LICENSE), copyright 2026 theTestTube. Cubre el texto, las lecciones, los ejercicios, `assets/`, `tools/` y `course.md`: puedes reutilizarlo, modificarlo y entrenar con ello (también comercialmente) conservando el aviso de copyright. Se entrega sin garantía. Las citas y enlaces a documentación de terceros pertenecen a sus autores.

## Alcance

Cubre el uso de pi como harness de código: sesiones, recursos, extensiones, seguridad, interfaces y automatización. No cubre el desarrollo interno de pi, ni comparativas con otros agentes, ni infraestructura (CI, contenedores) más allá de lo que tocan las lecciones.

Las citas y enlaces apuntan a la documentación oficial de [pi](https://github.com/earendil-works/pi) y de [Claude Code](https://docs.anthropic.com/en/docs/claude-code/overview); el texto y los ejercicios son material propio.
