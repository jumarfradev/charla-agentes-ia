# 05 · Instalar n8n (nube o en tu ordenador)

n8n es la plataforma visual de automatización (la "Vía C"). Dos formas de tenerla.

## Opción A — n8n Cloud (la fácil, sin instalar nada)
1. Entra en https://n8n.io y crea una cuenta (hay prueba gratuita; verifica condiciones vigentes).
2. Te dan una instancia en la nube lista para usar en el navegador.
3. Ventaja: cero instalación. Inconveniente: requiere registro y la prueba es limitada.

## Opción B — n8n en tu ordenador (local, gratis, con Docker)
Aprovecha lo que vimos de Docker (guía 04). Con Docker instalado, un solo comando levanta n8n en tu máquina:

```
docker run -it --rm --name n8n -p 5678:5678 -v ~/.n8n:/home/node/.n8n docker.n8n.io/n8nio/n8n
```

- Abre el navegador en **http://localhost:5678** y crea tu usuario local.
- El `-v ~/.n8n:/home/node/.n8n` guarda tus workflows entre reinicios (si no, se borran al apagar el contenedor).
- Ventaja: gratis, privado, tuyo. Inconveniente: corre en tu equipo.

> Alternativa sin Docker: `npx n8n` (requiere Node.js) también levanta n8n en localhost:5678. Docker es más limpio porque no ensucia tu sistema (ver guía 04).

## ¿Cuál elegir para empezar?
- Solo quieres trastear un rato → **Cloud** (más rápido de arrancar).
- Quieres que sea tuyo, gratis y sin límites → **local con Docker**.

## Docs oficiales (verifica versión)
- n8n: https://docs.n8n.io
- Instalación con Docker: https://docs.n8n.io/hosting/installation/docker/
