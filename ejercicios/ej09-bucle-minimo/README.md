# EJ-9 — El bucle mínimo desde cero  · (OPCIONAL / para quien disfrute programando)

**Objetivo:** desmitificar. Un agente básico son ~100 líneas; los frameworks añaden comodidad, no magia.

**Modo de uso en clase:** LECTURA GUIADA. No hace falta ejecutarlo para aprender:
1. Abre `bucle_minimo.py` y localiza las tres fases (DECIDIR / ACTUAR / OBSERVAR) — están marcadas.
2. Responde: ¿dónde está el modelo? ¿dónde el harness? ¿quién "aprieta el botón" de las herramientas?
3. ¿Qué pasa si el modelo pide una herramienta que no existe? (búscalo en el código)

**Para ejecutarlo (opcional, requiere clave de API):**
```
pip install anthropic
export ANTHROPIC_API_KEY=tu_clave
python bucle_minimo.py "¿Qué hora es y qué ficheros hay aquí?"
```

⚠️ Escrito contra la API a junio de 2026 — el ponente lo habrá probado el 14/06; si lo usas más adelante y falla, contrasta con https://docs.claude.com

**Referencia más completa:** la carpeta `agents/` de `anthropics/claude-quickstarts` (mini-framework educativo oficial).

**¿Sin clave de API?** Usa la variante local: `variante_ollama.py` (requiere Ollama instalado y un modelo descargado en casa — ver `recursos/sin-coste.md`).

**Juego de predicción (en clase):** antes de ejecutarlo, cada uno apunta cuántas vueltas del bucle y cuántas llamadas a herramienta necesitará el agente. Quien más se acerque, gana. (Y de paso interioriza que el agente DECIDE: nadie lo sabe seguro de antemano.)
