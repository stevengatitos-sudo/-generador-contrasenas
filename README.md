# Generador de Contraseñas Seguras

## Integrantes
- STEVEN MAURICIO TOMALO PASPUEL


## Objetivo del sistema
Desarrollar una herramienta de línea de comandos que permita a cualquier
usuario generar contraseñas seguras y personalizadas, fortaleciendo así
sus prácticas de seguridad digital frente al creciente impacto de las
nuevas tecnologías en la vida cotidiana.

## Descripción de funcionalidades
- Solicita al usuario la longitud deseada de la contraseña (entre 6 y 50
  caracteres), con validación de entrada mediante bucles `while` y manejo
  de excepciones.
- Permite personalizar la contraseña incluyendo o excluyendo:
  - Letras mayúsculas
  - Números
  - Símbolos especiales (!@#$...)
- Genera la contraseña de forma aleatoria usando un bucle `for` y el
  módulo `random`.
- Evalúa automáticamente la fortaleza de la contraseña generada
  (Débil / Media / Fuerte / Muy fuerte) según su longitud y variedad
  de caracteres.
- Permite generar múltiples contraseñas en una misma sesión sin
  reiniciar el programa.

## Estructura del proyecto
```
├── generador_paso1.py      # Versión inicial (longitud + validación)
├── generador_paso2.py      # Versión completa (funcional)
├── diagrama_flujo_generador_contrasenas.svg
├── diagrama_arquitectura.png
└── README.md
```

## Cómo ejecutar
```bash
python generador_paso2.py
```

## Video demostrativo
https://youtu.be/YKd-NZRGeAA

## Fecha
28-JUN-2026
