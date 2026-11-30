# Recolector BiciMAD (TFM)

Guarda automáticamente, cada 15 minutos, el estado de todas las estaciones de BiciMAD
(bicis y anclajes libres) a partir del feed GBFS abierto de EMT Madrid:
https://madrid.publicbikesystem.net/customer/gbfs/v2/gbfs.json

- `recolector_actions.py`: toma una foto y la guarda en `datos_gbfs/AAAA-MM-DD/HHMM.csv.gz` (hora UTC).
- `.github/workflows/recoger.yml`: lo ejecuta GitHub Actions cada 15 minutos.
- `unir_fotos.py`: une todas las fotos en una tabla para el análisis.

Notas:
- GitHub puede retrasar unos minutos las ejecuciones programadas o saltarse alguna en horas de mucha carga.
- Las horas de los ficheros están en UTC; `unir_fotos.py` añade la columna `captura_madrid`.
- Fuente de los datos: EMT Madrid / Ayuntamiento de Madrid, datos abiertos.
