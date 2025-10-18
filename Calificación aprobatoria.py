#Solicita la calificación de un estudiante (0-100) y determina si aprobó (mínimo 60) o reprobó.
""""""

calificacion= int(input("ingrese su calificacion"))

if calificacion >= 60:
    print("Aprobo")
else:
   print("Reprobo")