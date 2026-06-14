# Chuleta: ficheros de configuración de los agentes de programación

> Comparativa de dónde guarda cada herramienta sus ficheros fundamentales.
> ⚠️ **Verificado en docs oficiales (junio 2026) — sensible a versión.** Si algo no cuadra, gana la documentación oficial (enlaces abajo).
> Idea clave: las tres comparten el MISMO patrón mental (instrucciones + subagentes + skills + comandos). Solo cambia dónde se guarda cada cosa. Eso es exactamente la lección del EJ-8.

## Tabla comparativa

| Qué hace | Claude Code | OpenCode | Antigravity |
|---|---|---|---|
| **Instrucciones del proyecto** (scaffolding) | `CLAUDE.md` (raíz del proyecto) | `AGENTS.md` (lo genera `/init`) | `AGENTS.md` en la raíz, **o** panel Customizations → Rules (`.agents/rules/`) |
| **Subagentes** | ficheros en `.claude/agents/*.md` | ficheros en `.opencode/agent/*.md` *(ojo: algunas versiones usan `agents/` en plural)* o dentro de `opencode.json` | subagentes integrados; skills/rules para especializar |
| **Skills** | Agent Skills (recursos cargados bajo demanda) | carpeta `skills/` | `.agents/skills/` con `SKILL.md` (frontmatter name + description) |
| **Comandos / flujos** | slash commands + hooks | `.opencode/command/*.md` (se invocan con `/nombre`) | Workflows (Markdown, se invocan con `/nombre`) |
| **Configuración general / MCP** | ajustes + configuración de MCP | `opencode.json` (modelos, MCP, permisos) | Customizations + configuración de MCP |

## Lo que comparten (el patrón mental)
- **Instrucciones en Markdown**: un fichero de texto plano define el comportamiento. `AGENTS.md` es un estándar que leen varias herramientas (OpenCode, Antigravity, Cursor…); `CLAUDE.md` es la variante de Claude Code.
- **Subagentes como ficheros**: cada subagente es un Markdown con su descripción y permisos.
- **Skills como conocimiento bajo demanda**: paquetes que se cargan solo cuando la tarea encaja.
- **Comandos/flujos reutilizables**: prompts guardados que se disparan con `/`.
- **Todo es texto plano y versionable**: puedes meterlo en git y compartirlo con tu equipo.

## Fuentes oficiales (verifícalas antes de la charla)
- Claude Code — subagentes: https://code.claude.com/docs/en/sub-agents · docs: https://code.claude.com/docs
- OpenCode — agentes: https://opencode.ai/docs/agents/ · config: https://opencode.ai/docs/config/ · comandos: https://opencode.ai/docs/commands/
- Antigravity — rules y workflows: https://antigravity.google/docs/rules-workflows · skills (codelab): https://codelabs.developers.google.com/getting-started-with-antigravity-skills
