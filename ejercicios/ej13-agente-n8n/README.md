# EJ-13 — Tu primer agente en n8n (para casa)

**Encargo:** replicar el agente n8n de la demo: un nodo AI Agent con modelo, memoria y al menos UNA herramienta real, respondiendo en el chat.

**Objetivo de aprendizaje:** el mismo concepto de toda la charla (agente = modelo + memoria + herramientas) en una plataforma visual sin código. Y de paso: n8n habla MCP en las dos direcciones.

**Pasos:**
1. Crea una cuenta gratuita en n8n Cloud (n8n.io) — o autoaloja si te atreves.
2. Workflow nuevo → añade el nodo **AI Agent**.
3. Conéctale sus tres enchufes:
   - **Chat Model**: el proveedor que tengas (OpenAI, Anthropic, Gemini…) con tu credencial.
   - **Memory**: el nodo de memoria simple.
   - **Tools**: empieza con una sencilla (Wikipedia o calculadora) y luego una de vida real (Calendario, Gmail…).
4. Añade el disparador de **Chat** y habla con tu agente: pídele algo que REQUIERA la herramienta y mira cómo la invoca.
5. (Avanzado, lo de la demo) Explora los nodos **MCP Client Tool** (tu agente n8n usa servidores MCP externos) y **MCP Server Trigger** (n8n expone sus herramientas a agentes externos como Claude). Docs: docs.n8n.io.

**Plantilla:** `plantilla-agente.json` en esta carpeta — el workflow EXACTO de la demo, exportado y probado por el ponente el 14/06 (igual que el requirements del EJ-10). Impórtalo desde el menú de n8n y solo tendrás que poner tu credencial de modelo.

**Errores típicos:** olvidar la credencial del modelo (el agente no arranca); preguntar algo que no necesita la herramienta (y concluir mal que "no funciona").

**Hecho cuando:** en el log de ejecución se ve al agente INVOCANDO la herramienta, no solo respondiendo de memoria.

⚠️ Interfaz sensible a versión: si algo no cuadra, manda la documentación oficial (docs.n8n.io).
