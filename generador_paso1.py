# ============================================================
# GENERADOR DE CONTRASEÑAS SEGURAS
# Autor: [Tu nombre]
# Fecha: 2024
# Descripción: Programa que genera contraseñas personalizadas
#              según las preferencias del usuario.
# ============================================================

import random   # Para seleccionar caracteres de forma aleatoria
import string   # Para acceder a letras, números y símbolos

# ------------------------------------------------------------
# FUNCIÓN PRINCIPAL: Muestra el menú al usuario
# ------------------------------------------------------------
def mostrar_bienvenida():
    print("=" * 45)
    print("   BIENVENIDO AL GENERADOR DE CONTRASEÑAS")
    print("=" * 45)
    print()

# ------------------------------------------------------------
# FUNCIÓN: Pedir la longitud de la contraseña
# Incluye validación con bucle (while)
# ------------------------------------------------------------
def pedir_longitud():
    while True:  # Bucle: repite hasta que el usuario ingrese un valor válido
        try:
            longitud = int(input("¿Cuántos caracteres quieres? (6 a 50): "))
            if 6 <= longitud <= 50:
                return longitud  # Valor válido: salir del bucle
            else:
                print("  Error: ingresa un número entre 6 y 50.\n")
        except ValueError:
            # Se activa si el usuario escribe letras en vez de números
            print("  Error: debes ingresar solo números.\n")

# ------------------------------------------------------------
# PROGRAMA PRINCIPAL (avance inicial - Paso 1)
# ------------------------------------------------------------
mostrar_bienvenida()
longitud = pedir_longitud()
print(f"\nLongitud elegida: {longitud} caracteres")
print("(Próximamente: selección de opciones y generación)")
print()
