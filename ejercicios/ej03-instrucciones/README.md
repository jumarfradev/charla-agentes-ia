# EJ-3 — El fichero de instrucciones del agente (scaffolding explícito)

**Encargo:** crea el fichero de instrucciones del proyecto y añádele reglas tuyas comprobables.

**Dónde va el fichero, según tu herramienta:**
- **OpenCode:** ejecuta `/init` dentro de `app-ejemplo/` → genera `AGENTS.md`. Edítalo.
- **Claude Code:** crea `CLAUDE.md` en la raíz de `app-ejemplo/` (tienes una plantilla aquí al lado).
- **Antigravity:** dos opciones — (a) crea un `AGENTS.md` en la raíz (Antigravity lo lee, es un estándar entre herramientas), o (b) usa el panel **Customizations → Rules** (los "…" arriba a la derecha del panel del agente) y añade ahí tus reglas. Docs: antigravity.google/docs/rules-workflows

> Dato útil para la charla: `AGENTS.md` es un **estándar que cruza herramientas** (lo leen OpenCode, Antigravity, Cursor…). `CLAUDE.md` es la variante propia de Claude Code. Misma idea: scaffolding en texto plano.

**Este ejercicio va de comprobar que un fichero de texto cambia el comportamiento del agente. Cuanto más visible el cambio, mejor. Elige al menos una regla DIVERTIDA y una PROTECTORA:**

Divertidas (el cambio se ve en la primera respuesta):
- "Termina cada respuesta con un refrán español."
- "Dirígete a mí siempre como 'capitán' / 'capitana'."
- "Cuando termines una tarea, celébralo con una línea de asteriscos y un ¡OLÉ!."

Protectoras (la lección seria):
- "Nunca modifiques `almacen.py` sin pedir confirmación explícita."
- "Cada función nueva debe llevar docstring en español."

**Prueba:** reinicia la sesión del agente (para que cargue el fichero) y pide una tarea pequeña; comprueba que respeta la regla.

**Errores típicos:** reglas vagas que no se pueden verificar ("sé cuidadoso"); ficheros kilométricos (recuerda: el contexto es finito); olvidar reiniciar la sesión tras crear el fichero.

**Hecho cuando:** el agente respeta visiblemente tu regla en una tarea de prueba.
