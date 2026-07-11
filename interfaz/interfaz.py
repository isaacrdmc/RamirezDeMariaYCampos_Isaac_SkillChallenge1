

# ^ Sección de la capa de interfaz para el sistema de tareas en consola.
from typing import Callable



# ? Clase para impirmir el menu dentro de la CLI de ejecución:
class Consola:

    # * FUnción principal
    def __init__(self, servicio_tareas) -> None:
        self.servicio_tareas = servicio_tareas


    # * Menú principal del sistema
    def mostrar_menu(self) -> None:
        print("\n===== SISTEMA DE TAREAS =====")
        print("1. Agregar tarea")
        print("2. Ver tareas")
        print("3. Completar tarea")
        print("4. Eliminar tarea")
        print("5. Salir")



    def solicitar_opcion(self) -> str:
        return input("Elige una opción: ").strip()





    # * FUnción para la "C" del CRUD dentro del menu de la CLI:
    def agregar_tarea(self) -> None:
        descripcion = input("Escribe la descripción de la tarea: ")
        try:
            tarea = self.servicio_tareas.agregar_tarea(descripcion)
            print(f"Tarea '{tarea['descripcion']}' agregada correctamente.")
        except ValueError as error:
            print(f"Error: {error}")



    # * FUnción para la "R" del CRUD dentro del menu de la CLI:
    def ver_tareas(self) -> None:
        tareas = self.servicio_tareas.listar_tareas()
        if not tareas:
            print("No hay tareas registradas.")
            return

        print("\n--- Lista de tareas ---")
        for i, tarea in enumerate(tareas, start=1):
            estado = "✔ Completada" if tarea["completada"] else "✘ Pendiente"
            print(f"{i}. {tarea['descripcion']} - {estado}")




    # * FUnción para la "U" del CRUD dentro del menu de la CLI:
    def completar_tarea(self) -> None:
        self.ver_tareas()
        try:
            numero = int(input("\nIngresa el número de la tarea a completar: "))
            tarea = self.servicio_tareas.completar_tarea(numero)
            print(f"Tarea '{tarea['descripcion']}' marcada como completada.")
        except ValueError as error:
            print(f"Error: {error}")
        except IndexError as error:
            print(f"Error: {error}")




    # * FUnción para la "D" del CRUD dentro del menu de la CLI:
    def eliminar_tarea(self) -> None:
        self.ver_tareas()
        try:
            numero = int(input("\nIngresa el número de la tarea a eliminar: "))
            tarea = self.servicio_tareas.eliminar_tarea(numero)
            print(f"Tarea '{tarea['descripcion']}' eliminada.")
        except ValueError as error:
            print(f"Error: {error}")
        except IndexError as error:
            print(f"Error: {error}")




    # * *******************************************************************************************
    # ? Sección del bucle donde se ciclara el menú todo el tiempo hasta que el programa se detenga:
    # * *******************************************************************************************
    def ejecutar(self) -> None:
        while True:
            self.mostrar_menu()
            opcion = self.solicitar_opcion()

            if opcion == "1":
                self.agregar_tarea()
            elif opcion == "2":
                self.ver_tareas()
            elif opcion == "3":
                self.completar_tarea()
            elif opcion == "4":
                self.eliminar_tarea()
            elif opcion == "5":
                print("¡Hasta luego!")
                break
            else:
                print("Opción no válida, intenta de nuevo.")
