from funciones import jugadorVSmaquina,JugadorVsJugador,MaquinaVsMaquina

#Seleccionar modo
print("Opciones de Juego")
print("1.- Jugador vs Jugador")
print("2.- Jugador vs Maquina")
print("3.- Maquina vs Maquina")
opcion=int(input("Selecciona el modo de juego: "))

match opcion:
    case 1:
        JugadorVsJugador()
    case 2:
        jugadorVSmaquina()
    case 3:
        MaquinaVsMaquina()
    case _:
        print("Numero invalido")
