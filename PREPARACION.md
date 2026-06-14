# Preparación previa (haz esto ANTES de la charla — ~15 min)

## 1. Trae un portátil
Con permisos para instalar software y conexión a internet (habrá wifi, pero si puedes compartir datos móviles como plan B, mejor).

## 2. Instala UNA herramienta de agente (elige una)

**Opción A — OpenCode** (open source, multi-proveedor) → instrucciones en https://opencode.ai/docs/
**Opción B — Claude Code** (Anthropic; requiere plan de pago o crédito de API) → instrucciones en https://code.claude.com/docs
**Opción C — Google Antigravity** (preview con cuota gratuita para cuentas Gmail personales) → app de escritorio; empieza por el codelab oficial: https://codelabs.developers.google.com/getting-started-google-antigravity

> Sigue SIEMPRE las instrucciones de instalación de la documentación oficial (cambian a menudo); las URLs de arriba son las oficiales.

## 3. Test de humo
Abre la herramienta en una carpeta cualquiera y pídele: *"Di hola y dime qué herramientas tienes disponibles"*. Si responde, estás listo/a.

## 4. (Opcional, para EJ-9 y EJ-10) Modelo: tres opciones
Para ejecutar el bucle mínimo y el ejercicio de framework necesitas acceso a un modelo. Elige UNA:
- **a) Clave de API** de un proveedor (p. ej. Anthropic u OpenAI) — la vía más fiable.
- **b) Ollama (local, sin clave y gratis):** instala https://ollama.com y descarga EN CASA un modelo con soporte de herramientas (`ollama pull <modelo>`; son varios GB — no lo dejes para la wifi del aula). Detalles en `recursos/sin-coste.md`.
- **c) Hugging Face (sin descargar):** cuenta gratuita + token de acceso; free tier limitado. Detalles en `recursos/sin-coste.md`.

No es imprescindible: estos ejercicios también se pueden seguir en modo lectura o en parejas.

## 5. Descarga este repositorio
**¿Nunca has usado GitHub?** No pasa nada: sigue la mini-guía `recursos/github-basico.md` (resumen: botón verde **Code → Download ZIP**, descomprimir, listo; no hace falta cuenta).
Si ya usas Git: `git clone https://github.com/jumarfradev/charla-agentes-ia.git`.

## ¿Problemas?
Apunta el error y tráelo: los primeros 10 minutos de la parte práctica son para rescatar instalaciones.
