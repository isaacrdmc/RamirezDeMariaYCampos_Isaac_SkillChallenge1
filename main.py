
# ? Archivo inicial desde odnde se ejecuta el sistema

# * Imports de los archivos para que el sistema funcione
from interfaz.interfaz import Consola
from logica.logica import ServicioTareas


# * Funcion principal de pyhton desde donde se ejecuta todo el sistema
def main() -> None:

    # ? Nos traemos las clases con todas las funciónes necesarias del sistema:
    servicio_tareas = ServicioTareas()
    consola = Consola(servicio_tareas)
    consola.ejecutar()


if __name__ == "__main__":
    main()
