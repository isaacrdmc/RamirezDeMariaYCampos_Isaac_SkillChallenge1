# ^ Sección para la capa de negocio para las operaciones de tareas
from datos.datos import GestorTareas


# ? Clase que expone las funciónes actuando como el nexo entre las funciones de los datos 
class ServicioTareas:

    # ? Función prinicpal para poder utilizar las funciónes de la clase de los datos con las operaciones CRrUD
    def __init__(self):
        self.gestor = GestorTareas()

    
        """
        ? Funciones que mandan a llamar a las funciones CRUD del arcchivo de los datos:
        """
    
    def agregar_tarea(self, descripcion):
        return self.gestor.agregar_tarea(descripcion)

    def listar_tareas(self):
        return self.gestor.obtener_tareas()

    def completar_tarea(self, numero):
        if not isinstance(numero, int) or numero < 1:
            raise ValueError("El número de tarea debe ser un entero positivo.")
        indice = numero - 1
        return self.gestor.completar_tarea(indice)

    def eliminar_tarea(self, numero):
        if not isinstance(numero, int) or numero < 1:
            raise ValueError("El número de tarea debe ser un entero positivo.")
        indice = numero - 1
        return self.gestor.eliminar_tarea(indice)