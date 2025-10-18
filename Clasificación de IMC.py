#Solicita el peso (kg) y la altura (m) de una persona, calcula su Índice de Masa Corporal (IMC = peso / altura²) y clasifícalo: 
#  <18.5: Bajo peso 18.5-24.9: Normal
#  25-29.9: Sobrepeso
#  30 o más: Obesidad
""""""

peso= float(input("ingrese su peso en kg"))
altura= float(input("ingrese su altura en metros"))

IMC= peso / (altura ** 2)
print("su indice de masa corporal es:", IMC)

if IMC < 18.5:
    print("Usted tiene bajo peso")

elif IMC >= 18.5 and IMC <= 24.9:
    print("Usted tiene un peso normal")

elif IMC >= 25 and IMC <= 29.9:
    print("Usted tiene sobrepeso")

elif IMC >= 30:
    print("Usted tiene obesidad")

else:
    print("El valor ingresado no es valido")