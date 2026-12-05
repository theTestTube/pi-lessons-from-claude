# Programa del curso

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
