#Pide al usuario tres números y determina si son todos positivos, todos negativos, mixtos o si hay ceros.
""""""
numero1= float(input("ingrse el primer numero"))
numero2= float(input("ingrse el segundo numero"))
numero3= float(input("ingrse el tercer numero"))

if numero1 > 0 and numero2 > 0 and numero3 > 0:
    print("Los tres numeros son positivos")

elif numero1 < 0 and numero2 < 0 and numero3 < 0:
    print("Lo numeros son negativos")
 
elif numero1 == 0 or numero2 == 0 or numero3 == 0:
    print("Hay ceros")

else:
    print("Los numeros son mixtos")
    