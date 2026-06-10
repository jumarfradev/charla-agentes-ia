# ¿Se puede hacer todo esto sin pagar? (modelos locales y Hugging Face)

Sí, con matices. Solo EJ-9 y EJ-10 piden modelo; el resto de ejercicios depende de la herramienta que elijas (Antigravity tiene cuota gratuita con cuenta Gmail).

## Vía 1 — Ollama (local): sin clave de verdad
- Instala Ollama (https://ollama.com) y descarga **en casa** un modelo con soporte de herramientas (`ollama pull <modelo>`; la descarga son varios GB — NO lo hagas en la wifi del aula).
- Ollama expone un endpoint **compatible con la API de OpenAI** en `http://localhost:11434/v1` con tool calling; la clave es de relleno. [Fuente: blog oficial de Ollama]
- Para EJ-9: usa `variante_ollama.py`. Para EJ-10: la mayoría de frameworks aceptan un endpoint compatible con OpenAI — pídele a tu coding agent que lo configure así.
- **Expectativas**: los modelos locales pequeños fallan en tool calling más que los grandes. Si tu agente "no coge la herramienta", probablemente no es tu código: es el modelo. También se aprende de eso.
- Ventajas extra: privacidad total (nada sale de tu máquina) y sin coste por token.

## Vía 2 — Hugging Face (remoto): sin pagar, pero CON token
- No descargas nada: usas **Inference Providers** con un **token de HF** (cuenta gratuita; créditos free-tier limitados, luego es de pago). [Fuente: docs oficiales de HF]
- La vía natural es **smolagents** con `InferenceClientModel` (ver el curso gratuito de agentes de HF, en `recursos/enlaces.md`).
- Matiz honesto: esto es "sin pagar dentro del free tier", no "sin credencial".

## ¿Cuál elegir?
- Portátil decente y quieres privacidad/cero coste → **Ollama**.
- Portátil justo o no quieres descargar GB → **Hugging Face** (token gratuito) o **Antigravity** (cuota gratuita).
