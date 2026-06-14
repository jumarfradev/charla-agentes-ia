---
name: estructura-proyectos
description: Cómo organizar la estructura de carpetas y ficheros de un proyecto de software de forma clara y mantenible. Úsala cuando el agente vaya a crear un proyecto nuevo o reorganizar uno existente.
---

# Estructura de proyectos

## Cuándo aplicar esta skill
Cuando el agente cree un proyecto desde cero o reorganice uno desordenado.

## Guidelines
- Separar el código fuente, los tests, la configuración y la documentación en carpetas distintas.
- Un fichero README en la raíz que explique qué es el proyecto y cómo arrancarlo.
- Un `.gitignore` que excluya secretos (`.env`), dependencias instaladas y ficheros temporales.
- Nombres de carpetas y ficheros descriptivos y consistentes (mismo idioma, mismo estilo).
- No mezclar responsabilidades en un solo fichero gigante: dividir por función.
- Las dependencias declaradas en un fichero (p. ej. requirements.txt / package.json), no instaladas "a mano" sin registrar.

## Examples
- Proyecto Python pequeño: `src/` (código), `tests/` (pruebas), `README.md`, `requirements.txt`, `.gitignore`.
- Antes de crear, preguntar: ¿qué tipo de proyecto y qué tecnología? para elegir la estructura adecuada.
