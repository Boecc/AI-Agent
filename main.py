import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
import sys

import call_function as tool_module

def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    # 1. Iniciamos el historial de mensajes con la pregunta del usuario
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        raise RuntimeError("GEMINI_API_KEY environment variable not set")

    client = genai.Client(api_key=api_key)

    # 2. EL BUCLE DEL AGENTE (Máximo 20 iteraciones)
    max_iterations = 20
    for iteration in range(max_iterations):
        if args.verbose:
            print(f"\n--- Iteration {iteration + 1} ---")

        # Llamamos al modelo pasándole TODO el historial (messages)
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[tool_module.available_functions], 
                system_instruction=system_prompt
            ),
        )

        if response.usage_metadata is None:
            raise RuntimeError("API response did not include usage metadata.")
        
        if args.verbose:
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

        # 3. Guardar la respuesta del modelo en el historial
        for candidate in response.candidates:
            messages.append(candidate.content)

        # 4. Extraer posibles llamadas a funciones
        parts = response.candidates[0].content.parts
        function_calls = [part.function_call for part in parts if part.function_call]

        # Si hay funciones, las ejecutamos y guardamos el resultado
        if function_calls:
            function_responses = [] # Lista para guardar los resultados de este turno

            for function_call in function_calls:
                # Ejecutar la herramienta
                function_call_result = tool_module.call_function(function_call, verbose=args.verbose)
                
                # Validaciones
                if not function_call_result.parts:
                    raise Exception("Function call result has no parts")
                if function_call_result.parts[0].function_response is None:
                    raise Exception("Function response is None")
                if function_call_result.parts[0].function_response.response is None:
                    raise Exception("Response field is None")

                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
                
                # Añadimos la parte de la respuesta a nuestra lista temporal
                function_responses.append(function_call_result.parts[0])

            # 5. Añadir los resultados de las herramientas al historial como si fuera el "user"
            messages.append(types.Content(role="user", parts=function_responses))

        # 6. Si NO hay funciones, el agente ha terminado su tarea
        else:
            if response.text:
                print("\nFinal response:")
                print(response.text)
            
            # ¡SALIMOS DEL BUCLE CON ÉXITO!
            return

    # 7. Si llegamos aquí, se agotaron los 20 turnos sin una respuesta final
    print("\nError: Maximum iterations reached without a final response.")
    sys.exit(1)

if __name__ == "__main__":
    main()