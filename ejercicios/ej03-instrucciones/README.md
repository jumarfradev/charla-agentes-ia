# EJ-3 — El fichero de instrucciones del agente (scaffolding explícito)

**Encargo:** crea el fichero de instrucciones del proyecto y añádele UNA regla tuya comprobable.

**Pasos:**
- **OpenCode:** ejecuta `/init` dentro de `app-ejemplo/` → genera `AGENTS.md`. Edítalo.
- **Claude Code:** crea `CLAUDE.md` en la raíz de `app-ejemplo/` (tienes una plantilla aquí al lado).

**Reglas de ejemplo (elige una o inventa la tuya):**
- "Responde siempre en español."
- "Nunca modifiques `almacen.py` sin pedir confirmación explícita."
- "Cada función nueva debe llevar docstring en español."

**Prueba:** pide una tarea pequeña y comprueba que el agente respeta la regla.

**Errores típicos:** reglas vagas que no se pueden verificar ("sé cuidadoso"); ficheros kilométricos (recuerda: el contexto es finito).

**Hecho cuando:** el agente respeta visiblemente tu regla en una tarea de prueba.
