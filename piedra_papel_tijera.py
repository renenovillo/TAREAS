
import random  # la computadora elige su jugada al azar

opciones = ["piedra", "papel", "tijera"]
puntos_jugador = 0
puntos_cpu = 0
ronda = 1

# Numero de rondas
N = int(input("Cuantas rondas quieres jugar? "))

# Bucle principal: una vuelta por ronda
while ronda <= N:
    print("--- Ronda", ronda, "---")
    jugada = input("Elige piedra, papel o tijera: ")

    # Validar la jugada: si no es valida, se vuelve a pedir
    while jugada not in opciones:
        print("Error: jugada no valida")
        jugada = input("Elige piedra, papel o tijera: ")

    jugada_cpu = random.choice(opciones)
    print("Computadora:", jugada_cpu)

    # Reglas del juego
    if jugada == jugada_cpu:
        print("Empate")
    elif (jugada == "piedra" and jugada_cpu == "tijera") or \
         (jugada == "tijera" and jugada_cpu == "papel") or \
         (jugada == "papel" and jugada_cpu == "piedra"):
        print("Ganaste la ronda")
        puntos_jugador = puntos_jugador + 1
    else:
        print("Gana la computadora")
        puntos_cpu = puntos_cpu + 1

    print("Marcador:", puntos_jugador, "-", puntos_cpu)
    ronda = ronda + 1

# Pendiente: mostrar ganador final y "jugar de nuevo"
