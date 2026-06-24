# ============================================================
# GENERADOR DE CONTRASEÑAS SEGURAS - VERSIÓN COMPLETA
# Autor: [Tu nombre]
# Fecha: 2024
# Descripción: Genera contraseñas personalizadas con opciones
#              de mayúsculas, números y símbolos especiales.
# ============================================================

import random   # Para elegir caracteres de forma aleatoria
import string   # Contiene letras, números y símbolos listos para usar

# ------------------------------------------------------------
# FUNCIÓN: Muestra el encabezado del programa
# ------------------------------------------------------------
def mostrar_bienvenida():
    print("=" * 45)
    print("   BIENVENIDO AL GENERADOR DE CONTRASEÑAS")
    print("=" * 45)
    print()

# ------------------------------------------------------------
# FUNCIÓN: Pedir la longitud con validación (bucle while)
# Retorna: número entero entre 6 y 50
# ------------------------------------------------------------
def pedir_longitud():
    while True:  # Repite hasta recibir un valor válido
        try:
            longitud = int(input("¿Cuántos caracteres quieres? (6-50): "))

            # Condicional: verificar rango válido
            if 6 <= longitud <= 50:
                return longitud
            else:
                print("  Error: el número debe estar entre 6 y 50.\n")

        except ValueError:
            # Si el usuario escribe algo que no es número
            print("  Error: ingresa solo números.\n")

# ------------------------------------------------------------
# FUNCIÓN: Preguntar sí/no al usuario
# Parámetro: mensaje (texto de la pregunta)
# Retorna: True (sí) o False (no)
# ------------------------------------------------------------
def preguntar_si_no(mensaje):
    while True:
        respuesta = input(mensaje).strip().lower()

        # Condicional: evaluar la respuesta
        if respuesta in ["s", "si", "sí"]:
            return True
        elif respuesta in ["n", "no"]:
            return False
        else:
            print("  Escribe 's' para sí o 'n' para no.\n")

# ------------------------------------------------------------
# FUNCIÓN: Construir el conjunto de caracteres disponibles
# Parámetros: usar_mayus, usar_numeros, usar_simbolos (bool)
# Retorna: cadena de texto con todos los caracteres válidos
# ------------------------------------------------------------
def construir_caracteres(usar_mayus, usar_numeros, usar_simbolos):
    # Siempre incluimos letras minúsculas como base
    caracteres = string.ascii_lowercase  # 'abcdefghijklmnopqrstuvwxyz'

    # Condicionales: agregar grupos según las opciones elegidas
    if usar_mayus:
        caracteres += string.ascii_uppercase  # 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

    if usar_numeros:
        caracteres += string.digits  # '0123456789'

    if usar_simbolos:
        caracteres += string.punctuation  # '!"#$%&\'()*+,...'

    return caracteres

# ------------------------------------------------------------
# FUNCIÓN: Generar la contraseña usando un bucle for
# Parámetros: longitud (int), caracteres (str)
# Retorna: la contraseña generada como cadena de texto
# ------------------------------------------------------------
def generar_contrasena(longitud, caracteres):
    contrasena = ""  # Empezamos con una cadena vacía

    # Bucle for: repite 'longitud' veces y agrega un caracter random
    for i in range(longitud):
        caracter_aleatorio = random.choice(caracteres)
        contrasena += caracter_aleatorio

    return contrasena

# ------------------------------------------------------------
# FUNCIÓN: Evaluar la fortaleza de la contraseña
# Parámetro: contrasena (str)
# Retorna: texto indicando si es débil, media o fuerte
# ------------------------------------------------------------
def evaluar_fortaleza(contrasena):
    longitud = len(contrasena)

    # Verificar qué tipos de caracteres tiene
    tiene_mayus   = any(c.isupper() for c in contrasena)
    tiene_numeros = any(c.isdigit() for c in contrasena)
    tiene_simbolos = any(c in string.punctuation for c in contrasena)

    # Contar cuántas condiciones cumple
    puntaje = sum([tiene_mayus, tiene_numeros, tiene_simbolos])

    # Condicionales para clasificar la fortaleza
    if longitud >= 16 and puntaje == 3:
        return "🟢 MUY FUERTE"
    elif longitud >= 10 and puntaje >= 2:
        return "🟡 FUERTE"
    elif longitud >= 8 and puntaje >= 1:
        return "🟠 MEDIA"
    else:
        return "🔴 DÉBIL"

# ============================================================
# PROGRAMA PRINCIPAL
# ============================================================
def main():
    mostrar_bienvenida()

    # Variable de control del bucle principal
    continuar = True

    # Bucle while: permite generar múltiples contraseñas
    while continuar:

        print("--- CONFIGURACIÓN ---")

        # 1. Pedir longitud
        longitud = pedir_longitud()

        # 2. Pedir opciones adicionales
        print()
        usar_mayus    = preguntar_si_no("¿Incluir letras MAYÚSCULAS? (s/n): ")
        usar_numeros  = preguntar_si_no("¿Incluir NÚMEROS? (s/n): ")
        usar_simbolos = preguntar_si_no("¿Incluir SÍMBOLOS (!@#$...)? (s/n): ")

        # 3. Construir el conjunto de caracteres válidos
        caracteres = construir_caracteres(usar_mayus, usar_numeros, usar_simbolos)

        # Condicional: verificar que hay al menos un tipo de caracter
        if not caracteres:
            print("\n  Advertencia: no seleccionaste ningún tipo de caracter.")
            print("  Se usarán letras minúsculas por defecto.\n")
            caracteres = string.ascii_lowercase

        # 4. Generar la contraseña
        contrasena = generar_contrasena(longitud, caracteres)

        # 5. Mostrar resultado
        print()
        print("=" * 45)
        print(f"  Tu contraseña: {contrasena}")
        print(f"  Fortaleza:     {evaluar_fortaleza(contrasena)}")
        print("=" * 45)
        print()

        # 6. Preguntar si quiere generar otra
        continuar = preguntar_si_no("¿Generar otra contraseña? (s/n): ")
        print()

    # Mensaje de despedida
    print("¡Gracias por usar el generador! Mantén tus contraseñas seguras.")
    print()

# Punto de entrada del programa
if __name__ == "__main__":
    main()
