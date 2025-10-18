#Escribe un programa que solicite un número al usuario y determine si es positivo, negativo o cero.
""""""

numero= float (input("ingrese un numero"))

if numero > 0:
    print("El numero es positivo")

elif numero < 0:
    print("El numero es negativo")

else:
    print("El numero es cero")