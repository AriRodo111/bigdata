"""Prueba de extremo a extremo del notebook con datos SINTÉTICOS (solo para pruebas, nunca para resultados).

Se crea una instantánea mínima con casos conocidos (clave inválida, año distinto, tipo cruzado, duplicado,
clave compartida entre fuentes, ZIP mal formado, distrito desconocido...) y se ejecuta el script real del notebook
en modo local (Spark local, Parquet). Es una comprobación local: no sustituye la ejecución en Databricks.
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "notebooks" / "Proyecto_Final_Databricks.py"
FIELDS = "unique_key,created_date,closed_date,complaint_type,descriptor,borough,incident_zip,status,latitude,longitude,agency".split(",")


def fila(key, created, tipo, descriptor="Pothole", borough="QUEENS", zip_="11101", closed="", lat="40.70", lon="-73.90"):
    d = dict(unique_key=key, created_date=created, complaint_type=tipo, descriptor=descriptor, borough=borough,
             incident_zip=zip_, status="Closed", agency="DOT", latitude=lat, longitude=lon)
    if closed:
        d["closed_date"] = closed
    return {k: v for k, v in d.items() if v != ""}


ST, SW = "Street Condition", "Sidewalk Condition"
STREET = [
    fila("1001", "2025-01-15T10:00:00.000", ST, closed="2025-01-16T10:00:00.000"),
    fila("1002", "2025-02-10T09:00:00.000", ST, descriptor="Cave-in", borough="BROOKLYN", zip_="", lat="", lon=""),
    fila("1003", "2025-03-05T08:00:00.000", ST),
    fila("1003", "2025-03-05T08:00:00.000", ST),                                   # copia exacta -> RQ-09
    fila("1004", "2024-12-31T23:00:00.000", ST),                                   # año 2024 -> RQ-03
    fila("1005", "2025-04-01T08:00:00.000", SW),                                   # tipo cruzado -> RQ-04
    fila("ABC", "2025-04-02T08:00:00.000", ST),                                    # clave inválida -> RQ-01
    fila("1007", "2025-05-02T08:00:00.000", ST, borough="UNSPECIFIED"),            # SIN DISTRITO
    fila("1008", "2025-06-02T08:00:00.000", ST, descriptor=""),                    # SIN CATEGORÍA
    fila("1009", "2025-07-02T08:00:00.000", ST, closed="2025-07-01T08:00:00.000"), # cierre anterior -> marca
    fila("9001", "2025-08-02T08:00:00.000", ST),                                   # clave en ambas fuentes -> RQ-11
]
SIDEWALK = [
    fila("2001", "2025-09-02T08:00:00.000", SW, descriptor="Broken Sidewalk", borough="MANHATTAN", zip_="10001"),
    fila("9001", "2025-08-02T08:00:00.000", SW),                                   # RQ-11
    fila("2002", "2025-10-02T08:00:00.000", SW, zip_="1234"),                      # ZIP mal formado -> nulo
]


def escribir(raiz, fuente, tipo, filas):
    ruta = raiz / f"{fuente}_00000000.jsonl"
    ruta.write_text("".join(json.dumps(f, ensure_ascii=False, separators=(",", ":")) + "\n" for f in filas), encoding="utf-8")
    return dict(source=fuente, complaint_type=tipo, where="sintético", expected=len(filas), downloaded=len(filas), files=[dict(
        name=ruta.name, bytes=ruta.stat().st_size, sha256=hashlib.sha256(ruta.read_bytes()).hexdigest(), rows=len(filas))],
        date_min="2024-12-31", date_max="2025-12-31", format="JSON Lines, UTF-8", expected_after=len(filas))


@unittest.skipUnless(shutil.which("java") and SCRIPT.is_file(), "requiere Java y el script del notebook")
class PipelineSintetico(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        try:
            import pyarrow.parquet  # noqa: F401
            import pyspark  # noqa: F401
        except ImportError:
            raise unittest.SkipTest("requiere pyspark y pyarrow")
        cls.tmp = Path(tempfile.mkdtemp(prefix="equipo08_"))
        raw = cls.tmp / "data" / "raw" / "nyc311_2025"
        raw.mkdir(parents=True)
        manifest = dict(dataset="erm2-nwe9", url="sintético", fields=FIELDS, extracted_at="2026-11-29T00:00:00+00:00",
                        status="complete", subsets=[escribir(raw, "street", ST, STREET), escribir(raw, "sidewalk", SW, SIDEWALK)])
        (raw / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
        env = dict(os.environ, EQUIPO08_PROJECT=str(cls.tmp), EQUIPO08_RUN=str(cls.tmp / "runs"), EQUIPO08_LOCAL="1",
                   SPARK_LOCAL_IP="127.0.0.1", PYSPARK_PYTHON=sys.executable, PYSPARK_DRIVER_PYTHON=sys.executable)
        cls.proc = subprocess.run([sys.executable, str(SCRIPT)], env=env, capture_output=True, text=True, timeout=900)
        run = next((cls.tmp / "runs").glob("*"), None)
        cls.run_dir = run

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def leer(self, capa, nombre):
        import pyarrow.parquet as pq
        return pq.read_table(str(self.run_dir / capa / nombre)).to_pylist()

    def test_el_script_termina_con_todas_las_comprobaciones(self):
        self.assertEqual(self.proc.returncode, 0, self.proc.stderr[-1500:])
        self.assertIn("comprobaciones aprobadas", self.proc.stdout)

    def test_rechazos_por_regla(self):
        rechazos = self.leer("silver", "rejected_records")
        causas = sorted(r["rejection_reason"] for r in rechazos)
        self.assertEqual(causas, ["RQ-01", "RQ-03", "RQ-04", "RQ-09", "RQ-11", "RQ-11"])

    def test_conciliacion_aceptadas_mas_rechazadas_igual_a_originales(self):
        aceptadas = self.leer("silver", "complaints_integrated")
        rechazadas = self.leer("silver", "rejected_records")
        self.assertEqual(len(aceptadas), 8)
        self.assertEqual(len(aceptadas) + len(rechazadas), len(STREET) + len(SIDEWALK))
        claves = [r["complaint_id"] for r in aceptadas]
        self.assertEqual(len(claves), len(set(claves)))

    def test_tratamiento_de_nulos_y_etiquetas(self):
        por_id = {r["complaint_id"]: r for r in self.leer("silver", "complaints_integrated")}
        self.assertEqual(por_id["1007"]["borough"], "SIN DISTRITO")
        self.assertEqual(por_id["1008"]["damage_category"], "SIN CATEGORÍA")
        self.assertIsNone(por_id["1002"]["zipcode"])          # sin ZIP: la queja se conserva
        self.assertIsNone(por_id["2002"]["zipcode"])          # ZIP de 4 dígitos: inválido
        self.assertEqual(por_id["1001"]["zipcode"], "11101")  # ZIP conservado como texto
        self.assertTrue(por_id["1009"]["negative_duration"])
        self.assertFalse(por_id["1002"]["coordinates_valid"])

    def test_la_union_conserva_procedencia_y_tipo(self):
        filas = self.leer("silver", "complaints_integrated")
        self.assertEqual({r["source_dataset"] for r in filas}, {"street", "sidewalk"})
        for r in filas:
            self.assertEqual(r["complaint_type"], ST if r["source_dataset"] == "street" else SW)

    def test_gold_suma_el_total_integrado(self):
        for nombre in ("monthly_complaints", "borough_complaints", "damage_categories", "dashboard_dataset"):
            self.assertEqual(sum(r["complaint_count"] for r in self.leer("gold", nombre)), 8, nombre)
        self.assertEqual(sum(r["complaint_count"] for r in self.leer("gold", "zipcode_complaints")), 6)  # 2 sin ZIP válido
        self.assertEqual(len(self.leer("gold", "monthly_complaints")), 24)


if __name__ == "__main__":
    unittest.main()
