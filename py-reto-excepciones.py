# Crea un programa que te permita ingresar dos números y
# realizar una división con ellos, 
# maneja las excepciones de valor, 
# de división entre cero, 
# un error inesperado y 
# por último indica que el programa se completó
def dividir_numeros():
    try:
        num1 = float(input("Ingresa el primer número: "))
        num2 = float(input("Ingresa el segundo número: "))
        resultado = num1 / num2
    except ValueError:
        print("Error: Debes ingresar un número válido.")
    except ZeroDivisionError:
        print("Error: No se puede dividir entre cero.")
    except Exception as e:
        print(f"Error inesperado: {e}")
    else:
        print(f"El resultado de la división es: {resultado}")

def programa_principal():
    print("=== Calculadora de División ===")
    while True:
        print("\n--- Nueva operación ---")
        dividir_numeros()
        
        continuar = input("\n¿Deseas realizar otra división? (s/n): ").lower().strip()
        if continuar != 's' and continuar != 'si':
            break
    
    print("\nEl programa se completó. ¡Hasta luego!")

# Ejecutar el programa principal
programa_principal()
