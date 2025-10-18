#Pide tres longitudes y determina si el triángulo es equilátero, isósceles o escaleno.
""""""
Lado1= float(input("ingrse la primemera longitud"))
Lado2= float(input("ingrse la segunda longitud"))
Lado3= float(input("ingrse la tercer longitud"))

if Lado1 == Lado2 and Lado2 == Lado3:
    print("El triangulo es equilatero")

elif Lado1 == Lado2 or Lado1 == Lado3 or Lado2 == Lado3:
    print("El triangulo es isosceles")

else:
    print("El triangulo es escaleno")
    