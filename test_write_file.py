from functions.write_file import write_file
import os

# Nos aseguramos de que exista la carpeta base para que no falle el test por entorno
if not os.path.exists("calculator"):
    os.makedirs("calculator")

# Caso 1: Archivo en la raíz del working_directory
print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))

# Caso 2: Archivo en un subdirectorio nuevo
print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))

# Caso 3: Intento de acceso a ruta absoluta/fuera de límites
print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))