import random

def generar_numero():
    n = random.randint(1, 100)
    return n

def pedir_intento():
    while True:
        try:
            intento = int(input("Jugador: "))
            if 0 < intento < 101:
                break
            else:
                print("Escribe un número del 1 al 100")
        except ValueError:
            print("Escribe un número del 1 al 100")
    return intento

def elegir_dificultad():
    print("Nivel de dificultad: ")
    print("1. Fácil")
    print("2. Medio")
    print("3. Difícil")
    while True:
        try:
            dificultad = int(input("¿Qué dificultad eliges? Introduce el número: "))
            if 0 < dificultad < 4:
                break
            else: print("Introduce un numero del 1 al 3!")
        except ValueError:
            print("Escribe un número del 1 al 3")
    return dificultad

def ajustar_dificultad():
    nivel_de_dificultad = elegir_dificultad()
    if nivel_de_dificultad == 1:
        return 10
    elif nivel_de_dificultad == 2:
        return 7
    elif nivel_de_dificultad == 3:
        return 5

def juego():
    print("Bienvenido al juego de adivinar. Primero elige la dificultad: ")
    n_de_intentos = ajustar_dificultad()
    print(f"Con esta dificultad tienes {n_de_intentos} intentos.")
    numero = generar_numero()
    intento = 0
    print("El programa ha elegido un numero del 1 al 100 y tu tienes que adivinarlo.")
    while intento != numero:
        intento = pedir_intento()
        distancia = abs(intento - numero)
        if distancia <= 5 and distancia != 0:
            n_de_intentos -= 1
            print(f"Muy caliente 🥵🔥. Te quedan {n_de_intentos} intentos.")
        elif distancia <= 15 and distancia != 0:
            n_de_intentos -= 1
            print(f"Caliente 🔥. Te quedan {n_de_intentos} intentos.")
        elif distancia <= 25 and distancia != 0:
            n_de_intentos -= 1
            print(f"Templado 🌡️. Te quedan {n_de_intentos} intentos.")
        elif distancia <= 35 and distancia != 0:
            n_de_intentos -= 1
            print(f"Frío ❄️. Te quedan {n_de_intentos} intentos.")
        elif distancia > 35 and distancia != 0:
            n_de_intentos -= 1
            print(f"TE CONGELAS 🥶🧊. Te quedan {n_de_intentos} intentos.")
        if n_de_intentos == 0:
            print(f"Te has quedado sin intentos. Has perdido. El numero secreto era {numero}")
            break
    if intento == numero:
        print("¡Felicidades, has ganado!")
        
def main():
    juego()
    while True:
        otra_ronda = input("¿Jugar otra partida? (si/no): ").strip().lower()
        if otra_ronda == "si":
            juego()
        elif otra_ronda == "no":
            print("Adiós!")
            break
        else:
            print("Escribe si o no.")
        
main()