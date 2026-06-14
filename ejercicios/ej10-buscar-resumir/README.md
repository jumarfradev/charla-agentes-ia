# EJ-10 — "Buscar + resumir" con un framework

**Encargo:** construir un agente "buscar + resumir" con un framework (OpenAI Agents SDK o CrewAI), **pidiéndoselo a tu coding agent** (¡un agente construye un agente!).

**Pasos:**
1. En una carpeta nueva, pide a tu coding agent:
   *"Crea un agente con [OpenAI Agents SDK / CrewAI] que reciba un tema, use una herramienta de búsqueda y devuelva un resumen de 5 puntos en español. Incluye requirements.txt y un README con cómo ejecutarlo."*
2. **Lee el código generado** antes de ejecutarlo (esa es la mitad del aprendizaje).
3. Ejecútalo. Si falla, deja que el agente lea el error y se corrija (¡el bucle en acción!).
4. Modifica algo tú a mano (p. ej. que devuelva 3 puntos en vez de 5) y vuelve a ejecutar.

**Sobre versiones (importante):**
Este repo NO fija versiones de los frameworks a propósito: cambian cada pocas semanas.
El día de la charla, el ponente publicará en esta carpeta un `requirements.txt` **congelado
y probado ese mismo fin de semana**. Si vas por libre, usa `pip freeze > requirements.txt`
cuando te funcione, para poder reproducirlo.

**Material de referencia:** ejemplos oficiales en el repo `openai/openai-agents-python`
(carpeta `examples/`) y la documentación de CrewAI.

**Hazlo tuyo:** cuando lo pruebes, dale un tema que te importe de verdad (tu hobby, tu equipo, tu serie, tu pueblo). Un agente resumiendo ALGO TUYO engancha el doble que uno resumiendo "la economía mundial".

**Hecho cuando:** el agente corre, busca, resume; y tu modificación manual funciona.
