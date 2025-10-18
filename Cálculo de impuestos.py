#Pide al usuario su salario mensual y aplica los siguientes impuestos: 
#  Menos de 10,000: 0%
#  Entre 10,000 y 30,000: 10%
#  Más de 30,000: 20%
""""""
Salario= float(input("ingrese su salario mensual"))

if Salario < 10000:
     print("No paga impuestos")

elif Salario >= 10000 and Salario <= 30000:
        impuesto= Salario * 0.10
        print("El impuesto a pagar es de:", impuesto)

elif Salario > 30000:
        impuesto= Salario * 0.20
        print("El impuesto a pagar es de:", impuesto)

else:
        print("El valor ingresado no es valido")
        