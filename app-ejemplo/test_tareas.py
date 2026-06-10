"""Tests básicos del gestor de tareas. Ejecutar con: python test_tareas.py"""
import tempfile
from pathlib import Path

import almacen


def _con_fichero_temporal(funcion):
    original = almacen.FICHERO
    with tempfile.TemporaryDirectory() as d:
        almacen.FICHERO = Path(d) / "tareas.json"
        try:
            funcion()
        finally:
            almacen.FICHERO = original


def test_anadir_y_listar():
    def caso():
        import tareas
        tareas.anadir("Probar la app")
        lineas = tareas.listar()
        assert any("Probar la app" in linea for linea in lineas)
    _con_fichero_temporal(caso)


def test_completar():
    def caso():
        import tareas
        nueva = tareas.anadir("Tarea a completar")
        assert tareas.completar(nueva["id"]) is True
    _con_fichero_temporal(caso)


if __name__ == "__main__":
    test_anadir_y_listar()
    test_completar()
    print("Todos los tests pasan.")
