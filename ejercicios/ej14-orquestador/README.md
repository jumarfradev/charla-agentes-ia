# EJ-14 — Orquestador + subagentes: "La redacción" (para casa)

**Encargo:** montar un sistema de TRES agentes que colaboran para escribir un artículo corto:
- **Editor jefe** (orquestador): recibe el tema, reparte el trabajo y ensambla el resultado.
- **Investigador** (subagente): busca datos y hechos sobre el tema.
- **Redactor** (subagente): escribe el artículo usando lo que encontró el investigador.

**Objetivo de aprendizaje:** ver en vivo el patrón **orchestrator-workers** del Bloque 2. Es la evolución del EJ-8: allí construiste UN agente; aquí, un equipo que se coordina.

**Regla de oro (Anthropic):** empieza por un solo agente; sube a multiagente solo si aporta. Este ejercicio es para *entender* el patrón, no porque todo necesite tres agentes.

## Cómo se monta, según tu herramienta
La idea es la misma en las tres: el orquestador es tu agente principal, y los subagentes son ficheros con su rol y permisos.

- **Claude Code:** crea `.claude/agents/investigador.md` y `.claude/agents/redactor.md` (ver plantillas). Pide al agente principal: "investiga el tema X usando el subagente investigador, luego pásaselo al redactor y ensambla un artículo".
- **OpenCode:** crea `.opencode/agent/investigador.md` y `.opencode/agent/redactor.md` (mismo contenido). Mismo encargo.
- **Antigravity:** usa una misión que describa los tres roles, o define los subagentes/skills según su panel. Plantilla `mision.md` incluida.

## Reto extra
Cuando funcione, añade un cuarto agente **EDITOR DE ESTILO** que revise el artículo final y proponga mejoras (eso convierte el sistema en orquestador + evaluator-optimizer: el quinto patrón del Bloque 2).

## Hecho cuando
En el log se ve al orquestador llamando a los dos subagentes y ensamblando un artículo con los datos del investigador.

⚠️ Sensible a versión: las rutas de subagentes pueden cambiar. Consulta `recursos/cheatsheet-herramientas.md` y las docs oficiales.
