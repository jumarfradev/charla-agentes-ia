"""Funciones auxiliares de formato y recuento."""


def formatear_tarea(tarea: dict) -> str:
    """Devuelve una línea legible para una tarea: [x] o [ ] + título."""
    marca = "x" if tarea["hecha"] else " "
    return f"[{marca}] {tarea['id']}. {tarea['titulo']}"


def contar_pendientes(tareas: list[dict]) -> int:
    """Cuenta cuántas tareas quedan pendientes (no hechas)."""
    return sum(1 for t in tareas if t["hecha"])
