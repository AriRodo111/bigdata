"""Imprime valores de control para las selecciones del dashboard (Python 3)."""
import argparse
import csv
import hashlib
import itertools
import json
import re
from collections import Counter
from pathlib import Path

DIM = ("month_start", "borough", "zipcode", "complaint_type", "damage_category")
TIPOS = ("Street Condition", "Sidewalk Condition")
DISTRITOS = {"BRONX", "BROOKLYN", "MANHATTAN", "QUEENS", "STATEN ISLAND"}


def cargar(ruta):
    registros = []
    claves = set()
    with ruta.open(encoding="utf-8-sig", newline="") as archivo:
        lector = csv.DictReader(archivo)
        if not set((*DIM, "complaint_count")).issubset(lector.fieldnames or []):
            raise ValueError("Faltan encabezados del contrato Gold.")
        for fila in lector:
            clave = tuple(fila[d] for d in DIM)
            if clave in claves:
                raise ValueError(f"Granularidad repetida: {clave}")
            if not re.fullmatch(r"2025-(0[1-9]|1[0-2])-01", fila["month_start"]):
                raise ValueError(f"Mes fuera de contrato: {fila['month_start']}")
            if fila["complaint_type"] not in TIPOS:
                raise ValueError(f"Tipo inesperado: {fila['complaint_type']}")
            if fila["zipcode"] and not re.fullmatch(r"[0-9]{5}", fila["zipcode"]):
                raise ValueError(f"ZIP sin normalizar: {fila['zipcode']}")
            fila["complaint_count"] = int(fila["complaint_count"])
            if fila["complaint_count"] <= 0:
                raise ValueError(f"Conteo no positivo en {clave}")
            claves.add(clave)
            registros.append(fila)
    if {r["complaint_type"] for r in registros} != set(TIPOS):
        raise ValueError("La fuente completa debe cubrir ambos tipos de solicitud.")
    return registros


def resumir(registros, filtros):
    conteos = {d: Counter() for d in DIM}
    total = 0
    for fila in registros:
        if any(fila[k] != v for k, v in filtros.items()):
            continue
        n = fila["complaint_count"]
        total += n
        for d in DIM:
            conteos[d][fila[d]] += n
    sin_zip = conteos["zipcode"].pop("", 0)
    return {
        "filtros": filtros, "solicitudes": total, "pavimento": conteos["complaint_type"][TIPOS[0]],
        "banquetas": conteos["complaint_type"][TIPOS[1]], "distritos": len(DISTRITOS & set(conteos["borough"])),
        "sin_zip": sin_zip, "total_postal": total - sin_zip,
        "desgloses": {d: dict(c.most_common()) for d, c in conteos.items()},
    }


def casos(registros):
    campos = ("month_start", "borough", "complaint_type", "damage_category")
    comunes = Counter(tuple(f[c] for c in campos) for f in registros)
    elegida = sorted(comunes, key=lambda x: (-comunes[x], x))[0]
    seleccion = dict(zip(campos, elegida))
    opciones = [sorted({f[c] for f in registros}) for c in campos]
    ausente = next((v for v in itertools.product(*opciones) if v not in comunes), None)
    salida = {"todos": {}, "mes": {"month_start": elegida[0]}, "distrito": {"borough": elegida[1]},
              "street": {"complaint_type": TIPOS[0]}, "sidewalk": {"complaint_type": TIPOS[1]},
              "categoria": {"damage_category": elegida[3]}, "combinacion": seleccion}
    if ausente:
        salida["sin_resultados"] = dict(zip(campos, ausente))
    return salida


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    ruta = parser.parse_args().csv
    registros = cargar(ruta)
    print(json.dumps({"sha256": hashlib.sha256(ruta.read_bytes()).hexdigest(),
                      "filas_gold": len(registros),
                      "casos": {k: resumir(registros, v) for k, v in casos(registros).items()}},
                     ensure_ascii=False, indent=2))
