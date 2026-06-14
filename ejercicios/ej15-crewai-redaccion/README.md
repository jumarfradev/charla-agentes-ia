# EJ-15 — "La redacción" en CrewAI (arquitectura de agentes con código) · AVANZADO / para casa

Es el MISMO sistema del EJ-14 ("La redacción": orquestador + investigador + redactor), pero ahora construido **con código, usando CrewAI**. Sirve para ver cómo se traduce una arquitectura agéntica a un framework de verdad.

> ⚠️ AVANZADO. Requiere Python y una clave de modelo. Si nunca has tocado un framework, mejor pídeselo a un coding agent (Antigravity/Claude Code): "constrúyeme esto con CrewAI" — y aprende leyendo lo que genera. Esa es la Vía A como puerta de entrada a la Vía B.

## La idea: a cada agente le defines 6 cosas
Rol · Objetivo · Trasfondo (contexto) · Herramientas · Límites · Qué devuelve.
En CrewAI eso se traduce casi 1 a 1: `Agent(role, goal, backstory, tools)` + una `Task` con `description` y `expected_output`. Los juntas en una `Crew` con un `process` (secuencial o jerárquico).

## Estructura
- **Editor jefe** = el `process` de la Crew (coordina el orden).
- **Investigador** = Agent que reúne datos (con herramienta de búsqueda).
- **Redactor** = Agent que escribe usando lo que encontró el investigador.

## Código de referencia (verificado contra la superficie de CrewAI a jun-2026)
> Sensible a versión: confirma la API vigente en https://docs.crewai.com antes de ejecutar. Instala con `pip install crewai`.

```python
# la_redaccion.py — "La redacción" con CrewAI
# Verificado contra la superficie de CrewAI (jun-2026). Reconfirma en docs.crewai.com.
from crewai import Agent, Task, Crew, Process

# --- Agente 1: Investigador ---
investigador = Agent(
    role="Investigador de la redacción",
    goal="Reunir 5-8 hechos verificables sobre el tema que se le indique",
    backstory="Periodista de datos meticuloso. No inventa cifras; si duda, lo dice.",
    # tools=[herramienta_de_busqueda],  # opcional: añade una tool de búsqueda web
    allow_delegation=False,
    verbose=True,
)

# --- Agente 2: Redactor ---
redactor = Agent(
    role="Redactor divulgativo",
    goal="Escribir un artículo claro de 3-4 párrafos usando SOLO los datos recibidos",
    backstory="Redactor que convierte datos en prosa amena. No investiga por su cuenta.",
    allow_delegation=False,
    verbose=True,
)

# --- Tareas (cada una con su salida esperada) ---
tarea_investigar = Task(
    description="Reúne hechos verificables sobre: {tema}",
    expected_output="Una lista de 5-8 puntos, cada uno con una nota de su fuente.",
    agent=investigador,
)
tarea_redactar = Task(
    description="Escribe un artículo de 3-4 párrafos sobre {tema} usando los hechos reunidos.",
    expected_output="Un artículo en español, claro y ameno, con una frase de cierre memorable.",
    agent=redactor,
    context=[tarea_investigar],  # recibe la salida del investigador
)

# --- La Crew (el 'editor jefe': proceso secuencial) ---
redaccion = Crew(
    agents=[investigador, redactor],
    tasks=[tarea_investigar, tarea_redactar],
    process=Process.sequential,  # primero investiga, luego redacta
    verbose=True,
)

if __name__ == "__main__":
    resultado = redaccion.kickoff(inputs={"tema": "el impacto de los agentes de IA en las pymes"})
    print(resultado)
```

## Hecho cuando
Ejecutas el script, ves al investigador reunir datos y al redactor escribir el artículo con esos datos.

## Reto
Cambia `Process.sequential` por `Process.hierarchical` (añade un agente "manager"): ahora un jefe coordina dinámicamente en vez de un orden fijo. Compara los dos.
