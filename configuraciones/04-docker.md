# 04 · Docker: contenedores (sin ensuciar tu ordenador)

**Idea:** un **contenedor** es una caja sellada con TODO lo que un programa necesita dentro (programa + dependencias + configuración). Funciona igual en cualquier máquina sin instalar nada en tu sistema. Resuelve el "en mi máquina funciona".

> Analogía: en vez de cocinar en tu cocina (y mancharla), traes un food truck llave en mano. Lo enchufas, funciona, lo apagas y tu cocina queda intacta.

## Paso 1 — Instalar Docker
Descarga **Docker Desktop** de https://www.docker.com/products/docker-desktop (Windows/Mac) o Docker Engine en Linux.

## Paso 2 — Probar que funciona
```
docker run hello-world
```
Si ves un mensaje de bienvenida, Docker está listo.

## ¿Se puede meter el MODELO de IA en un contenedor? SÍ
Tres formas, de fácil a técnica:

**A) Docker Model Runner (la fácil):** integrado en Hugging Face. En la página de un modelo compatible (formato GGUF), elige "Docker Model Runner" como Local App y copia el comando que te da. Descargar y ejecutar un modelo se vuelve tan rutinario como bajar una imagen.

**B) Text Generation Inference (TGI), el servidor oficial de HF:** levanta un contenedor que sirve un modelo con API compatible OpenAI. Patrón (requiere recursos; GPU para modelos grandes):
```
docker run -p 8080:80 \
  -e MODEL_ID=<modelo-de-huggingface> \
  ghcr.io/huggingface/text-generation-inference:latest
```
Luego tu agente le habla en `http://localhost:8080` como si fuera OpenAI.

**C) Tu propio contenedor a medida** con Python + transformers (avanzado; normalmente innecesario).

## ⚠️ El matiz honesto
Docker quita el LÍO de instalar y aísla todo, pero **NO quita la necesidad de hardware**: el modelo sigue corriendo en TU máquina. Un modelo grande no cabe en un portátil normal por mucho Docker que le pongas. Docker resuelve "no quiero ensuciar mi equipo", no "mi equipo es flojo".

## Bonus: Docker Compose = metáfora de multiagente
Con un fichero `docker-compose.yml` levantas VARIOS contenedores a la vez que se hablan entre sí (uno con el modelo, otro con tu agente, otro con una base de datos). Es la imagen perfecta de un sistema multiagente a nivel de infraestructura.

## Docs oficiales
- Docker: https://docs.docker.com
- Docker Model Runner en HF: https://huggingface.co/docs (busca "Local Apps" / "Docker")
- TGI: https://github.com/huggingface/text-generation-inference
