#Solicita la calificación numérica de un estudiante (0-100) y conviértela en una letra:
#  90-100: A
#  80-89: B
#  70-79: C
#  60-69: D
#  0-59: F
""""""
calificacion= int(input("ingrse la calificacon numerica del estudiante"))

if calificacion >= 90 and calificacion <= 100:
     print("La calificacion es A")

elif calificacion >= 80 and calificacion < 90:
        print("La calificacion es B")

elif calificacion >= 70 and calificacion < 80:
        print("La calificacion es C")

elif calificacion >= 60 and calificacion < 70:
        print("La calificacion es D")

elif calificacion >= 0 and calificacion < 60:
        print("La calificacion es F")
        
else:
        print("El valor ingresado no es valido")
    