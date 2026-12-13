
import random
import math
import time
import msvcrt
from colorama import Fore, init

init(autoreset=True)

print(Fore.CYAN + "PIEDRA, PAPEL O TIJERA")

puntosjugador = 0
puntoscomputadora = 0
ronda = 1
#inicio del bucle con while para que repita el juego hasta que se cumpla la condición de que la ronda sea menor o igual a 3
while ronda < 4:

    print(Fore.YELLOW + "\n========== RONDA " + str(ronda) + " ==========")
    print("Elige piedra, papel o tijera")

    jugadajugador = ""
    tiempo_inicio = time.time()
    emojis = ["✊", "✋", "✌️"]

    print(Fore.MAGENTA + "\nLa computadora está pensando..."+ random.choice(emojis))
    print("Tu elección: ", end="", flush=True)

    eleccion_lista = False

    # Cuenta regresiva de 10 segundos
    while time.time() - tiempo_inicio < 10:

        segundos = 10 - int(time.time() - tiempo_inicio)

        print(
            Fore.CYAN +
            "\rTe quedan " + str(segundos) +
            " segundos | Computadora: " +
            random.choice(emojis) +
            " | Tu elección: " + ("✊" if jugadajugador == "piedra" else "✋" if jugadajugador == "papel" else "✌️" if jugadajugador == "tijera" else " ") + jugadajugador,
            end="",
            flush=True
        )

        if msvcrt.kbhit():
            tecla = msvcrt.getwch()

            if tecla == "\r":
                eleccion_lista = True
                break

            elif tecla == "\b":
                jugadajugador = jugadajugador[:-1]

            elif tecla.isalpha():
                jugadajugador += tecla.lower()

        time.sleep(0.1)

    print()

    # Validar la elección del jugador
    if not eleccion_lista:
        print(Fore.RED + "¡Se acabó el tiempo😞!")
        continue

    if (
        jugadajugador == "piedra"
        or jugadajugador == "papel"
        or jugadajugador == "tijera"
    ):

        # La computadora elige al terminar el tiempo
        jugadorcomputadora = math.floor((random.random() * 3) + 1)

        if jugadorcomputadora == 1:
            jugadaComputadora = "piedra"
            emojiComputadora = "✊"
        elif jugadorcomputadora == 2:
            jugadaComputadora = "papel"
            emojiComputadora = "✋"
        else:
            jugadaComputadora = "tijera"
            emojiComputadora = "✌️"

        print("Tu elección: " + ("✊" if jugadajugador == "piedra" else "✋" if jugadajugador == "papel" else "✌️" if jugadajugador == "tijera" else " ") + jugadajugador)

        print(
            "La computadora eligió: "
            + emojiComputadora + " " + jugadaComputadora
        )

        # Empate
        if jugadajugador == jugadaComputadora:
            print(Fore.YELLOW + "Empate, no se asignan puntos")

        else:
            # Reglas 
            if (
                (jugadajugador == "piedra" and jugadaComputadora == "tijera")
                or (jugadajugador == "tijera" and jugadaComputadora == "papel")
                or (jugadajugador == "papel" and jugadaComputadora == "piedra")
            ):
                puntosjugador = puntosjugador + 1
                print(Fore.GREEN + "¡Ganaste esta ronda!")

            else:
                puntoscomputadora = puntoscomputadora + 1
                print(Fore.RED + "La computadora ganó esta ronda")

        # La ronda solo cuenta cuando no hay empate
            ronda = ronda + 1

            print(Fore.GREEN + "Puntos del jugador: " + str(puntosjugador))
            print(Fore.RED + "Puntos de la computadora: " + str(puntoscomputadora))

            if ronda < 4:
                print(Fore.CYAN + "\nEstás en la ronda: " + str(ronda))
                input(Fore.YELLOW + "Presiona ENTER para continuar...")

    else:
        print(Fore.RED + "Opción no válida. Intenta nuevamente.")
        print(Fore.GREEN + "Puntos del jugador: " + str(puntosjugador))
        print(Fore.RED + "Puntos de la computadora: " + str(puntoscomputadora))

# Resultado final
print(Fore.CYAN + "\n   RESULTADO FINAL   ")

if puntosjugador > puntoscomputadora:
    print(Fore.GREEN + "¡FELICIDADES, GANASTE EL JUEGO!")

elif puntoscomputadora > puntosjugador:
    print(Fore.RED + "GANÓ LA COMPUTADORA")

else:
    print(Fore.YELLOW + "EL JUEGO TERMINÓ EN EMPATE")

print(Fore.GREEN + "Puntos finales del jugador: " + str(puntosjugador))
print(Fore.RED + "Puntos finales de la computadora: " + str(puntoscomputadora))
print(Fore.CYAN + "\nGracias por jugar. ¡Hasta la próxima!")

