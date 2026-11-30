"""Pruebas sobre las exportaciones REALES de Gold (carpeta exports/).

No usan datos sintéticos: leen los CSV generados por el notebook y verifican que cuadren entre sí.
Se ejecutan desde la raíz del proyecto:  python -m unittest discover -s tests -v
"""
import csv
import re
import unittest
from collections import defaultdict
from pathlib import Path

EXPORTS = Path(__file__).resolve().parents[1] / "exports"
TIPOS = {"Street Condition", "Sidewalk Condition"}
DISTRITOS = {"BRONX", "BROOKLYN", "MANHATTAN", "QUEENS", "STATEN ISLAND", "SIN DISTRITO"}
CABECERAS = {
    "monthly_complaints": ["month_start", "complaint_type", "complaint_count", "report_year", "report_month", "previous", "change", "change_pct"],
    "borough_complaints": ["complaint_type", "borough", "complaint_count", "share_pct", "ranking"],
    "damage_categories": ["complaint_type", "damage_category", "complaint_count", "share_pct", "ranking"],
    "zipcode_complaints": ["complaint_type", "zipcode", "complaint_count", "share_pct", "ranking"],
    "dashboard_dataset": ["month_start", "borough", "zipcode", "complaint_type", "damage_category", "complaint_count"],
}


def leer(nombre):
    ruta = EXPORTS / f"{nombre}.csv"
    with ruta.open(encoding="utf-8", newline="") as flujo:  # UTF-8 estricto: falla si hay bytes inválidos
        return list(csv.DictReader(flujo))


@unittest.skipUnless((EXPORTS / "dashboard_dataset.csv").is_file(), "faltan las exportaciones")
class ExportacionesGold(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.t = {n: leer(n) for n in CABECERAS}
        cls.total = sum(int(r["complaint_count"]) for r in cls.t["dashboard_dataset"])

    def test_cabeceras(self):
        for nombre, esperado in CABECERAS.items():
            with (EXPORTS / f"{nombre}.csv").open(encoding="utf-8") as f:
                self.assertEqual(next(csv.reader(f)), esperado, nombre)

    def test_mensual_24_combinaciones_en_2025(self):
        filas = self.t["monthly_complaints"]
        self.assertEqual(len(filas), 24)
        self.assertEqual({r["month_start"] for r in filas}, {f"2025-{m:02d}-01" for m in range(1, 13)})
        self.assertEqual({r["complaint_type"] for r in filas}, TIPOS)
        self.assertEqual(sum(int(r["complaint_count"]) for r in filas), self.total)

    def test_dashboard_sin_granularidad_repetida(self):
        llaves = [(r["month_start"], r["borough"], r["zipcode"], r["complaint_type"], r["damage_category"]) for r in self.t["dashboard_dataset"]]
        self.assertEqual(len(llaves), len(set(llaves)))
        self.assertTrue(all(int(r["complaint_count"]) > 0 for r in self.t["dashboard_dataset"]))

    def test_zip_es_texto_de_cinco_digitos_o_vacio(self):
        for r in self.t["dashboard_dataset"]:
            self.assertTrue(r["zipcode"] == "" or re.fullmatch(r"[0-9]{5}", r["zipcode"]), r["zipcode"])
        for r in self.t["zipcode_complaints"]:
            self.assertRegex(r["zipcode"], r"^[0-9]{5}$")

    def test_totales_coinciden_entre_tablas(self):
        for nombre in ("borough_complaints", "damage_categories"):
            self.assertEqual(sum(int(r["complaint_count"]) for r in self.t[nombre]), self.total, nombre)
        con_zip = sum(int(r["complaint_count"]) for r in self.t["dashboard_dataset"] if r["zipcode"] != "")
        self.assertEqual(sum(int(r["complaint_count"]) for r in self.t["zipcode_complaints"]), con_zip)

    def test_porcentajes_suman_cien_por_tipo(self):
        for nombre in ("borough_complaints", "damage_categories", "zipcode_complaints"):
            suma = defaultdict(float)
            for r in self.t[nombre]:
                suma[r["complaint_type"]] += float(r["share_pct"])
            self.assertEqual(set(suma), TIPOS)
            for tipo, valor in suma.items():
                self.assertAlmostEqual(valor, 100.0, places=4, msg=f"{nombre}/{tipo}")

    def test_distritos_oficiales(self):
        self.assertTrue({r["borough"] for r in self.t["borough_complaints"]} <= DISTRITOS)
        oficiales = {r["borough"] for r in self.t["borough_complaints"]} - {"SIN DISTRITO"}
        self.assertEqual(oficiales, DISTRITOS - {"SIN DISTRITO"})

    def test_ranking_consistente_con_conteos(self):
        for nombre in ("borough_complaints", "damage_categories", "zipcode_complaints"):
            por_tipo = defaultdict(list)
            for r in self.t[nombre]:
                por_tipo[r["complaint_type"]].append((int(r["ranking"]), int(r["complaint_count"])))
            for tipo, pares in por_tipo.items():
                pares.sort()
                conteos = [c for _, c in pares]
                self.assertEqual(conteos, sorted(conteos, reverse=True), f"{nombre}/{tipo}")

    def test_calidad_coincide_con_dashboard(self):
        calidad = {(r["rule"], r["issue"]): int(r["before"]) for r in leer("quality_summary")}
        sin_distrito = sum(int(r["complaint_count"]) for r in self.t["dashboard_dataset"] if r["borough"] == "SIN DISTRITO")
        sin_zip = sum(int(r["complaint_count"]) for r in self.t["dashboard_dataset"] if r["zipcode"] == "")
        self.assertEqual(calidad[("RQ-05", "Distrito sin identificar")], sin_distrito)
        self.assertEqual(calidad[("RQ-06", "ZIP inválido o ausente")], sin_zip)


if __name__ == "__main__":
    unittest.main()
