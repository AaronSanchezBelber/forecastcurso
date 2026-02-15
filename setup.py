# Importamos find_packages y setup desde setuptools
# Estos son usados para crear y empaquetar proyectos de Python
from setuptools import find_packages, setup

# Importamos List para anotar tipos de listas
from typing import List

# Definimos una función para obtener los requerimientos del proyecto desde un archivo
def get_requirements() -> List[str]:
    """
    Esta función devuelve una lista de requerimientos (dependencies) del proyecto.
    Es útil para instalar automáticamente todas las librerías necesarias.
    """
    # Inicializamos la lista de requerimientos vacía
    requirement_list: List[str] = []
    
    try:
        # Abrimos el archivo requirements.txt en modo lectura
        with open('requirements.txt', 'r') as file:
            # Leemos todas las líneas del archivo
            lines = file.readlines()
            # Procesamos cada línea del archivo
            for line in lines:
                # Eliminamos espacios en blanco y saltos de línea
                requirement = line.strip()
                # Ignoramos líneas vacías y la línea '-e .' que es para instalación editable
                if requirement and requirement != '-e .':
                    # Añadimos el requerimiento a la lista
                    requirement_list.append(requirement)
    except FileNotFoundError:
        # Mensaje de error si no existe el archivo
        print("requirements.txt file not found.")

    # Devolvemos la lista de requerimientos
    return requirement_list

# Probamos la función imprimiendo la lista de requerimientos
print(get_requirements())



# Configuración principal para empaquetar el proyecto
# Esto se usa para poder instalar el paquete con pip, compartirlo o desplegarlo
setup(
    name="SalesForec",  # Nombre del paquete
    version="0.0.1",    # Versión inicial del paquete
    author="Aaron",     # Autor del paquete
    author_email="dataaaronsanchezbelber@gmail.com",  # Email del autor
    packages=find_packages(),  # Busca automáticamente todos los subpaquetes Python
    install_requires=get_requirements()  # Lista de dependencias que se instalarán automáticamente
)