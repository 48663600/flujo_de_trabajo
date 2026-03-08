# Gestor de Tareas con Git

## Descripción
Este proyecto es una aplicación simple en Python que permite gestionar una lista de tareas desde consola. Fue desarrollado con el propósito de demostrar un flujo de trabajo básico utilizando Git y GitHub.

## Objetivo
Aplicar el uso de Git en un proyecto real, realizando:
- creación de repositorio
- seguimiento de cambios
- commits
- creación de ramas
- fusión de ramas
- publicación en GitHub

## Estructura del proyecto

```text
gestor-tareas-git/
├── README.md
├── .gitignore
├── main.py
├── gui.py
├── tareas.py
└── data/
    └── tareas.txt
```

## Funcionalidades
- Ver tareas registradas
- Agregar nuevas tareas
- Guardar tareas en un archivo de texto
- Interfaz gráfica de usuario (GUI)

## Tecnologías utilizadas
- Python 3
- Git
- GitHub

## Flujo de trabajo en Git aplicado
Durante el desarrollo de este proyecto se siguió un flujo de trabajo básico:
1. Creación del proyecto
2. Inicialización del repositorio Git
3. Primer commit con la estructura base
4. Creación de una rama de desarrollo
5. Modificación del proyecto en la rama
6. Commit de mejoras
7. Fusión de la rama con la rama principal
8. Publicación del repositorio en GitHub

## Comandos Git utilizados

```bash
git init
git status
git add .
git commit -m "feat: estructura inicial del proyecto"
git checkout -b desarrollo
git add .
git commit -m "feat: agregar persistencia de tareas en archivo"
git checkout main
git merge desarrollo
git remote add origin URL_DEL_REPOSITORIO
git push -u origin main
```

## Evidencia sugerida
- Captura de la estructura del proyecto
- Captura de git status
- Captura de los commits realizados
- Captura de la rama creada
- Captura del merge realizado
- Captura del repositorio publicado en GitHub

## Autor
Luis Yordy Cifuentes Carrillo
