"""Los registros sintéticos de estas pruebas nunca pasan a las exportaciones."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
import ingestion


def fake_api(params):
    sidewalk = "Sidewalk Condition" in params["$where"]
    if params["$select"].startswith("count"):
        return [{"total":"2"}]
    index = params["$offset"]
    return [{"unique_key":str(10*sidewalk+index),"created_date":"2025-06-05T12:00:00.000",
             "complaint_type":"Sidewalk Condition" if sidewalk else "Street Condition"}]


class ExtractTest(unittest.TestCase):
    @patch("ingestion.time.sleep")
    @patch("ingestion.fetch",side_effect=fake_api)
    def test_paginate_reuse_and_tamper(self, fetch, sleep):
        with tempfile.TemporaryDirectory() as tmp:
            manifest = ingestion.extract(tmp,page_size=1)
            self.assertEqual([s["downloaded"] for s in manifest["subsets"]],[2,2])
            calls=fetch.call_count
            self.assertEqual(ingestion.extract(tmp),manifest)
            self.assertEqual(calls,fetch.call_count)
            (Path(tmp)/manifest["subsets"][0]["files"][0]["name"]).write_text("modificado")
            with self.assertRaises(AssertionError):
                ingestion.extract(tmp)

    @patch("ingestion.fetch",return_value=[{"total":"0"}])
    def test_empty_is_incomplete(self,fetch):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(AssertionError):
                ingestion.extract(tmp)
            self.assertEqual(json.loads((Path(tmp)/"manifest.json").read_text())["status"],"incomplete")
            with self.assertRaises(ValueError):
                ingestion.extract(tmp)
