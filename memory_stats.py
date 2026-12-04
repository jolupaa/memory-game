"""Hito M3 — Memory. Estadísticas de las partidas.

Completa las cinco funciones. Este módulo tiene el mismo formato que el examen práctico y
que el Control 2 (que usa datos muy parecidos a éstos, pero no idénticos): un CSV, dos
NamedTuple obligatorias y funciones que leen, filtran, agregan y ordenan esos datos.
NO cambies los nombres de las funciones, sus parámetros ni
los campos de las NamedTuple: el motor usa `lee_partidas` y `ranking` para pintar la
clasificación al terminar una partida.

Puedes añadir todas las funciones auxiliares que quieras. Escribe sus pruebas en
memory_stats_test.py y ejecuta ese módulo para probarlas.
"""

import csv
from datetime import datetime
from typing import NamedTuple, Optional
from collections import Counter
from collections import defaultdict

Tablero = NamedTuple("Tablero", [
    ("filas", int),
    ("columnas", int),
])

Partida = NamedTuple("Partida", [
    ("id_partida", str),
    ("jugador", str),
    ("fecha", datetime),
    ("tablero", Tablero),
    ("movimientos", int),
    ("parejas", int),
    ("segundos", int),
    ("dificultad", str),
])


def lee_partidas(ruta: str) -> list:
    """Ejercicio 1."""
    resultado = []
    with open(ruta, encoding="utf-8") as fichero:
        lector = csv.reader(fichero)
        next(fichero)
        for linea in lector:
            id_partida = linea[0]
            jugador = linea[1]
            fecha = datetime.strptime(linea[2], "%Y-%m-%d %H:%M")
            tablero = Tablero(int(linea[3]), int(linea[4]))
            movimientos = int(linea[5])
            parejas = int(linea[6])
            segundos = int(linea[7])
            dificultad = linea[8]
            resultado.append(Partida(id_partida, jugador, fecha, tablero, movimientos, parejas, segundos, dificultad))

    return resultado



def ranking(partidas: list, dificultad: Optional[str] = None, n: int = 3) -> list:
    """Ejercicio 2."""
    jugador_movimientos_segundos = [(partida.jugador, partida.movimientos, partida.parejas, partida.fecha) for partida in partidas if partida.dificultad == dificultad or dificultad == None]
    
    ordenada = sorted(jugador_movimientos_segundos, key=lambda x: (x[1], x[2], x[3]))

    return ordenada[:n]

def jugador_con_mas_victorias(partidas: list) -> tuple:
    """Ejercicio 3."""
    return min(Counter(
        partida.jugador 
        for partida in partidas 
        if partida.tablero.filas * partida.tablero.columnas == partida.parejas * 2).items(),
        key=lambda x: (-x[1], x[0]),
        default=(None, 0))


def mejor_tiempo_por_tablero(partidas: list) -> dict:
    """Ejercicio 4."""
    tablero_jugador_tiempo = defaultdict(list)
    for partida in partidas:
        if partida.tablero.filas * partida.tablero.columnas == partida.parejas*2:
            tablero_jugador_tiempo[partida.tablero].append((partida.jugador, partida.segundos, partida.fecha))

    tablero_mejor_partida = {tupla[0]: (min(tupla[1], key=lambda x: (x[1], x[2]))[:2]) for tupla in tablero_jugador_tiempo.items()}

    return dict(sorted(tablero_mejor_partida.items(), key=lambda x: (x[0].filas, x[0].columnas)))


def partidas_por_mes(partidas: list, jugador: Optional[str] = None) -> dict:
    """Ejercicio 5."""
    raise NotImplementedError
