"""EJ-9 (variante) — El mismo bucle mínimo, pero con un modelo LOCAL vía Ollama.

SIN CLAVE DE API: Ollama corre en tu máquina y expone un endpoint compatible
con la API de OpenAI en http://localhost:11434/v1 (la clave es de relleno).

─────────────────────────────────────────────────────────────────────────
ESTADO DE VERIFICACIÓN (protocolo del curso):
- Patrón tomado del blog oficial de Ollama (tool support + OpenAI compatibility),
  vigente a junio de 2026. DEBE PROBARSE antes de la charla.
- Requisitos PREVIOS (hacer en casa, la descarga son varios GB):
    1. Instalar Ollama: https://ollama.com
    2. Descargar un modelo CON soporte de herramientas (consulta la lista
       en ollama.com; ejemplo histórico: llama3.1): `ollama pull <modelo>`
    3. `pip install openai`
- AVISO PEDAGÓGICO: los modelos locales pequeños fallan en tool calling más
  que los modelos de frontera. Si el agente "no usa la herramienta", no es
  un bug tuyo: es el modelo. Esa TAMBIÉN es una lección del curso.
─────────────────────────────────────────────────────────────────────────

Uso:
    python variante_ollama.py "¿Qué hora es?"
"""
import json
import os
import sys
from datetime import datetime

from openai import OpenAI

# El "truco": el SDK de OpenAI apuntando a tu máquina. La clave es de relleno.
cliente = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
MODELO = os.environ.get("MODELO_LOCAL", "llama3.1")  # ← pon el que hayas descargado

HERRAMIENTAS = [
    {
        "type": "function",
        "function": {
            "name": "obtener_hora",
            "description": "Devuelve la fecha y hora actual del sistema.",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    }
]


def ejecutar_herramienta(nombre: str, argumentos: dict) -> str:
    if nombre == "obtener_hora":
        return datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    return f"ERROR: herramienta desconocida '{nombre}'"


def bucle_agente(tarea: str, max_pasos: int = 6) -> str:
    mensajes = [{"role": "user", "content": tarea}]

    for paso in range(1, max_pasos + 1):
        # ── DECIDIR
        respuesta = cliente.chat.completions.create(
            model=MODELO, messages=mensajes, tools=HERRAMIENTAS
        )
        eleccion = respuesta.choices[0]

        if not eleccion.message.tool_calls:
            # SALIDA: el modelo da la tarea por resuelta.
            print(f"\n[paso {paso}] El agente termina y responde.")
            return eleccion.message.content or "(respuesta vacía)"

        # ── ACTUAR
        mensajes.append(eleccion.message)
        for llamada in eleccion.message.tool_calls:
            argumentos = json.loads(llamada.function.arguments or "{}")
            print(f"[paso {paso}] DECIDE usar: {llamada.function.name}({argumentos})")
            salida = ejecutar_herramienta(llamada.function.name, argumentos)
            print(f"[paso {paso}] OBSERVA: {salida}")
            # ── OBSERVAR: el resultado vuelve al contexto
            mensajes.append(
                {"role": "tool", "tool_call_id": llamada.id, "content": salida}
            )

    return "Límite de pasos alcanzado sin terminar."


if __name__ == "__main__":
    tarea = sys.argv[1] if len(sys.argv) > 1 else "¿Qué hora es?"
    print(f"TAREA: {tarea}  (modelo local: {MODELO})")
    print("=" * 60)
    print("\nRESPUESTA FINAL:\n" + bucle_agente(tarea))
