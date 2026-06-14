# 02 · Modelos locales con Ollama (gratis)

**Idea:** descargas el modelo a tu ordenador y corre ahí. Sin clave, sin coste por uso, privado, funciona sin internet (una vez descargado). A cambio: usa tu hardware y los modelos que caben en un portátil normal son pequeños.

## Paso 1 — Instalar Ollama
Descárgalo de https://ollama.com (Windows, Mac, Linux). Instálalo como cualquier programa.

## Paso 2 — Descargar y probar un modelo
En la terminal:
```
ollama run llama3.2
```
La primera vez **descarga** el modelo (varios GB; paciencia). Luego te deja chatear en la terminal. Para salir: `/bye`.

> Elige un modelo PEQUEÑO si tu equipo es modesto. Mira el catálogo en https://ollama.com/library y fíjate en el tamaño.

## Paso 3 — Conectar tu agente a Ollama
Ollama expone una API **compatible con la de OpenAI** en tu propia máquina:
```
URL base:  http://localhost:11434/v1
API key:   ollama   (cualquier texto sirve; es de relleno)
modelo:    el que descargaste, p. ej. llama3.2
```
En tu código o agente, configura esa URL base y esa "key". Como es compatible con OpenAI, el resto es igual que conectar OpenAI.

## ⚠️ Aviso para AGENTES: tool calling
Para que un agente USE herramientas, el modelo debe soportar *tool calling*. Muchos modelos pequeños lo hacen mal o no lo hacen. Si tu agente "no usa la herramienta", probablemente no es un bug: es que el modelo no sabe. Busca modelos que indiquen soporte de herramientas.

## Docs oficiales
- https://ollama.com  ·  https://github.com/ollama/ollama
