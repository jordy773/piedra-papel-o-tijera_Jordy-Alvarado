import random
import math
#se imprime las opciones que el jugador puede elegir
print("Piedra, papel o tijera")
puntosjugador = 0
puntoscomputadora = 0
ronda = 1
#se inicia el bucle con while para que repita el juego hasta que se cumpla la condición de que la ronda sea menor o igual a 3
while ronda < 4:
    print("Elige piedra, papel o tijera")
    jugadajugador = input().strip().lower()
    print("Tu elección ha sido:" + jugadajugador)
#Después de que el jugador elige su jugada, se genera un número aleatorio para la computadora y se asigna la jugada correspondiente. Luego, se comparan las jugadas del jugador y la computadora para determinar quién gana la ronda y se actualizan los puntos. Si el jugador ingresa una opción no válida, se le notifica y se le muestran los puntos actuales.
    if (
        jugadajugador == "piedra"
        or jugadajugador == "papel"
        or jugadajugador == "tijera"
    ):
        jugadorcomputadora = math.floor((random.random() * 3) + 1)

        if jugadorcomputadora == 1:
            jugadaComputadora = "piedra"
        elif jugadorcomputadora == 2:
            jugadaComputadora = "papel"
        else:
            jugadaComputadora = "tijera"
#se imprime la jugada de la computadora y se comparan las jugadas del jugador y la computadora para determinar quién gana la ronda y se actualizan los puntos. Si el jugador ingresa una opción no válida, se le notifica y se le muestran los puntos actuales.
        print("La computadora eligió:" + jugadaComputadora)
#empate
        if jugadajugador == jugadaComputadora:
            print("empate, no se asignan puntos")
        else:
            #reglas
            if (
                (jugadajugador == "piedra" and jugadaComputadora == "tijera")
                or (jugadajugador == "tijera" and jugadaComputadora == "papel")
                or (jugadajugador == "papel" and jugadaComputadora == "piedra")
            ):
                puntosjugador = puntosjugador + 1
            else:
                puntoscomputadora = puntoscomputadora + 1

            ronda = ronda + 1
            if ronda < 4:
                print("estas en la ronda: " + str(ronda))
#se imprime los puntos del jugador y de la computadora después de cada ronda, y si el jugador ingresa una opción no válida, se le notifica y se le muestran los puntos actuales.
        print("Puntos del jugador: " + str(puntosjugador))
        print("Puntos de la computadora: " + str(puntoscomputadora))
    else:
        print("Opción no válida. Intenta nuevamente.")
        print("Puntos del jugador: " + str(puntosjugador))
        print("Puntos de la computadora: " + str(puntoscomputadora))