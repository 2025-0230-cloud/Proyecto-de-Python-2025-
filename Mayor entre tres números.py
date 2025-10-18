#p
# ide al usuario tres números y muestra el mayor de ellos
""""""
numero1=float(input("ingese el el prmer numero"))
numero2=float(input("ingrese el segundo numero"))
numero3=float(input("ingrese el tercer numero"))

if numero1 > numero2 and numero1 > numero3:
    print("El numero mayor es", numero1)

elif numero2 > numero1 and numero2 > numero3:
    print("El numero mayor es", numero2)

else:
    print("El numero mayor es", numero3)

