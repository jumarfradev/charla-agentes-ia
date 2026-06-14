# 03 · Hugging Face: las dos formas

Hugging Face es "el GitHub de los modelos": millones de modelos publicados, cada uno con su ficha (tamaño, licencia, para qué sirve). Hay DOS maneras de usarlos. La diferencia: **¿dónde piensa el modelo?**

## Forma A — Descargar el modelo (piensa en tu máquina)
Te traes el fichero del modelo y lo ejecutas localmente. Gratis, privado, sin token. Limitado por tu hardware.
- La vía cómoda para agentes es vía **Ollama** (ver guía 02): muchos modelos del Hub se pueden ejecutar con Ollama.
- O con las librerías de Python de HF (`transformers`) si programas en Python.
- Cómo elegir: en huggingface.co/models filtra por tarea y mira el TAMAÑO (¿cabe en tu RAM/GPU?) y la LICENCIA.

## Forma B — Inferencia remota con token (piensa en sus servidores)
No descargas nada. Mandas la petición a HF, que la ejecuta en sus servidores (o de sus socios) y te devuelve la respuesta. API **compatible con OpenAI**.

Pasos:
1. Crea cuenta gratuita en https://huggingface.co
2. Genera un token: Settings → Access Tokens → New token (tipo "Read").
3. Úsalo como API key contra el endpoint de Inference Providers (compatible OpenAI).

> ⚠️ **El crédito gratuito es MUY limitado** (la documentación indica menos de 0,10 $/mes para usuarios free, "subject to change"). Sirve para unas pocas pruebas, NO para trastear toda una tarde. **Para uso libre y gratis, usa Ollama (guía 02).** Verifica el crédito vigente el día de la charla en huggingface.co.

## ¿Cuál elegir?
- Trastear gratis sin límite → **Ollama / descargar (Forma A)**.
- Probar un modelo concreto (incluso enorme) sin descargarlo → **remoto (Forma B)**, con cuentagotas.

## Docs oficiales
- Modelos: https://huggingface.co/models
- Inference Providers: https://huggingface.co/docs/inference-providers
