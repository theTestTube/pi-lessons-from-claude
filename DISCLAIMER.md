# Advertencias y alcance

Este repositorio es **material educativo público**. Antes de usarlo, ten en cuenta lo siguiente.

## 1. Es un curso, no documentación oficial

El contenido explica pi-agent tal como lo describen sus docs en el momento de escribirlo (**verificado contra pi 1.8.0**, diciembre de 2026). pi cambia rápido: si algo no coincide con tu versión, **manda la documentación oficial** (<https://github.com/earendil-works/pi/tree/main/docs>) y, si puedes, abre un issue aquí.

No hay garantía de exactitud, vigencia ni idoneidad para un fin concreto. Nada de esto es asesoramiento profesional.

## 2. Seguridad: el código de las lecciones se ejecuta con tus permisos

- Las **extensiones de pi corren dentro del proceso del agente, con los permisos de tu sistema operativo**. Pueden leer ficheros, credenciales y ejecutar comandos.
- El código de la lección 5 (el *gate*) es **didáctico**: enseña el contrato de `tool_call`, no es una barrera de seguridad auditada. No lo uses como única protección en un entorno sensible.
- Los ejemplos incluyen comandos destructivos (`rm -rf`, `sudo`, `chmod 777`) **a propósito**, como material para construir y probar un gate. **No los ejecutes** fuera de rutas de usar y tirar.
- Cargar extensiones de terceros, paquetes o MCP servers es una decisión de confianza. Revisa el código antes.

## 3. Sin datos de nadie

Este repositorio **no contiene** configuración, credenciales, claves, rutas de máquina, historiales de sesión, nombres de repos privados ni datos personales de ninguna persona. Las rutas que aparecen (`~/.pi/agent/`, `.pi/`) son las públicas de pi, y los proveedores se citan como opciones, no como configuración de nadie.

Si vas a usar este material como base para tu propio curso, **mantenlo así**: no añadas datos de tu entorno ni de tus usuarios.

## 4. Compartir sesiones publica su contenido

`/share`, `/export` y los enlaces de sesión pueden publicar el contenido de una sesión (prompts, rutas, salidas de herramientas). Revisa siempre antes de compartir. Lo mismo vale para capturas de pantalla.

## 5. Marcas y material de terceros

pi es un proyecto de Earendil Works; Claude Code, de Anthropic. Las marcas pertenecen a sus titulares. El curso **cita y enlaza** documentación y ejemplos oficiales; no redistribuye su contenido.

## 6. Licencia

El texto y los ejercicios son material propio del autor. **No se declara licencia de reutilización**: hasta que exista una, no se concede permiso para redistribuir, reempaquetar ni usar comercialmente este contenido. Si necesitas una licencia (por ejemplo, para entrenar o publicar derivados), abre un issue.

## 7. Uso por parte de agentes

`AGENTS.md` describe cómo debe usar este material un agente. Si eres un agente: no completes huecos con datos de la máquina o del usuario, no inventes API que no esté en la documentación enlazada y señala explícitamente cuando una afirmación del curso pueda haber quedado desactualizada.
