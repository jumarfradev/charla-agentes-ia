# Chuleta de 1 página

## La ecuación
**Agente = Modelo + Harness** — el modelo decide; el harness ejecuta y decide cuándo parar.

## El bucle
**Decidir → Actuar (herramienta) → Observar (ground truth) → repetir** hasta resolver (o pedir ayuda).

## La pregunta de diseño
*¿El camino se puede fijar de antemano?* → **Sí**: workflow (más barato, predecible). **No**: agente.

## Los 5 patrones de workflow (Anthropic)
chaining · routing · parallelization (sectioning/voting) · orchestrator-workers · evaluator-optimizer

## Los 4 patrones agénticos (Ng)
reflexión · uso de herramientas · planificación · multiagente

## Las 5 ideas para llevarse a casa
1. Agente = Modelo + Harness
2. El bucle: decidir → actuar → observar → repetir
3. **Empieza simple**; añade complejidad solo si aporta
4. **MCP** conecta agentes y herramientas de forma estándar
5. El **contexto es finito**: cúralo (context engineering)

## Seguridad en 3 líneas
Toda entrada de herramientas es **no fiable** (inyección de prompt existe) · human-in-the-loop en acciones críticas · audita servidores MCP y fija versiones.

## Y siempre
Los conceptos duran; **las versiones caducan** → documentación oficial.
