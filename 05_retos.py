"""Sesión 5 — Práctica integradora "mini-retos"
Retos progresivos que combinan condicionales y bucles (validación de datos, menús).
Producto: 05_retos.py."""


opcion = 0

while opcion != 4:

    print("1. Positivo o negativo")
    print("2. Tabla de multiplicar")
    print("3. Contar hasta un número")
    print("4. Salir")

    opcion = int(input("Elige una opción: "))

    if opcion == 1:

        numero = int(input("Introduce un número: "))

        if numero > 0:
            print("El número es positivo")

        elif numero < 0:
            print("El número es negativo")

        else:
            print("El número es cero")

    elif opcion == 2:

        numero = int(input("Introduce un número: "))

        for i in range(1, 11):
            print(numero, "x", i, "=", numero * i)

    elif opcion == 3:

        numero = int(input("Introduce un número: "))

        contador = 1

        while contador <= numero:
            print(contador)
            contador = contador + 1

    elif opcion == 4:

        print("Hasta Luego")

    else:

        print("Opción incorrecta")