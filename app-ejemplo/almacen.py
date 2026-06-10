"""Almacenamiento de tareas en un fichero JSON. Sin dependencias externas."""
import json
from pathlib import Path

FICHERO = Path(__file__).parent / "tareas.json"


def cargar() -> list[dict]:
    """Carga la lista de tareas desde el fichero (lista vacía si no existe)."""
    if not FICHERO.exists():
        return []
    return json.loads(FICHERO.read_text(encoding="utf-8"))


def guardar(tareas: list[dict]) -> None:
    """Guarda la lista de tareas en el fichero."""
    FICHERO.write_text(json.dumps(tareas, ensure_ascii=False, indent=2), encoding="utf-8")
