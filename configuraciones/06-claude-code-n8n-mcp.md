# 06 · Construir automatizaciones de n8n hablando (Claude Code + n8n por MCP)

**La idea (el wow):** en lugar de arrastrar cajas en n8n, le describes a tu agente de programación lo que quieres y él **construye el workflow de n8n por ti**, vía MCP. "Créame un workflow que, cuando llegue un email, lo resuma y lo guarde en una hoja de cálculo" → el agente lo monta y lo despliega.

> ⚠️ Verificado a jun-2026 pero MUY sensible a versión. El puente es el proyecto open-source **n8n-mcp**. Pruébalo antes de depender de ello; gana la documentación oficial.

## Requisitos
1. Una instancia de n8n funcionando (guía 05: nube o local).
2. Claude Code instalado (o otro agente cliente MCP).

## Los DOS modos (no te confundas)
- **Modo 1 (solo docs):** si conectas el MCP **sin** API key, el agente puede generar y validar el JSON del workflow, pero NO toca tu n8n. Útil para aprender.
- **Modo 2 (instancia viva):** con tu **API key de n8n**, el agente crea y despliega workflows en tu instancia de verdad. Este es el que da el "wow".

## Paso 1 — Genera tu API key de n8n
En n8n: Settings → n8n API → "Create an API key". Cópiala.
> OJO: es una **API key**, no tu usuario/contraseña de la cuenta. Es lo que da acceso de lectura/escritura a tu instancia.

## Paso 2 — Conecta el servidor MCP de n8n a Claude Code
Añade el servidor `n8n-mcp` a la configuración MCP de Claude Code, indicándole la URL de tu instancia (p. ej. http://localhost:5678) y tu API key. Sigue el README del proyecto para los parámetros exactos (cambian entre versiones).
- Repo: https://github.com/czlonkowski/n8n-mcp (busca "n8n-mcp" si la URL ha cambiado)
- Comprueba la conexión en Claude Code con `/mcp`: deben aparecer las herramientas de n8n.

## Paso 3 — Construye hablando
Describe el workflow en un párrafo claro: **disparador** (qué lo inicia), **fuente de datos**, **transformaciones**, **salida** y **frecuencia**. El agente monta el JSON, lo valida y lo despliega en tu instancia. Ábrelo en n8n y verás el grafo real.

## ⚠️ Lo que el agente NO hace (por diseño)
- **No crea tus credenciales OAuth** (Gmail, Sheets, etc.). El agente deja el workflow montado, pero **tú tienes que conectar tus cuentas a mano** en n8n. Es por seguridad.
- **No lo uses sobre workflows de producción.** Usa una instancia de prueba: la lógica generada por IA puede tener errores.

## Con Antigravity (verificado)
Funciona igual: Antigravity es cliente MCP y el repo oficial n8n-mcp tiene guía propia para él.
1. En Antigravity: "…" (arriba del panel del agente) → Manage MCP Servers → View raw config.
2. Pega la configuración del servidor n8n-mcp en `mcp_config.json` (en Windows suele estar en `C:\\Users\\<usuario>\\.gemini\\antigravity\\mcp_config.json`).
3. Refresca: deben aparecer las herramientas de n8n (buscar, ejecutar, crear workflows…).
4. **Recomendado:** crea un `AGENTS.md` en la raíz del proyecto con instrucciones del tipo "eres experto en n8n; diseña, construye y valida workflows con las herramientas de n8n-MCP". Es el mismo fichero de instrucciones estándar que usaste en el EJ-3.
5. Variables clave para estabilidad (según el repo): `MCP_MODE: "stdio"` y `DISABLE_CONSOLE_OUTPUT: "true"`.

## La progresión (tu hilo de la charla)
1. **Conectar** Antigravity ↔ n8n por MCP.
2. **Generar** automatizaciones describiéndolas en lenguaje natural (Antigravity escribe el JSON y lo despliega).
3. **Dockerizar** n8n (guía 05) para que sea tuyo, local y portable.

## Docs / fuentes
- n8n-mcp (repo): https://github.com/czlonkowski/n8n-mcp
- n8n MCP oficial: https://docs.n8n.io (nodos MCP Server Trigger y MCP Client Tool)
