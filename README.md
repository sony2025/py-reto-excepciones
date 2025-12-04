# Reto de Manejo de Excepciones en Python

## Descripción
Programa que permite ingresar dos números y realizar una división entre ellos, manejando diferentes tipos de excepciones de manera apropiada.

## Funcionalidades
- ✅ Manejo de excepciones `ValueError` (valores no numéricos)
- ✅ Manejo de excepciones `ZeroDivisionError` (división entre cero)
- ✅ Manejo de errores inesperados con `Exception`
- ✅ Múltiples intentos en una sola ejecución
- ✅ Interfaz amigable con menús claros
- ✅ Confirmación de finalización del programa

## Cómo ejecutar
```bash
python3 py-reto-excepciones.py
```

## Casos de prueba
1. **División exitosa**: Ingresar números válidos (ej: 10 y 2)
2. **Error de valor**: Ingresar texto en lugar de números (ej: "abc")
3. **División por cero**: Ingresar 0 como segundo número
4. **Múltiples operaciones**: Continuar realizando operaciones hasta decidir salir

## Estructura del código
- `dividir_numeros()`: Función principal que maneja la división y las excepciones
- `programa_principal()`: Función que controla el flujo del programa y permite múltiples intentos
- Manejo completo de excepciones con bloques `try-except-else`

## Autor
Desarrollado como parte del reto de manejo de excepciones en Python.