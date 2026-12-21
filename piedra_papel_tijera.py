"""
Piedra, papel o tijera - Proyecto Integrador de Logica de Programacion (UIDE)

Juego de consola: el jugador se enfrenta a la computadora en N rondas.
Estructuras usadas: variables, listas, diccionarios, tuplas, condicionales
(if / elif / else), ciclos (while), funciones y manejo de errores (try / except).
"""

import random  # la computadora elige su jugada al azar

# ---------------------------------------------------------------------------
# Datos del juego
# ---------------------------------------------------------------------------

OPCIONES = ("piedra", "papel", "tijera")   # tupla: las opciones no cambian

# diccionario: cada jugada y a quien le gana
GANA_A = {
    "piedra": "tijera",
    "tijera": "papel",
    "papel": "piedra",
}


# ---------------------------------------------------------------------------
# Entrada de datos con validacion
# ---------------------------------------------------------------------------

def pedir_rondas():
    """Pide el numero de rondas hasta que sea un entero mayor que 0."""
    while True:
        texto = input("Cuantas rondas quieres jugar? ").strip()
        try:
            rondas = int(texto)
        except ValueError:
            print("Error: escribe un numero entero, por ejemplo 3.")
            continue
        if rondas <= 0:
            print("Error: el numero de rondas debe ser mayor que 0.")
            continue
        return rondas


def pedir_jugada():
    """Pide la jugada hasta que sea piedra, papel o tijera (sin importar mayusculas)."""
    while True:
        jugada = input("Elige piedra, papel o tijera: ").strip().lower()
        if jugada in OPCIONES:
            return jugada
        print("Error: jugada no valida. Escribe piedra, papel o tijera.")


def pedir_si_no(pregunta):
    """Hace una pregunta de si/no y devuelve True si la respuesta es si."""
    while True:
        respuesta = input(pregunta).strip().lower()
        if respuesta in ("s", "si", "sí"):
            return True
        if respuesta in ("n", "no"):
            return False
        print("Error: responde con s (si) o n (no).")


# ---------------------------------------------------------------------------
# Reglas del juego
# ---------------------------------------------------------------------------

def jugada_cpu():
    """La computadora elige una jugada al azar."""
    return random.choice(OPCIONES)


def resultado_ronda(jugador, cpu):
    """Devuelve 'jugador', 'cpu' o 'empate' segun las reglas."""
    if jugador == cpu:
        return "empate"
    if GANA_A[jugador] == cpu:
        return "jugador"
    return "cpu"


# ---------------------------------------------------------------------------
# Una partida completa
# ---------------------------------------------------------------------------

def jugar_partida():
    """Juega N rondas y muestra el ganador final."""
    total_rondas = pedir_rondas()
    puntos_jugador = 0
    puntos_cpu = 0
    empates = 0
    ronda = 1

    while ronda <= total_rondas:
        print("\n--- Ronda", ronda, "de", total_rondas, "---")
        jugador = pedir_jugada()
        cpu = jugada_cpu()
        print("Tu jugada:", jugador, "| Computadora:", cpu)

        ganador = resultado_ronda(jugador, cpu)
        if ganador == "jugador":
            print("Ganaste la ronda")
            puntos_jugador = puntos_jugador + 1
        elif ganador == "cpu":
            print("Gana la computadora")
            puntos_cpu = puntos_cpu + 1
        else:
            print("Empate")
            empates = empates + 1

        print("Marcador -> Tu:", puntos_jugador, "| Computadora:", puntos_cpu,
              "| Empates:", empates)
        ronda = ronda + 1

    mostrar_ganador_final(puntos_jugador, puntos_cpu)


def mostrar_ganador_final(puntos_jugador, puntos_cpu):
    """Compara los puntos y muestra quien gano la partida."""
    print("\n===== RESULTADO FINAL =====")
    print("Tu:", puntos_jugador, "| Computadora:", puntos_cpu)
    if puntos_jugador > puntos_cpu:
        print("Felicidades, ganaste la partida!")
    elif puntos_cpu > puntos_jugador:
        print("La computadora gana la partida. Suerte para la proxima!")
    else:
        print("La partida termino en empate.")


# ---------------------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------------------

def main():
    print("=== PIEDRA, PAPEL O TIJERA ===")
    seguir = True
    while seguir:
        jugar_partida()
        seguir = pedir_si_no("\nQuieres jugar de nuevo? (s/n): ")
    print("Gracias por jugar. Hasta pronto!")


if __name__ == "__main__":
    main()
