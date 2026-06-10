"""EJ-9 — El bucle mínimo de un agente, desde cero (sin framework).

Objetivo pedagógico: ver que un agente básico cabe en ~100 líneas.
Las tres fases del bucle están marcadas con comentarios: DECIDIR / ACTUAR / OBSERVAR.

─────────────────────────────────────────────────────────────────────────
ESTADO DE VERIFICACIÓN (protocolo del curso):
- Escrito contra la Messages API de Anthropic a fecha junio de 2026.
- DEBE PROBARSE antes de usarlo en clase: la superficie de la API y los
  identificadores de modelo cambian. Consulta https://docs.claude.com
- Requiere: `pip install anthropic` y la variable de entorno ANTHROPIC_API_KEY.
- El identificador de modelo se lee de la variable MODELO_AGENTE; comprueba
  en la documentación cuál es el vigente.
─────────────────────────────────────────────────────────────────────────

Uso:
    python bucle_minimo.py "¿Qué hora es y qué ficheros hay en esta carpeta?"

Referencia más completa: carpeta `agents/` de github.com/anthropics/claude-quickstarts
(mini-framework educativo oficial) y los notebooks de claude-cookbooks/patterns/agents.
"""
import os
import sys
from datetime import datetime

import anthropic

# El cliente lee ANTHROPIC_API_KEY del entorno automáticamente.
cliente = anthropic.Anthropic()
MODELO = os.environ.get("MODELO_AGENTE", "claude-sonnet-4-6")  # ← verifica el vigente en docs

# ───────────────────────────────────────────────────────────────────────
# 1) LAS HERRAMIENTAS: lo que el agente PUEDE hacer.
#    Fíjate: cada herramienta es (a) una DESCRIPCIÓN que lee el modelo
#    y (b) una FUNCIÓN Python que ejecuta el harness. El modelo nunca
#    ejecuta nada: solo elige.
# ───────────────────────────────────────────────────────────────────────
HERRAMIENTAS = [
    {
        "name": "obtener_hora",
        "description": "Devuelve la fecha y hora actual del sistema.",
        "input_schema": {"type": "object", "properties": {}, "required": []},
    },
    {
        "name": "listar_ficheros",
        "description": "Lista los ficheros del directorio de trabajo actual.",
        "input_schema": {"type": "object", "properties": {}, "required": []},
    },
]


def ejecutar_herramienta(nombre: str, argumentos: dict) -> str:
    """El 'brazo' del harness: ejecuta la herramienta que el modelo pidió."""
    if nombre == "obtener_hora":
        return datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    if nombre == "listar_ficheros":
        return "\n".join(sorted(os.listdir(".")))
    return f"ERROR: herramienta desconocida '{nombre}'"


# ───────────────────────────────────────────────────────────────────────
# 2) EL BUCLE: decidir → actuar → observar → repetir.
#    Esto ES el agente. Todo lo demás (frameworks, coding agents)
#    son versiones más cómodas y robustas de este mismo bucle.
# ───────────────────────────────────────────────────────────────────────
def bucle_agente(tarea: str, max_pasos: int = 8) -> str:
    mensajes = [{"role": "user", "content": tarea}]

    for paso in range(1, max_pasos + 1):
        # ── DECIDIR: el modelo ve el historial y elige (responder o usar herramienta)
        respuesta = cliente.messages.create(
            model=MODELO,
            max_tokens=1024,
            tools=HERRAMIENTAS,
            messages=mensajes,
        )

        # ¿Ha decidido usar herramientas, o ha terminado?
        if respuesta.stop_reason != "tool_use":
            # SALIDA DEL BUCLE: el modelo da la tarea por resuelta.
            texto = "".join(b.text for b in respuesta.content if b.type == "text")
            print(f"\n[paso {paso}] El agente termina y responde.")
            return texto

        # ── ACTUAR: el harness ejecuta cada llamada estructurada que pidió el modelo
        mensajes.append({"role": "assistant", "content": respuesta.content})
        resultados = []
        for bloque in respuesta.content:
            if bloque.type == "tool_use":
                print(f"[paso {paso}] DECIDE usar: {bloque.name}({bloque.input})")
                salida = ejecutar_herramienta(bloque.name, bloque.input)
                print(f"[paso {paso}] OBSERVA: {salida[:80]}...")
                resultados.append(
                    {
                        "type": "tool_result",
                        "tool_use_id": bloque.id,
                        "content": salida,
                    }
                )

        # ── OBSERVAR: el resultado real ("ground truth") vuelve al contexto
        #    y alimenta la siguiente vuelta del bucle.
        mensajes.append({"role": "user", "content": resultados})

    return "Límite de pasos alcanzado sin terminar (sube max_pasos o simplifica la tarea)."


if __name__ == "__main__":
    tarea = sys.argv[1] if len(sys.argv) > 1 else "¿Qué hora es y qué ficheros hay aquí?"
    print(f"TAREA: {tarea}")
    print("=" * 60)
    print("\nRESPUESTA FINAL:\n" + bucle_agente(tarea))
