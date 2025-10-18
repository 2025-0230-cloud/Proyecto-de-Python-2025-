#Pide al usuario que ingrese dos números y determina cuál es el mayor o si son iguales.
""""""
numero1= float(input("ingrese el primer numero"))
numero2= float(input("ingrse el segundo numero"))

if numero1 > numero2:
    print("El primer numero es mayor", numero2)

elif numero1 < numero2:
    print("El el segundo numero es mayor", numero1)

else:
    print("Los numeros son iguales")

