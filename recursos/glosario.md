# Glosario rápido (handout)

> Aviso honesto: varias de estas definiciones **no son universales**; distintos frameworks usan la misma palabra de forma distinta. Quédate con el modelo mental.

- **Modelo**: el LLM. Sin memoria ni bucle por sí mismo; expresa la intención de usar una herramienta, pero necesita un harness para ejecutarla.
- **Token**: trocito de texto con el que trabaja el modelo; el uso (y el coste) se mide por tokens.
- **Harness (arnés)**: capa de ejecución que llama al modelo, ejecuta sus llamadas a herramientas y decide cuándo parar. **Agente = Modelo + Harness.**
- **Scaffolding (andamiaje)**: capa que define el comportamiento alrededor del modelo (instrucciones de sistema, descripción de herramientas, gestión de contexto). Ej. visible: `CLAUDE.md` / `AGENTS.md`.
- **Herramienta (tool)**: una acción ("ejecuta este comando", "busca en la web"). El modelo la pide con una llamada estructurada (JSON); el harness la ejecuta.
- **Skill**: paquete reutilizable de conocimiento para una tarea de varios pasos; va más allá de una sola acción.
- **Sub-agente**: agente llamado por otro (el **orquestador**) para una subtarea; razona por su cuenta en su propio contexto.
- **Política (policy)**: el comportamiento que sigue el agente (qué acción toma en cada situación).
- **Contexto**: lo que ve el modelo en cada paso. Es **finito**.
- **Context engineering**: diseñar/curar qué entra en la ventana de contexto en cada paso.
- **Workflow**: LLM y herramientas orquestados por un camino fijo escrito en código.
- **Agente**: el LLM dirige dinámicamente su proceso y su uso de herramientas (el bucle decidir→actuar→observar).
- **MCP (Model Context Protocol)**: estándar abierto para conectar agentes con herramientas y datos ("el USB-C de la IA").
- **A2A (Agent-to-Agent)**: estándar para que agentes de distintos fabricantes colaboren entre sí. Complementario a MCP.
- **RAG**: traer información externa al contexto cuando hace falta. **RAG agéntico**: la recuperación dentro del bucle (evaluar, reformular, reintentar).
- **Guardrails**: validaciones de entrada/salida + human-in-the-loop en acciones críticas.
- **Alucinación**: el modelo afirma algo falso con total convicción. El bucle (comprobar contra la realidad) la mitiga; no la elimina.

Fuente principal: glosario de agentes de Hugging Face + Building Effective Agents (Anthropic).
