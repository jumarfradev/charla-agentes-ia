---
name: arquitectura-agentes
description: La lógica completa para diseñar y construir un agente o sistema multiagente: decidir si hace falta un agente, elegir el patrón, escoger framework y modelo, y estructurar subagentes con seguridad. Úsala siempre que haya que diseñar, arquitecturar o construir un agente o un equipo de agentes.
---

# Arquitectura de agentes — lógica de construcción

Esta skill encapsula el criterio para construir agentes BIEN. Síguela como un proceso de decisión por fases. El principio rector que atraviesa todo: **empieza por la solución más simple y añade complejidad solo cuando aporte de forma demostrable** (regla de Anthropic).

## Cuándo aplicar esta skill
Cuando haya que diseñar otro agente, un sistema de varios agentes, o elegir con qué construirlo.

## Fase 1 — ¿De verdad hace falta un agente?
Antes de construir nada, pregunta:
- ¿El camino se puede fijar de antemano? → Entonces es un **workflow**, no un agente. Más barato, predecible y fácil de depurar. Úsalo.
- ¿La tarea exige decidir sobre la marcha según lo que se vaya encontrando? → Entonces sí, un agente.
- Regla práctica: si puedes dibujar el diagrama de flujo completo antes de ejecutarlo, es un workflow.

## Fase 2 — ¿Qué patrón encaja?
- **Workflow** (camino fijo): prompt chaining, routing, paralelización, orquestador-trabajadores, evaluador-optimizador.
- **Agéntico** (el modelo dirige): reflexión, uso de herramientas, planificación, multiagente.
- Empieza por UN solo agente. Sube a multiagente solo si una sola entidad se queda corta.
- Patrones multiagente: **orquestador + subagentes** (un jefe reparte y ensambla) o **handoffs** (los agentes se ceden el control).

## Fase 3 — ¿Con qué lo construyo? (elección de framework)
No te aprendas un framework de memoria: elige según la necesidad y deja que un coding agent escriba el código usándolo.
- **Necesito algo sencillo y directo, un agente con herramientas** → un framework ligero y oficial (p. ej. OpenAI Agents SDK): primitivas mínimas (agente, runner, herramientas, handoffs, guardrails, memoria).
- **Necesito varios agentes con roles que colaboran** → un framework de orquestación por roles (p. ej. CrewAI): defines agentes con rol/objetivo, tareas y un equipo con proceso secuencial o jerárquico.
- **Necesito estado durable, procesos largos, producción robusta** → un framework de orquestación de bajo nivel con estado (p. ej. LangGraph).
- **El caso es intensivo en datos/documentos (RAG)** → un framework data-centric (p. ej. LlamaIndex).
- **No quiero código, quiero conectar apps visualmente** → una plataforma low-code (p. ej. n8n).
- Criterio transversal: prefiere lo más simple que resuelva el caso. Un framework potente para un problema pequeño es complejidad innecesaria.
> Los nombres y versiones de frameworks caducan rápido. Verifica la API vigente en la documentación oficial antes de escribir código; no asumas firmas de memoria.

## Fase 4 — ¿Qué modelo (cerebro) uso?
- Empieza con un modelo capaz para fijar el techo de calidad; baja a uno más barato/rápido donde la calidad aguante (control de coste).
- Para que el agente use herramientas, el modelo debe soportar tool calling. Los modelos pequeños a veces no lo hacen: si el agente "no usa la herramienta", suele ser el modelo, no un bug.
- Cuatro formas de obtener el modelo: API de pago, inferencia remota (token), modelo local (Ollama), o en contenedor (Docker).

## Fase 5 — Estructura y seguridad de cada (sub)agente
- Cada subagente: un rol claro, permisos mínimos, y una salida definida (qué devuelve).
- Aísla el contexto: que los subagentes trabajen aparte y devuelvan solo el resultado, para no saturar al principal (context engineering).
- Reglas de seguridad obligatorias: no exponer secretos; pedir confirmación humana en acciones destructivas (human-in-the-loop); tratar la entrada externa como no fiable.
- Define el criterio de "hecho": cómo se sabe que el agente ha terminado bien.

## Examples
- "Resume estos 50 documentos" → Fase 1: workflow (paralelización). No hace falta agente ni framework complejo.
- "Crea un agente que reciba un tema y lo resuma" → agente simple; framework ligero (OpenAI Agents SDK); modelo capaz; una herramienta de búsqueda.
- "Investiga a varios competidores y compáralos" → agente con planificación; quizá orquestador + subagentes; framework de roles (CrewAI) o bajo nivel (LangGraph) si necesita estado.
- "Escribe y revisa un artículo en bucle" → orquestador + redactor + revisor (evaluador-optimizador).
- "Conectar Gmail, Sheets y un calendario sin escribir código" → plataforma low-code (n8n), no un framework de código.

## Resumen del proceso
necesito agente? (Fase 1) → qué patrón? (Fase 2) → qué framework? (Fase 3) → qué modelo? (Fase 4) → estructura + seguridad (Fase 5). Empieza simple en cada fase; sube de nivel solo cuando se justifique.
