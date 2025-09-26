
import random

# Pedir datos personales
nombre = input("Por favor, escribe tu nombre: ")
edad = int(input("Ahora escribe tu edad: "))

if edad >= 18:
    print(f"{nombre}, eres mayor de edad.")
else:
    print(f"{nombre}, eres menor de edad.")

# Bucle para operaciones matemáticas
cont = True
while cont:
    num1 = float(input("Ingrese el primer número: "))
    num2 = float(input("Ingrese el segundo número: "))

    print(f"Suma: {num1 + num2}")
    print(f"Resta: {num1 - num2}")
    print(f"Multiplicación: {num1 * num2}")

    if num2 != 0:
        print(f"División: {num1 / num2}")
    else:
        print("Error: No se puede dividir entre cero.")

    # Preguntar si desea continuar con operaciones
    detener = input("¿Desea realizar otra operación? (s/n): ").lower()
    if detener == "n":
        cont = False

# Juego de adivinanza
numero_secreto = random.randint(1, 100)
intento = None

print("\nBienvenido al juego de adivinanza")
print("He pensado un número entre 1 y 100... ¡Adivina cuál es!")

while intento != numero_secreto:
    intento = int(input("Introduce tu número: "))

    if intento < numero_secreto:
        print("El número secreto es mayor.")
    elif intento > numero_secreto:
        print("El número secreto es menor.")
    else:
        print("¡Felicidades! Adivinaste el número.")
        break