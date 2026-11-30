"""
Toma UNA foto del estado de todas las estaciones BiciMAD (feed GBFS abierto)
y la guarda comprimida en:  datos_gbfs/AAAA-MM-DD/HHMM.csv.gz  (hora UTC)

Además guarda una vez al día la ficha de estaciones (nombre, coordenadas, capacidad):
  datos_gbfs/AAAA-MM-DD/station_information.json.gz

Pensado para ejecutarse desde GitHub Actions. Solo usa la biblioteca estándar.
"""
import csv
import gzip
import io
import json
import os
import urllib.request
from datetime import datetime, timezone

BASE = "https://madrid.publicbikesystem.net/customer/gbfs/v2/es"
CARPETA = "datos_gbfs"
CAMPOS = ["captura_utc", "station_id", "num_bikes_available", "num_docks_available",
          "num_bikes_disabled", "num_docks_disabled", "status", "is_renting",
          "is_returning", "last_reported"]


def leer(feed):
    req = urllib.request.Request(f"{BASE}/{feed}", headers={"User-Agent": "tfm-bicimad-recolector"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def main():
    ahora = datetime.now(timezone.utc)
    dia = os.path.join(CARPETA, ahora.strftime("%Y-%m-%d"))
    os.makedirs(dia, exist_ok=True)

    info = os.path.join(dia, "station_information.json.gz")
    if not os.path.exists(info):
        with gzip.open(info, "wt", encoding="utf-8") as f:
            json.dump(leer("station_information"), f, ensure_ascii=False)

    datos = leer("station_status")
    captura = datetime.fromtimestamp(int(datos.get("last_updated") or ahora.timestamp()),
                                     tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=CAMPOS, extrasaction="ignore")
    w.writeheader()
    for e in datos["data"]["stations"]:
        w.writerow({**e, "captura_utc": captura})
    ruta = os.path.join(dia, ahora.strftime("%H%M") + ".csv.gz")
    with gzip.open(ruta, "wt", encoding="utf-8", newline="") as f:
        f.write(buf.getvalue())
    print(f"{captura}: {len(datos['data']['stations'])} estaciones -> {ruta}")


if __name__ == "__main__":
    main()
