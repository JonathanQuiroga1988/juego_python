import random
from clases.enemigo import Enemigo
from clases.jugador import Jugador


def main():
    nombre_jugador = input("Ingresa el nombre de tu jugador: ")
    jugador = Jugador(nombre_jugador)
    enemigo = [
            Enemigo("Alien", 50, 10),
            Enemigo("Robot",30,5),
            Enemigo("Monstruo",70,15)
        ]  
    print("¡Comienza la batalla!")

    while True:
        enemigo_actual = random.choice(enemigo)
        print(f"\nUn {enemigo_actual.nombre} salvaje aparece!")

        while enemigo_actual.salud > 0 and jugador.salud > 0:
            accion = input("¿Que deseas hacer? (atacar/huir): ").lower()
            if accion == "atacar":
               dano_jugador = jugador.atacar()
               print(f"{jugador.nombre} ataca al {enemigo_actual.nombre} y causa {dano_jugador} de daño.")
               enemigo_actual.recibir_dano(dano_jugador)
               if enemigo_actual.salud > 0:
                   dano_enemigo = enemigo_actual.atacar()
                   print(f"El {enemigo_actual.nombre} ataca a {jugador.nombre} y causa {dano_enemigo} de daño.")
                   jugador.recibir_dano(dano_enemigo)
            
            elif accion == "huir":
                print(f"{jugador.nombre} ha huido de la batalla.")
                break
        if jugador.salud <= 0:
            print("¡Has perdido la batalla!")
            break
        jugador.ganar_experiencia(20)
        continuar = input("¿Deseas continuar la batalla? (si/no): ").lower()
        if continuar != "si":
            print("¡Gracias por jugar!")
            break
if __name__ == "__main__": #solo podemos ejecutar desde el script principal
    main()

    