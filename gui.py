import tkinter as tk
from tkinter import messagebox
import os
import tareas as gestor

# Constantes
ARCHIVO_TAREAS = os.path.join("data", "tareas.txt")
TITULO_APP = "Gestor de Tareas Gráfico"

class App:
    def __init__(self, root):
        self.root = root
        self.root.title(TITULO_APP)
        self.root.geometry("500x400") # Tamaño inicial de la ventana

        # Cargar las tareas existentes usando la lógica del otro módulo
        self.lista_de_tareas = gestor.cargar_tareas(ARCHIVO_TAREAS)

        # --- Creación de los Componentes Gráficos (Widgets) ---

        # Frame para la entrada de texto y el botón
        self.frame_entrada = tk.Frame(root, pady=10, padx=10)
        self.frame_entrada.pack(fill=tk.X)

        self.etiqueta_nueva_tarea = tk.Label(self.frame_entrada, text="Tarea:")
        self.etiqueta_nueva_tarea.pack(side=tk.LEFT)

        self.entrada_tarea = tk.Entry(self.frame_entrada)
        self.entrada_tarea.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=5)
        # Permite agregar tarea presionando la tecla "Enter"
        self.entrada_tarea.bind("<Return>", self.agregar_tarea_evento)

        self.boton_agregar = tk.Button(self.frame_entrada, text="Agregar", command=self.agregar_tarea_evento)
        self.boton_agregar.pack(side=tk.LEFT, padx=2)

        self.boton_eliminar = tk.Button(self.frame_entrada, text="Eliminar", command=self.eliminar_tarea_evento, fg="red")
        self.boton_eliminar.pack(side=tk.LEFT, padx=2)

        # Frame para la lista de tareas con scrollbar
        self.frame_lista = tk.Frame(root, padx=10, pady=5)
        self.frame_lista.pack(fill=tk.BOTH, expand=True)

        self.scrollbar = tk.Scrollbar(self.frame_lista)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.listbox_tareas = tk.Listbox(self.frame_lista, yscrollcommand=self.scrollbar.set, selectmode=tk.SINGLE)
        self.listbox_tareas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.scrollbar.config(command=self.listbox_tareas.yview)

        # Barra de estado para mostrar de dónde vienen los datos
        self.barra_estado = tk.Label(root, text=f"Fuente de datos: {ARCHIVO_TAREAS}", bd=1, relief=tk.SUNKEN, anchor=tk.W)
        self.barra_estado.pack(side=tk.BOTTOM, fill=tk.X)

        # Poblar la lista con las tareas iniciales
        self.actualizar_listbox()

    def actualizar_listbox(self):
        """Limpia y actualiza el Listbox con las tareas actuales."""
        self.listbox_tareas.delete(0, tk.END)
        for tarea in self.lista_de_tareas:
            self.listbox_tareas.insert(tk.END, tarea)

    def agregar_tarea_evento(self, event=None):
        """Maneja el evento de agregar una nueva tarea."""
        descripcion = self.entrada_tarea.get().strip()
        if not descripcion:
            messagebox.showwarning("Campo Vacío", "Por favor, ingrese una descripción para la tarea.")
            return

        self.lista_de_tareas.append(descripcion)
        gestor.guardar_tareas(ARCHIVO_TAREAS, self.lista_de_tareas)
        self.actualizar_listbox()
        self.entrada_tarea.delete(0, tk.END)

    def eliminar_tarea_evento(self):
        """Elimina la tarea seleccionada de la lista y actualiza el archivo."""
        seleccion = self.listbox_tareas.curselection()
        if not seleccion:
            messagebox.showwarning("Aviso", "Selecciona una tarea para eliminar.")
            return

        indice = seleccion[0]
        tarea_eliminada = self.lista_de_tareas.pop(indice)
        gestor.guardar_tareas(ARCHIVO_TAREAS, self.lista_de_tareas)
        self.actualizar_listbox()
        messagebox.showinfo("Info", f"Tarea eliminada: {tarea_eliminada}")

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()
