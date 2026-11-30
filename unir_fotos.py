"""
Une todas las fotos de datos_gbfs/ en una sola tabla (para analizar en Python o Power BI).

Uso (necesita pandas:  pip install pandas pyarrow):
  python unir_fotos.py                 -> estado_estaciones.parquet
  python unir_fotos.py --csv           -> estado_estaciones.csv
"""
import glob
import sys

import pandas as pd

ficheros = sorted(glob.glob("datos_gbfs/*/*.csv.gz"))
df = pd.concat((pd.read_csv(f) for f in ficheros), ignore_index=True)
df["captura_utc"] = pd.to_datetime(df["captura_utc"], utc=True)
df["captura_madrid"] = df["captura_utc"].dt.tz_convert("Europe/Madrid")
df = df.drop_duplicates(["captura_utc", "station_id"])
print(f"{len(ficheros)} fotos, {len(df):,} filas, {df['station_id'].nunique()} estaciones")
if "--csv" in sys.argv:
    df.to_csv("estado_estaciones.csv", index=False)
else:
    df.to_parquet("estado_estaciones.parquet", index=False)
