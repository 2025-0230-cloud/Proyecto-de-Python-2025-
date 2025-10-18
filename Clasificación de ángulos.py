#Solicita al usuario el valor de un ángulo en grados y determina si es agudo (<90°), recto (90°), obtuso (>90° y <180°) o llano (180°).
""""""

angulo= float(input("ingrse el valor del agulo en grados"))

if angulo < 90:
     print("El angulo  es agudo")

elif angulo == 90:
        print("El angulo es recto")

elif angulo > 90 and angulo < 180:
        print("El angulo es obtuso")

elif angulo ==180:
        print("El angulo es llano")

else: 
        print ("El valor ingresado no es valido")

