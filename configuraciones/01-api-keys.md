# 01 · Conectar tu agente a un proveedor (API key)

**Idea:** el cerebro vive en los servidores del proveedor. Una **API key** te identifica y por ella se te factura por uso (tokens). Tres pasos: conseguir la key → guardarla → usarla.

## Qué es una API key
Una cadena secreta tipo `sk-...`. Es como una contraseña de pago: **no la compartas, no la subas a GitHub**. Por eso el `.gitignore` del repo excluye `.env`.

## Paso 1 — Conseguir la key (elige proveedor)
- **OpenAI:** platform.openai.com → inicia sesión → API keys → "Create new secret key". Requiere saldo/método de pago.
- **Anthropic (Claude):** console.anthropic.com → API keys → "Create Key". Requiere créditos.
- **Google (Gemini):** aistudio.google.com → "Get API key". Tiene nivel gratuito de prueba (verifica condiciones vigentes).

Copia la key al crearla: normalmente solo se muestra una vez.

## Paso 2 — Guardarla de forma segura
No la pegues en el código. Guárdala en una variable de entorno o en un fichero `.env` (que NO se sube):

```
# fichero .env (en la raíz de tu proyecto, NUNCA en git)
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
GEMINI_API_KEY=...
```

En tu agente de programación (Claude Code, OpenCode, Antigravity) la key se configura en sus ajustes/variables; sigue su documentación. Suele bastar con tener la variable de entorno definida.

## Paso 3 — Elegir el modelo
Cada proveedor tiene varios modelos (más caro/capaz vs. más barato/rápido). Empieza por uno capaz para asegurar calidad y baja a uno barato donde puedas (lección de "coste" del cierre).

## Comprobación
Pide a tu agente algo sencillo. Si responde, la conexión funciona. Si da error de autenticación → revisa que la variable esté bien escrita y la key activa.

## Docs oficiales (verifica versión)
- OpenAI: https://platform.openai.com/docs
- Anthropic: https://docs.claude.com
- Gemini: https://ai.google.dev/gemini-api/docs
