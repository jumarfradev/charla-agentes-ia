# Kit de construcción de agentes

¿No sabes qué escribirle a tu agente para empezar? Este kit te da el andamiaje.

Tres piezas, de la más simple a la más potente:

1. **`meta-prompt-constructor.md`** — Pégalo en tu agente (Antigravity, Claude Code, OpenCode) y deja que TE ENTREVISTE para construir un buen fichero de instrucciones. No tienes que saber qué poner: él te pregunta.
2. **`AGENTS.md.plantilla`** — El molde de un buen fichero de instrucciones, con secciones comentadas y huecos para rellenar. Cópialo, renómbralo a `AGENTS.md` (o `CLAUDE.md`) y adáptalo.
3. **`skills-ejemplo/`** — Tres Skills ya hechas (seguridad, estructura de proyectos, arquitectura de agentes (la lógica de construcción completa: patrón → framework → modelo → seguridad)). Conocimiento experto reutilizable que el agente carga cuando la tarea lo pide.

> La historia: el **prompt** te arranca · la **plantilla** te da el molde · las **skills** te dan conocimiento experto reutilizable.

## ¿Qué es cada cosa? (no confundir)
- **Fichero de instrucciones** (`AGENTS.md`/`CLAUDE.md`): las reglas SIEMPRE activas de tu proyecto. El scaffolding.
- **Skill** (`SKILL.md` dentro de una carpeta): conocimiento que el agente carga SOLO cuando la tarea coincide con su descripción. Reutilizable entre proyectos.
- Frase para recordarlo (Anthropic): *MCP conecta al agente con los datos; las Skills le enseñan qué hacer con ellos.*


## Dónde copiar las skills para que la herramienta las "vea"
Cada skill es una CARPETA con un `SKILL.md` dentro (no un único fichero "skills.md"). Copia las carpetas de `skills-ejemplo/` a la ubicación que use tu herramienta:

| Herramienta | Skills del proyecto (viajan en git) | Skills personales (todos tus proyectos) |
|---|---|---|
| Claude Code | `.claude/skills/<nombre>/SKILL.md` | `~/.claude/skills/<nombre>/SKILL.md` |
| OpenCode | `.opencode/skills/<nombre>/SKILL.md` *(verifica en docs)* | según docs |
| Antigravity | `.agents/skills/<nombre>/SKILL.md` | panel Customizations |

No las "llamas" tú a mano: el agente lee la `description` de cada SKILL.md y carga la skill SOLO cuando tu petición coincide. Por eso la descripción es lo más importante.

**Pasos (ejemplo Claude Code, por proyecto):**
1. Copia las carpetas: `cp -r kit-construccion-agentes/skills-ejemplo/* .claude/skills/`
2. Si la carpeta `.claude/skills/` no existía, REINICIA la herramienta (para que empiece a vigilarla).
3. Comprueba que las ve: en Claude Code, `/skills`.
4. Pide algo que encaje con una skill (p. ej. "revisa la seguridad de este agente") y observa cómo la carga.

> ⚠️ Rutas verificadas a jun-2026 (Claude Code y Antigravity en fuente oficial; OpenCode confírmalo en su doc). Sensible a versión.
