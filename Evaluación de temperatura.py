#Solicita la temperatura en grados Celsius e imprime un mensaje dependiendo del valor: 
# Menos de 0°C: “Hace mucho frío”
# Entre 0°C y 20°C: “Clima fresco”
# Entre 21°C y 30°C: “Clima agradable”
# Más de 30°C: “Hace mucho calor”
""""""

temperatura= float(input("ingrese la teperatura en grado Celsius"))

if temperatura < 0:
     print("Hace mucho frio")

elif temperatura >= 0 and temperatura <= 20:
        print("Clima fresco")

elif temperatura >= 21 and temperatura <= 30:
        print("Clima agradable")

elif temperatura > 30:
       print("Hace mucho calor")

else:
       print("El valor ingresado no es valido")