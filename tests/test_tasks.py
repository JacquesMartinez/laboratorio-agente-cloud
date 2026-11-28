import unittest
from tasks import agregar_tarea, completar_tarea, eliminar_tarea, pendientes


class TestTasks(unittest.TestCase):
    def test_agregar_tarea(self):
        tareas = []
        tarea = agregar_tarea(tareas, "Leer documentación")
        self.assertEqual(tarea["titulo"], "Leer documentación")
        self.assertFalse(tarea["completada"])

    def test_completar_tarea(self):
        tareas = []
        agregar_tarea(tareas, "Practicar")
        completar_tarea(tareas, 1)
        self.assertEqual(pendientes(tareas), [])

    def test_categoria_valida(self):
        tareas = []
        tarea = agregar_tarea(tareas, "Estudiar", "  Estudio ")
        self.assertEqual(tarea["categoria"], "Estudio")

    def test_categoria_vacia(self):
        tareas = []
        with self.assertRaises(ValueError):
            agregar_tarea(tareas, "Estudiar", "   ")
        self.assertEqual(tareas, [])

    def test_filtrar_pendientes_por_categoria(self):
        tareas = []
        agregar_tarea(tareas, "A", "Estudio")
        agregar_tarea(tareas, "B", "Trabajo")
        agregar_tarea(tareas, "C", "Estudio")
        completar_tarea(tareas, 3)
        resultado = pendientes(tareas, "ESTUDIO")
        self.assertEqual([t["titulo"] for t in resultado], ["A"])
        self.assertEqual(len(pendientes(tareas)), 2)
        self.assertEqual(pendientes(tareas, "otra"), [])

    def test_filtrar_categoria_inexistente_devuelve_lista_vacia(self):
        tareas = []
        agregar_tarea(tareas, "A", "Estudio")
        agregar_tarea(tareas, "B", "Trabajo")
        self.assertEqual(pendientes(tareas, "Inexistente"), [])

    def test_eliminar_tarea_existente(self):
        tareas = []
        agregar_tarea(tareas, "A", "Estudio")
        b = agregar_tarea(tareas, "B", "Trabajo")
        agregar_tarea(tareas, "C", "Estudio")
        eliminada = eliminar_tarea(tareas, 2)
        self.assertIs(eliminada, b)
        self.assertEqual([t["id"] for t in tareas], [1, 3])
        self.assertEqual([t["titulo"] for t in tareas], ["A", "C"])
        self.assertFalse(any(t["completada"] for t in tareas))

    def test_eliminar_tarea_inexistente(self):
        tareas = []
        agregar_tarea(tareas, "A")
        with self.assertRaises(ValueError) as ctx:
            eliminar_tarea(tareas, 99)
        self.assertEqual(str(ctx.exception), "Tarea no encontrada")
        self.assertEqual(len(tareas), 1)


if __name__ == "__main__":
    unittest.main()
