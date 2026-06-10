# EJ-4 — Un subagente revisor de solo lectura (para casa, o si sobra tiempo)

**Encargo:** crea un subagente "revisor" que NO pueda modificar ficheros y úsalo para resolver el **issue #2** de `app-ejemplo/ISSUES.md` (el contador de pendientes da mal).

**Objetivo de aprendizaje:** subagentes + principio de mínimo privilegio + aislamiento de contexto.

**Pasos:**
1. Define el subagente:
   - **Claude Code:** fichero en `.claude/agents/revisor.md` (tienes `revisor.md.ejemplo` aquí al lado). Docs: https://code.claude.com/docs/en/sub-agents
   - **OpenCode:** fichero en `.opencode/agent/revisor.md`, restringiendo permisos de escritura según las docs vigentes: https://opencode.ai/docs/agents/
2. Pídele: *"Revisa el código de app-ejemplo y localiza por qué el contador de pendientes da un número raro. NO modifiques nada: solo explica el problema y propón el arreglo."*
3. Comprueba que ningún fichero ha cambiado (si usas Git: `git status`).
4. (Extra) Aplica TÚ el arreglo a mano y ejecuta los tests.

**Errores típicos:** darle permisos de escritura "por si acaso"; descripción del agente tan vaga que nunca se invoca.

**Hecho cuando:** el revisor ha localizado el bug, lo ha explicado, y NO ha tocado ningún fichero.
