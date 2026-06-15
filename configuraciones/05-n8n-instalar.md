# 05 · Instalar n8n (nube, local con Docker, o local con npm)

n8n es la plataforma visual de automatización (la "Vía C"). Tres formas de tenerla, de la más fácil a la más manual.

> ⚠️ Comandos verificados a jun-2026, sensibles a versión. Si algo no cuadra, gana https://docs.n8n.io. Pruébalo antes de depender de ello.

## Opción A — n8n Cloud (la fácil, sin instalar nada)
1. Entra en https://n8n.io y crea una cuenta (hay prueba gratuita; verifica condiciones vigentes).
2. Te dan una instancia en la nube lista para usar en el navegador.
3. Ventaja: cero instalación. Inconveniente: requiere registro y la prueba es limitada.

## Opción B — Local con Docker (recomendada para tener n8n "tuyo")
Aprovecha lo que vimos de Docker (guía 04): el contenedor trae n8n con todo dentro, sin ensuciar tu sistema. Con Docker Desktop instalado y abierto:

```
docker run -it --rm --name n8n -p 5678:5678 -v ~/.n8n:/home/node/.n8n docker.n8n.io/n8nio/n8n
```
Qué hace cada pieza:
- `-p 5678:5678` → conecta el puerto del contenedor con tu ordenador (por ahí accederás).
- `-v ~/.n8n:/home/node/.n8n` → **guarda tus workflows** en tu disco para que sobrevivan a reinicios (sin esto, se borran al apagar).
- `docker.n8n.io/n8nio/n8n` → la imagen oficial que se descarga la primera vez.

Luego: abre **http://localhost:5678**, crea tu usuario local y listo. Para apagar: `Ctrl + C` en la terminal (tus workflows quedan guardados).

## Opción C — Local con npm / npx (sin Docker, requiere Node.js)
Si no quieres Docker pero tienes Node.js instalado (versión LTS), puedes correr n8n directamente.

**Paso 1 — Comprueba Node.js:**
```
node --version
```
Si no lo tienes, instálalo desde https://nodejs.org (versión LTS).

**Paso 2 — Arranca n8n.** La forma más rápida, sin instalar nada permanente:
```
npx n8n
```
La primera vez descarga n8n y lo arranca. (Alternativa: instalarlo de forma permanente con `npm install n8n -g` y luego ejecutar `n8n`.)

**Paso 3 — Ábrelo:** en el navegador, ve a **http://localhost:5678** y crea tu usuario local.

**Paso 4 — Para apagarlo:** `Ctrl + C` en la terminal.

- Ventaja: no necesitas Docker, arranque rápido para probar.
- Inconveniente: "ensucia" tu sistema (instala paquetes de Node), mientras que Docker mantiene todo aislado. Por eso, si vas a usarlo de forma habitual, la Opción B es más limpia.

## ¿Cuál elegir para empezar?
- Solo quieres trastear un rato sin instalar nada → **Cloud (A)**.
- Quieres que sea tuyo, gratis y sin límites, y tienes Docker → **local con Docker (B)**.
- No quieres Docker pero tienes Node.js → **local con npm (C)**.

## Después de instalar (las tres opciones)
- Las credenciales de Gmail/Sheets/etc. las conectas TÚ dentro de n8n la primera vez que uses esos nodos.
- Para que un agente (Antigravity/Claude Code) construya workflows en tu n8n por MCP, ve a la guía 06.

## Docs oficiales (verifica versión)
- n8n: https://docs.n8n.io
- Con Docker: https://docs.n8n.io/hosting/installation/docker/
- Con npm: https://docs.n8n.io/hosting/installation/npm/
