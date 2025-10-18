#Solicita el precio de un producto y aplica descuentos según el monto:
#  Menos de $50: sin descuento
#  Entre $50 y $100: 5%
#  Más de $100: 10%
""""""

precio= float(input("ingrese el precio del producto"))

if precio < 50:
        print("No tuene descuento")

elif precio >= 50 and precio <= 100:
        descuento= precio * 0.05
        precio = precio - descuento
        print("El precio con descuento es de:", precio)

elif precio > 100:
        descuento= precio * 0.10
        precio = precio - descuento
        print("El precio con descuento es de:", precio)

else:
        print("El valor ingreseado no es valido")

        