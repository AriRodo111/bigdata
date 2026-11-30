"""Verifica el cruce muchos-a-uno entre Gold y el directorio independiente de DCP."""
import csv
import json
import sqlite3
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]


def verificar(exportacion, catalogo):
    with sqlite3.connect(":memory:") as db:
        db.executescript("""
            CREATE TABLE distrito(codigo TEXT PRIMARY KEY, nombre TEXT UNIQUE NOT NULL);
            CREATE TABLE solicitudes(borough TEXT NOT NULL, cantidad INTEGER NOT NULL);
        """)
        with catalogo.open(encoding="utf-8", newline="") as f:
            db.executemany("INSERT INTO distrito VALUES (?, ?)",
                           [(r["borocode"], r["boroname"].strip().upper()) for r in csv.DictReader(f)])
        with exportacion.open(encoding="utf-8", newline="") as f:
            db.executemany("INSERT INTO solicitudes VALUES (?, ?)",
                           ((r["borough"], int(r["complaint_count"])) for r in csv.DictReader(f)))
        dimension = db.execute("SELECT COUNT(*) FROM distrito").fetchone()[0]
        assert dimension == 5, "Revisar la versión de DCP y la cobertura del catálogo."
        before = db.execute("SELECT COUNT(*), SUM(cantidad) FROM solicitudes").fetchone()
        join = " FROM solicitudes s LEFT JOIN distrito d ON UPPER(TRIM(s.borough)) = d.nombre"
        after = db.execute("SELECT COUNT(*), SUM(cantidad)" + join).fetchone()
        assert before == after, "La unión alteró el grano o la medida."
        detalle = db.execute("SELECT s.borough, d.codigo, SUM(cantidad)" + join +
                             " GROUP BY s.borough, d.codigo ORDER BY SUM(cantidad) DESC").fetchall()
        assert {r[1] for r in detalle if r[1]} == set("12345")
        return dict(filas_antes=before[0], filas_despues=after[0], solicitudes_antes=before[1],
                    solicitudes_despues=after[1], distritos_catalogo=dimension,
                    sin_correspondencia=sum(n for _, codigo, n in detalle if codigo is None),
                    detalle=[dict(distrito=b, codigo=c, solicitudes=n) for b,c,n in detalle])


if __name__ == "__main__":
    resultado = verificar(PROJECT/"exports/dashboard_dataset.csv", PROJECT/"referencias/boroughs_dcp.csv")
    print(json.dumps(resultado, ensure_ascii=False, indent=2))
