#Piedra papel o tijera

import random 

opciones=["piedra", "papel", "tijera"]
usuario=0
ordenador=0


print("___________________________________\n\nBienvenido a piedra, papel o tijera\nGana el primero en hacer dos puntos \n___________________________________")
while (usuario < 2) and (ordenador < 2):
    while True:
        decusu=input("Elige una opcion(piedra, papel o tijera):").lower()
        if decusu in opciones:
            break
        else:
            print("Opcion no valida vuelva a intentarlo")    
    decord=random.choice(opciones)
    print(f"Has seleccionado: {decusu}\nLa maquina ha seleccionado: {decord}")
    if decusu == decord:
        print(f"Habeis empatado la ronda\nUsuario {usuario}\nOrdenador {ordenador}")
    elif decusu == "tijera" and decord == "piedra" or decusu == "piedra" and decord == "papel" or decusu == "papel" and decord =="tijera":
        ordenador += 1
        print(f"Has predido la ronda\nUsuaurio {usuario}\nOrdenador {ordenador}")
    else:
        usuario += 1
        print(f"Has ganado la ronda\nUsuario {usuario}\nOrdenador {ordenador}")
if ordenador == 2:
    print("Has perdido la partida")
else:
    print("Has ganado la partida")

