# Chuleta de comandos — Claude Code y Antigravity (trabajo en local)

> Para tener a mano mientras trasteas en tu ordenador.
> ⚠️ **Verificado a jun-2026, MUY sensible a versión.** Los comandos (sobre todo los de la CLI de Antigravity, que es reciente) cambian rápido. Si algo no responde, gana la documentación oficial:
> Claude Code → https://code.claude.com/docs · Antigravity → https://antigravity.google/docs

## Cómo se invocan las cosas (la idea común)
Las dos herramientas comparten el patrón: escribes **`/`** para ver comandos/skills disponibles y **`@`** para referenciar contexto (ficheros, etc.). Y las **skills se cargan solas** según su descripción; no hace falta invocarlas a mano (aunque puedes hacerlo escribiendo `/`).

---

## Claude Code — comandos principales (slash commands)
Se escriben en el chat de Claude Code:

| Comando | Qué hace |
|---|---|
| `/help` | Lista todos los comandos disponibles |
| `/skills` | Muestra las skills cargadas (de `.claude/skills/`) |
| `/mcp` | Ver y gestionar los servidores MCP conectados |
| `/agents` | Gestionar los subagentes |
| `/init` | Genera el fichero de memoria del proyecto (`CLAUDE.md`) |
| `/clear` | Limpia el contexto de la conversación actual |
| `/model` | Cambia el modelo en uso |
| `/review` | Revisa código |
| `@archivo` | Referencia un fichero concreto en el contexto |

**Skills en Claude Code:** carpeta `.claude/skills/<nombre>/SKILL.md` (por proyecto, viaja en git) o `~/.claude/skills/` (personal). Si creas la carpeta por primera vez, reinicia para que la detecte. Compruébalas con `/skills`.

---

## Antigravity — comandos y referencias principales
Antigravity está sobre el motor de VS Code, así que los atajos de VS Code funcionan. Lo propio de Antigravity:

| Acción | Cómo |
|---|---|
| Ver workflows / skills disponibles | Escribe **`/`** en el chat y selecciona |
| Referenciar contexto | **`@archivo`**, **`@workspace`** |
| Activar un servidor MCP | **`@NombreServidor`** en el chat |
| Modos de conversación | **Planning** (revisas el plan antes) / **Fast** (ediciones rápidas) |
| Configurar MCP | "**…**" → **Manage MCP Servers** → **View raw config** (edita `mcp_config.json`) |
| Reglas globales | Panel **Customizations / User Rules** |

**Skills en Antigravity (app):** se leen de una carpeta estándar; en Antigravity 2.0 el global es `~/.agents/skills/<nombre>/SKILL.md`. Para instalar desde un repo: descarga el repo (o su ZIP) y **copia las carpetas de skills** a ese directorio.

**Skills desde repo con la CLI de Antigravity (`agy`):** la CLI hereda gestión por comandos de Gemini CLI. Patrón (CONFÍRMALO en docs, sintaxis en evolución):
```
agy skills install <url-del-repo-git>          # instala desde un repo
agy skills install <url> --path skills/<sub>   # una subcarpeta concreta del repo
agy skills list                                # ver las cargadas
```

---

## Lo que comparten (el mensaje de la charla)
El **mismo `SKILL.md`** funciona en Claude Code, Antigravity, Cursor, Codex y Gemini CLI: seis herramientas convergieron en el mismo formato. Escribes la skill una vez y sirve en todas. El concepto manda sobre la marca.

> Recordatorio: confirma estos comandos antes de la charla. Las herramientas de agentes cambian de versión en semanas.
