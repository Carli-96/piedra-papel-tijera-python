# jugador1= input("Hola jugador1!¿Qué elijes? ¿Piedra,Papel o Tijera?: ")
# jugador2= input("Hola jugador2!¿Qué elijes? ¿Piedra,Papel o Tijera?: ")

# if jugador1 == jugador2:
#     print ("Ha sido un empate")
# elif(jugador1 == "piedra" and jugador2 =="tijera") or (jugador1 == "papel" and jugador2 == "piedra") or (jugador1 == "tijera" and jugador2 == "papel"):
#     print("Ha ganado el jugador 1")
# else:
#     # print("Ha ganado el jugador 2")

# nombre1= input ("Como se llamara el jugador1?: ")
# nombre2= input ("Como se llamara el jugador2?: ")

# ronda = 1
# while ronda <=5:
#     print(f"ronda {ronda}")
#     jugador1= input(f"Hola {nombre1}!¿Qué elijes? ¿Piedra,Papel o Tijera?: ").lower()
#     jugador2= input(f"Hola {nombre2}!¿Qué elijes? ¿Piedra,Papel o Tijera?: ").lower()

#     condicion1= jugador1 == "piedra" and jugador2 =="tijera"
#     condicion2= jugador1 == "papel" and jugador2 == "piedra"
#     condicion3= jugador1 == "tijera" and jugador2 == "papel"
#     if jugador1 == jugador2:
#         print("Ha sido un empate")
#     elif condicion1 or condicion2 or condicion3:
#         print(f"Ha ganado: {nombre1}!")
#     else:
#         print(f"Ha ganado: {nombre2}!")
#     ronda += 1
# print("fin del juego")

nombre1 = input("¿Cómo se llamará el jugador 1?: ")
nombre2 = input("¿Cómo se llamará el jugador 2?: ")

ronda = 1
while ronda <= 5 :
    print(f"Ronda {ronda}")

    jugador1 = input(f"Hola {nombre1}! ¿Qué eliges? ¿Piedra, Papel o Tijera?: ").lower()
    jugador2 = input(f"Hola {nombre2}! ¿Qué eliges? ¿Piedra, Papel o Tijera?: ").lower()

    condicion1 = jugador1 == "piedra" and jugador2 == "tijera"
    condicion2 = jugador1 == "papel" and jugador2 == "piedra"
    condicion3 = jugador1 == "tijera" and jugador2 == "papel"

    if jugador1 == jugador2:
        print("Ha sido un empate.")
    elif condicion1 or condicion2 or condicion3:
        print(f"Ha ganado {nombre1}!")
    else:
        print(f"Ha ganado {nombre2}!")

    ronda += 1  # esto tiene que estar dentro del while, con sangría

print("Fin del juego")

