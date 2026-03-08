import tareas as gestor
import os

# Nombre del archivo donde se guardarán las tareas
ARCHIVO_TAREAS = os.path.join("data", "tareas.txt")

def mostrar_menu():
    """Muestra el menú de opciones al usuario."""
    print("\n--- Gestor de Tareas ---")
    print("1. Ver tareas")
    print("2. Agregar tarea")
    print("3. Salir")
    print("------------------------")

def main():
    """Función principal de la aplicación."""
    # Asegura que el directorio data exista
    if not os.path.exists("data"):
        os.makedirs("data")
        
    lista_de_tareas = gestor.cargar_tareas(ARCHIVO_TAREAS)

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == '1':
            gestor.mostrar_tareas(lista_de_tareas)
        elif opcion == '2':
            descripcion = input("Ingrese la descripción de la nueva tarea: ")
            gestor.agregar_tarea(lista_de_tareas, descripcion)
            gestor.guardar_tareas(ARCHIVO_TAREAS, lista_de_tareas)
        elif opcion == '3':
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida. Por favor, intente de nuevo.")

if __name__ == "__main__":
    main()