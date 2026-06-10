"""Gestor de tareas por línea de comandos (app de ejemplo de la charla).

Uso:
    python tareas.py anadir "Comprar pan"
    python tareas.py listar
    python tareas.py completar 1
"""
import sys

import almacen
from utilidades import formatear_tarea, contar_pendientes


def anadir(titulo: str) -> dict:
    tareas = almacen.cargar()
    nueva = {"id": len(tareas) + 1, "titulo": titulo, "hecha": False}
    tareas.append(nueva)
    almacen.guardar(tareas)
    return nueva


def listar() -> list[str]:
    tareas = almacen.cargar()
    lineas = [formatear_tarea(t) for t in tareas]
    lineas.append(f"Pendientes: {contar_pendientes(tareas)}")
    return lineas


def completar(id_tarea: int) -> bool:
    tareas = almacen.cargar()
    for t in tareas:
        if t["id"] == id_tarea:
            t["hecha"] = True
            almacen.guardar(tareas)
            return True
    return False


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
    elif sys.argv[1] == "anadir":
        print("Añadida:", anadir(" ".join(sys.argv[2:]))["titulo"])
    elif sys.argv[1] == "listar":
        print("\n".join(listar()))
    elif sys.argv[1] == "completar":
        print("Completada" if completar(int(sys.argv[2])) else "No encontrada")
    else:
        print(__doc__)
