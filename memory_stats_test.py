from memory_stats import *

# Escribe aquí una función de prueba por ejercicio (test_lee_partidas, ...) y llámalas desde
# el bloque de abajo con los parámetros de los «Resultados esperados» del README.

def test_ranking(partidas):
    
    for r in ranking(partidas):
        print(r[0], "con", r[1], "en", r[2], "segundos")

    for r in ranking(partidas, "DIFICIL"):
            print(r[0], "con", r[1], "en", r[2], "segundos")

    for r in ranking(partidas, "FACIL", 5):
            print(r[0], "con", r[1], "en", r[2], "segundos")

def test_jugador_con_mas_victorias(partidas):
    partida = jugador_con_mas_victorias(partidas)
    print(f"El jugador con mas victorias es {partida[0]} con {partida[1]} partidas terminadas")
    partida = jugador_con_mas_victorias([])
    print(f"El jugador con mas victorias es {partida[0]} con {partida[1]} partidas terminadas")

def test_mejor_tiempo_por_tablero(partidas):
     tableros = mejor_tiempo_por_tablero(partidas)
     for tablero, tupla in tableros.items():
          print(f"En el tablero {tablero.filas}x{tablero.columnas} el mejor tiempo es de {tupla[0]} con {tupla[1]} segundos")

if __name__ == "__main__":
    partidas = lee_partidas("./data/partidas.csv")
    test_mejor_tiempo_por_tablero(partidas)