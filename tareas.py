import os

def cargar_tareas(archivo):
    """Carga las tareas desde un archivo de texto."""
    if not os.path.exists(archivo) or os.path.getsize(archivo) == 0:
        return []
    with open(archivo, 'r', encoding='utf-8') as f:
        tareas = [line.strip() for line in f.readlines()]
    return tareas

def guardar_tareas(archivo, tareas):
    """Guarda la lista de tareas en un archivo de texto."""
    # Asegurarse de que el directorio exista
    os.makedirs(os.path.dirname(archivo), exist_ok=True)
    with open(archivo, 'w', encoding='utf-8') as f:
        for tarea in tareas:
            f.write(f"{tarea}\n")

def agregar_tarea(tareas, descripcion):
    """Agrega una nueva tarea a la lista."""
    tareas.append(descripcion)
    print(f"\n[+] Tarea '{descripcion}' agregada.")

def mostrar_tareas(tareas):
    """Muestra todas las tareas registradas."""
    print("\n--- Lista de Tareas ---")
    if not tareas:
        print("No hay tareas registradas.")
    for i, tarea in enumerate(tareas, 1):
        print(f"{i}. {tarea}")
    print("-----------------------\n")