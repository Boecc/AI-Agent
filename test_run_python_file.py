from functions.run_python_file import run_python_file

# Caso 1: Instrucciones de uso
# Se espera que imprima cómo usar la calculadora
print(run_python_file("calculator", "main.py"))

# Caso 2: Ejecución con argumentos
# Se espera el resultado de la operación (probablemente con formato de texto "sucio")
print(run_python_file("calculator", "main.py", ["3 + 5"]))

# Caso 3: Ejecución de tests internos
# Se espera un mensaje de éxito de los tests de la calculadora
print(run_python_file("calculator", "tests.py"))

# Caso 4: Error de seguridad (Path Traversal)
# Se espera: Error: Cannot execute "../main.py" as it is outside...
print(run_python_file("calculator", "../main.py"))

# Caso 5: Archivo inexistente
# Se espera: Error: "nonexistent.py" does not exist or is not a regular file
print(run_python_file("calculator", "nonexistent.py"))

# Caso 6: Extensión incorrecta
# Se espera: Error: "lorem.txt" is not a Python file
print(run_python_file("calculator", "lorem.txt"))