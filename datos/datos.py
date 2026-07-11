# ^ Sección de la capa de datos para el sistema de tareas.

# ? Clase para gestionar la colección de las tareas
class GestorTareas:

    # * Funcion principal:
    def __init__(self):
        self.tareas = []

    # * Funcion "C" del CRUD
    def agregar_tarea(self, descripcion):
        if not descripcion.strip():
            raise ValueError("La descripción no puede estar vacía.")

        tarea = {"descripcion": descripcion.strip(), "completada": False}
        self.tareas.append(tarea)
        return tarea

    # * Funcion "R" del CRUD
    def obtener_tareas(self):
        return self.tareas

    # * Funcion "U" del CRUD
    def completar_tarea(self, indice):
        tarea = self._obtener_tarea(indice)
        tarea["completada"] = True
        return tarea

    # * Funcion "R"(UNica) del CRUD
    def _obtener_tarea(self, indice):
        if indice < 0 or indice >= len(self.tareas):
            raise IndexError("Número de tarea fuera de rango.")
        return self.tareas[indice]

    # * Funcion "D" del CRUD
    def eliminar_tarea(self, indice):
        return self.tareas.pop(indice)