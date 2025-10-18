#Pide la hora (0-23) y determina si es "Mañana" (6-11), "Tarde" (12-17), "Noche" (18-23) o "Madrugada" (0-5).
""""""

Hora=int(input("ingre se la hora (0-23)"))

if 6 <= Hora <= 11:
    print("Es Mañana")

elif 12 <= Hora <= 17:
    print("Es Tarde")

elif 18 <= Hora <= 23:
    print("Es Noche")

elif 0 <= Hora <= 5:
    print("Es Madrugada")

else: 
    print("Hora no valida")
