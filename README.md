# AI Agent

Agente de programación para la terminal. Recibe una petición en lenguaje natural y decide qué archivos leer, escribir o ejecutar hasta resolverla. Usa el modelo Gemini 2.5 Flash.

Proyecto guiado del curso *Build an AI Agent in Python* de [Boot.dev](https://www.boot.dev/).

## Cómo funciona

1. El programa envía la petición al modelo junto con la lista de herramientas disponibles.
2. El modelo responde con las herramientas que quiere usar, y el programa las ejecuta.
3. El resultado se añade al historial y se vuelve a enviar al modelo.
4. El bucle termina cuando el modelo da una respuesta final, con un máximo de 20 iteraciones.

## Herramientas del agente

| Herramienta | Qué hace |
| --- | --- |
| `get_files_info` | Lista los archivos de un directorio |
| `get_file_content` | Lee un archivo, hasta 10.000 caracteres |
| `write_file` | Crea o sobrescribe un archivo |
| `run_python_file` | Ejecuta un archivo Python, con un límite de 30 segundos |

Las herramientas comprueban que la ruta pedida esté dentro de `./calculator`, el proyecto de ejemplo, y rechazan las que quedan fuera.

> Es un proyecto de aprendizaje. El código que ejecuta el agente no está aislado del sistema, así que no conviene usarlo con archivos importantes.

## Uso

Necesitas Python 3.13 o superior, [uv](https://docs.astral.sh/uv/) y una clave de la API de Gemini.

```bash
git clone https://github.com/Boecc/AI-Agent.git
cd AI-Agent
echo "GEMINI_API_KEY=tu_clave" > .env
uv run main.py "explica cómo funciona la calculadora"
```

Con `--verbose` muestra cada iteración, los tokens usados y el resultado de cada herramienta.
