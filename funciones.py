#creacion del tablero
def crearTablero():
    tablero=[
    [" "," "," "],
    [" "," "," "],
    [" "," "," "]
    ]
    return tablero

#Función para mostrar el tablero
def mostrarTablero(tablero):
    print("   0  1  2  ")
    for i in range(3):
        print(f"{i}  {tablero[i][0]} |{tablero[i][1]} |{tablero[i][2]}")
        if i<2:
            print("  "+"-"*9)

#Funcion para crear los turnos de los jugadores
def jugarTurno(tablero,turno):
    valido=False
    while not valido:
        try:
            print()
            print(f"Turno del jugador {turno}")
            print()
            fila=int(input("Fila (0,2): "))
            columna=int(input("Columna (0,2): "))
            
            if fila <0 or fila>2 or columna<0 or columna>2:
                print("Posicion fuera de rango, el valor ingresado debe ser entre 0 y 2: ")
                continue

            if tablero[fila][columna]!=" ":
                print("Esta casilla esta ocupada: ")
                continue

            tablero[fila][columna]=turno
            valido=True

        except ValueError:
            print("Solo se permiten numerros entre 0 y 2.")

def comprobarGanador(tablero, turno):
    #comprobar filas
    for fila in tablero:
        if fila[0]==fila[1]==fila[2] and fila[0]!=" ":
            return True
    
    #comprobar columnas, se recorre con un for 
    for columna in range(3):
        if tablero[0][columna]==tablero[1][columna]==tablero[2][columna]==turno and tablero[0][columna]!=" ":
            return True
        
    #comprobar diagonales,si hay una coincidencia en los espacios regresa verdadero(true)
    if tablero[0][0]==tablero[1][1]==tablero[2][2]==turno and tablero[0][0]!=" ":
        return True
    if tablero[0][2]==tablero[1][1]==tablero[2][0]==turno and tablero[0][2]!=" ":
        return True
    #en el caso de que no haya coincidencia regresa falso
    return False

#Funcion para ver si el tablero esta lleno, se recorre con un for fila y columnas, si las columnas estan vacias regresa un falso, sino sale del bucle y regresa un verdadero
def tableroLleno(tablero):
    for fila in tablero:
        for columna in fila:
            if columna==" ":
                return False
    return True

#Función para el modo de juego de jugador vs jugador
def JugadorVsJugador():
    valido = True
    turno="X"
    tablero=crearTablero()

    while valido:
        mostrarTablero(tablero)
        jugarTurno(tablero,turno)

        if comprobarGanador(tablero,turno):
            mostrarTablero(tablero)
            print(f"¡El jugador {turno} ha ganado!")
            valido=False
        elif tableroLleno(tablero):
            mostrarTablero(tablero)
            print("¡Empate!")
            valido=False
        else:
            turno="O" if turno=="X" else "X"

#Funcion para el modo de juego de jugador vs maquina
import random
def jugadorVSmaquina():
    tablero=crearTablero()
    jugador=""
    while jugador not in["X","O"]:
        jugador=input("Selecciona tu ficha(X , O): ").upper()
        if jugador not in["X","O"]:
            print("Opcion no valida")
    
    maquina="O" if jugador=="X" else "X"
    turno="X"
    valido=True
    print(f"Comienza jugador {jugador} y la maquina sera {maquina}")

    while valido:
        mostrarTablero(tablero)

        if turno==jugador:
            jugarTurno(tablero,jugador)
        else:
            print("Turno de maquina")
            fila,columna=random.randint(0,2),random.randint(0,2)

            while tablero[fila][columna]!= " ":
                fila,columna=random.randint(0,2),random.randint(0,2)
            tablero[fila][columna]=maquina

        if comprobarGanador(tablero,turno):
            mostrarTablero(tablero)
            if turno==jugador:
                print("¡Has ganado!")
            else:
                print("¡Has perdido!")
            valido=False
        elif tableroLleno(tablero):
            print("Empate")
            valido=False
        else:
            turno="O" if turno=="X" else "X"

#Funcion para el modo de juego de maquina vs maquina
import random
import time
def MaquinaVsMaquina():
    tablero = crearTablero()
    turno="X"
    valido=True
    print("Modo: Maquina vs Maquina")
    while valido:
        mostrarTablero(tablero)
        print(f"Turno de {turno}")

        fila,columna= random.randint(0, 2),random.randint(0, 2)
        while tablero[fila][columna]!=" ":
            fila,columna= random.randint(0, 2),random.randint(0, 2)

        tablero[fila][columna]=turno
        time.sleep(2)

        if comprobarGanador(tablero,turno):
            mostrarTablero(tablero)
            print(f"La maquina con el turno {turno} ha ganado")
            valido=False
        elif tableroLleno(tablero):
            mostrarTablero(tablero)
            print(f"Empate")
        else:
            turno="O" if turno=="X" else "X"



