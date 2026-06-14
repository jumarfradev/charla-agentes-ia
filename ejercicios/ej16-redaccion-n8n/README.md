# EJ-16 — "La redacción" como automatización en n8n (construida hablando) · para casa

El MISMO sistema (orquestador + investigador + redactor), pero ahora como **automatización visual en n8n**, y construida **describiéndosela a un coding agent (Antigravity) por MCP** — sin arrastrar cajas a mano.

> Es el puente entre el EJ-14 (la idea), el EJ-15 (en código con CrewAI) y la demo del "wow" (slide del Bloque 4). Tres envoltorios, la misma arquitectura.

## Antes de empezar
1. Ten n8n funcionando (ver `configuraciones/05-n8n-instalar.md`: nube o local con Docker).
2. Conecta Antigravity a n8n por MCP (ver `configuraciones/06-claude-code-n8n-mcp.md`).
3. Recuerda los matices: hace falta una API key de n8n (no usuario/contraseña); las credenciales de Gmail/Sheets las enganchas tú a mano; usa una instancia de prueba.

## El prompt para Antigravity (cópialo y pégalo)
Define los tres roles en lenguaje natural; el agente monta los nodos.

---

Construye en mi n8n un workflow multiagente llamado "La redacción" que, a partir de un tema, produzca un artículo corto. Estructura orquestador + 2 subagentes, usando el nodo AI Agent como orquestador y nodos AI Agent Tool como subagentes:

ORQUESTADOR (Editor jefe): recibe el tema (desde un disparador de chat o un formulario). Primero llama al Investigador; cuando tenga los datos, llama al Redactor; al final devuelve el artículo. No hace el trabajo: coordina y ensambla.

SUBAGENTE 1 — Investigador: su trabajo es reunir 5-8 hechos verificables sobre el tema. System prompt: "Eres un investigador riguroso. Reúne 5-8 hechos verificables sobre el tema. No inventes cifras; si dudas, dilo. Devuelve una lista de puntos." Dale una herramienta de búsqueda si está disponible.

SUBAGENTE 2 — Redactor: su trabajo es escribir el artículo con los datos del investigador. System prompt: "Eres un redactor divulgativo. Escribe un artículo de 3-4 párrafos en español usando SOLO los datos que te pasen. Termina con una frase memorable. No investigues por tu cuenta."

Antes de desplegar, valida el workflow. No conectes credenciales OAuth tú; deja indicado dónde debo engancharlas yo. Trabaja sobre mi instancia de prueba.

---

## La traducción (para que veas el patrón)
| Las 6 cosas de cada agente | En n8n |
|---|---|
| Rol + objetivo + contexto | el *system prompt* del nodo AI Agent |
| Herramientas | tools conectadas al nodo |
| Quién coordina | el AI Agent orquestador + nodos AI Agent Tool |
| Qué devuelve | la salida del nodo |

## Hecho cuando
Antigravity deja el workflow montado en tu n8n; lo abres, conectas tus credenciales, lo ejecutas con un tema y obtienes un artículo.

⚠️ Sensible a versión (n8n, n8n-mcp, Antigravity). Verifica antes de ejecutar. Material AVANZADO para casa.
