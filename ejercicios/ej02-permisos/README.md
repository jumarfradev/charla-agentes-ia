# EJ-2 — Tu primera tarea con permisos

**Encargo:** resuelve el **issue #1** de `app-ejemplo/ISSUES.md` con tu agente: añadir el comando `hora` y su test.

**Objetivo de aprendizaje:** vivir el human-in-the-loop — el agente propone, tú decides.

**Pasos:**
1. Abre tu agente DENTRO de la carpeta `app-ejemplo/`.
2. (OpenCode) Empieza en modo **Plan** y lee el plan que propone. Después cambia a **Build**.
3. Pídele: *"Lee ISSUES.md y resuelve el issue #1"*.
4. **Lee cada permiso** antes de aprobarlo. Rechaza al menos uno a propósito y observa qué hace el agente.
5. Comprueba: `python tareas.py hora` funciona y `python test_tareas.py` pasa.

**Errores típicos:** aprobar todo sin leer; abrir el agente en la carpeta equivocada.

**Hecho cuando:** el comando funciona, los tests pasan y has rechazado un permiso a propósito.

## ¿El comando "hora" te sabe a poco? Elige tu mejora
La lección es la misma (permisos, plan, tests); el encargo puede ser más divertido. Pide UNA de estas en lugar del issue #1 (siempre "con su test"):
- **Comando `motivacion`**: suelta una frase motivacional aleatoria de una lista.
- **Celebración**: que `listar` muestre "🎉 ¡Todo hecho!" cuando no queden pendientes.
- **Modo pirata**: `python tareas.py listar pirata` escribe las tareas en habla pirata ("¡Arr! Comprar pan, grumete").
Lo importante no es QUÉ añade, sino que tú apruebas o rechazas CÓMO lo hace.
