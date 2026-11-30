"""Extracción pública NYC 311. Una instantánea nueva por directorio de ejecución."""
import argparse
import hashlib
import json
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

DATASET = "erm2-nwe9"
ENDPOINT = f"https://data.cityofnewyork.us/resource/{DATASET}.json"
FIELDS = "unique_key,created_date,closed_date,complaint_type,descriptor,borough,incident_zip,status,latitude,longitude,agency".split(",")
TYPES = {"street": "Street Condition", "sidewalk": "Sidewalk Condition"}


def fetch(params):
    url = ENDPOINT + "?" + urlencode(params)
    for attempt in range(5):
        try:
            req = Request(url, headers={"User-Agent": "BigData-Equipo08/1.0"})
            with urlopen(req, timeout=100) as response:
                result = json.load(response)
            if not isinstance(result, list):
                raise ValueError(f"Respuesta inesperada en {url}")
            return result
        except (OSError, TimeoutError, URLError) as exc:
            if isinstance(exc, HTTPError) and exc.code not in (408, 429, 500, 502, 503, 504):
                raise
            if attempt == 4:
                raise
            print(f"Reintento {attempt+1}: {exc}", flush=True)
            time.sleep(2 ** (attempt+1))


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest() if hasattr(hashlib, "file_digest") else hashlib.sha256(stream.read()).hexdigest()


def extract(directory, page_size=12000):
    if not 1 <= page_size <= 50000:
        raise ValueError("page_size debe estar entre 1 y 50000")
    root = Path(directory)
    root.mkdir(parents=True, exist_ok=True)
    manifest = root / "manifest.json"
    if manifest.is_file():
        previous = json.loads(manifest.read_text())
        if previous["status"] == "complete":
            for subset in previous["subsets"]:
                for page in subset["files"]:
                    assert digest(root / page["name"]) == page["sha256"], page["name"]
            return previous
    if any(root.iterdir()):
        raise ValueError(f"Directorio ocupado o incompleto. Conserve la evidencia y use otro: {root}")
    record = dict(dataset=DATASET, url=ENDPOINT, fields=FIELDS,
                  extracted_at=datetime.now(timezone.utc).isoformat(), status="running", subsets=[])
    try:
        for source, kind in TYPES.items():
            where = f"created_date >= '2025-01-01T00:00:00' AND created_date < '2026-01-01T00:00:00' AND complaint_type='{kind}'"
            def expected():
                return int(fetch({"$where": where, "$select": "count(*) as total"})[0]["total"])
            count = expected()
            assert count > 0, kind
            subset = dict(source=source, complaint_type=kind, where=where, expected=count, downloaded=0,
                          files=[], date_min=None, date_max=None, format="JSON Lines, UTF-8")
            record["subsets"].append(subset)
            seen = set()
            for offset in range(0, count, page_size):
                rows = fetch({"$select": ",".join(FIELDS), "$where": where, "$limit": page_size,
                              "$offset": offset, "$order": "unique_key ASC"})
                assert len(rows) == min(page_size,count-offset), (kind,offset,len(rows))
                for row in rows:
                    key, date = row.get("unique_key"), row.get("created_date", "")
                    assert key and key not in seen and date.startswith("2025-") and row["complaint_type"] == kind
                    seen.add(key)
                    subset["date_min"] = min(subset["date_min"] or date, date)
                    subset["date_max"] = max(subset["date_max"] or date, date)
                path = root / f"{source}_{offset:08d}.jsonl"
                with path.open("x", encoding="utf-8") as stream:
                    for row in rows:
                        stream.write(json.dumps(row, ensure_ascii=False, separators=(",", ":"))+"\n")
                subset["files"].append(dict(name=path.name, bytes=path.stat().st_size, sha256=digest(path), rows=len(rows)))
                subset["downloaded"] += len(rows)
                print(f"{source} {subset['downloaded']}/{count}",flush=True)
                time.sleep(.2)
            subset["expected_after"] = expected()
            assert count == subset["expected_after"] == subset["downloaded"], "El origen cambió durante la extracción"
        record["status"] = "complete"
    except BaseException as exc:
        record.update(status="incomplete", error=repr(exc))
        raise
    finally:
        manifest.write_text(json.dumps(record, ensure_ascii=False, indent=2),encoding="utf-8")
    return record


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory",help="Directorio vacío o extracción completa ya verificada")
    parser.add_argument("--page-size",type=int,default=12000)
    args=parser.parse_args()
    extract(args.directory,args.page_size)
