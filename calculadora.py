# calculadora.py
# Script básico para operaciones matemáticas
def calculadora():
    """
    Función principal de la calculadora que permite múltiples operaciones.
    """
    print("--- 🧮 Calculadora Básica de Python ---")

    # Bucle principal para permitir múltiples operaciones
    while True:
        # Mostrar las opciones al usuario
        print("\nSelecciona la operación:")
        print("  1. Suma (+)")
        print("  2. Resta (-)")
        print("  3. Multiplicación (*)")
        print("  4. División (/)")
        print("  5. Salir (o 'q')")
        print("----------------------------------")

        # Pedir la entrada de la operación
        operacion_input = input("Ingresa la opción (1/2/3/4/5 o q): ").lower()

        # Opción de salida
        if operacion_input in ('5', 'q', 'quit', 'salir'):
            print("\n¡Gracias por usar la calculadora! 👋")
            break

        # Verificar si la operación es válida
        if operacion_input not in ('1', '2', '3', '4', '+', '-', '*', '/'):
            print("\n**Error:** Operación no válida. Por favor, intenta de nuevo.")
            continue
        
        # Mapear la entrada de número/símbolo al símbolo de operación
        if operacion_input == '1':
            operacion_simbolo = '+'
        elif operacion_input == '2':
            operacion_simbolo = '-'
        elif operacion_input == '3':
            operacion_simbolo = '*'
        elif operacion_input == '4':
            operacion_simbolo = '/'
        else:
            operacion_simbolo = operacion_input # Asume que el usuario puso el símbolo (+, -, *, /)

        # Solicitar los números con manejo de errores (try-except)
        try:
            # Puedes simplificar pidiendo solo dos números por cada operación
            numero_1 = float(input("Ingresa el primer número: "))
            numero_2 = float(input("Ingresa el segundo número: "))
        except ValueError:
            print("\n**Error:** Entrada inválida. Asegúrate de ingresar números.")
            continue # Vuelve al inicio del bucle

        # Lógica de la operación y manejo de errores
        resultado = None
        
        if operacion_simbolo == '+':
            resultado = numero_1 + numero_2
        
        elif operacion_simbolo == '-':
            resultado = numero_1 - numero_2
        
        elif operacion_simbolo == '*':
            resultado = numero_1 * numero_2
        
        elif operacion_simbolo == '/':
            # Manejo de la división por cero
            if numero_2 == 0:
                print("\n**Error:** No se puede dividir por cero.")
                continue # Vuelve al inicio del bucle
            resultado = numero_1 / numero_2
        
        # Imprimir el resultado
        if resultado is not None:
            print(f"\n✅ Resultado de {numero_1} {operacion_simbolo} {numero_2} es: {resultado}")

# Ejecutar la calculadora
if __name__ == "__main__":
    calculadora()