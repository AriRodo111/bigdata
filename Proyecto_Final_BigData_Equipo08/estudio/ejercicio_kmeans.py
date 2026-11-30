"""Ejemplo didáctico de Lloyd en dos dimensiones. Sin dependencias externas."""
from math import dist
from statistics import mean

puntos = [(1, 1), (1, 2), (2, 1), (8, 8), (9, 8), (8, 9)]
centros = [puntos[0], puntos[3]]
for ronda in range(1, 11):
    grupos = [[] for _ in centros]
    for punto in puntos:
        indice = min(range(len(centros)), key=lambda i: dist(punto, centros[i]))
        grupos[indice].append(punto)
    inercia = sum(dist(p, c) ** 2 for g, c in zip(grupos, centros) for p in g)
    print(f"Ronda {ronda}: centros {centros}, grupos {grupos}, inercia {inercia:.3f}")
    nuevos = [tuple(map(mean, zip(*grupo))) for grupo in grupos]
    if nuevos == centros:
        break
    centros = nuevos
assert len(grupos[0]) == len(grupos[1]) == 3
