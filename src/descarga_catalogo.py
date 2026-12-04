"""Prueba mínima de viabilidad (paso T3).

Consulta una sola vez `package_list` en el portal y muestra el resultado.
No descarga datasets ni archivos. No requiere claves ni tokens.
El resultado se anota a mano en docs/fuentes.md (fila S-01).
"""
import hashlib
import sys
import time
from datetime import datetime, timezone

import requests

BASE_URL = "https://www.datosabiertos.gob.pe"  # a confirmar con esta prueba
ENDPOINT = "/api/3/action/package_list"
HEADERS = {"User-Agent": "calidad-datos-abiertos-peru (proyecto academico, UCV)"}
TIMEOUT = 30


def main() -> int:
    url = BASE_URL + ENDPOINT
    fecha = datetime.now(timezone.utc).isoformat(timespec="seconds")
    print(f"Fecha (UTC): {fecha}")
    print(f"URL: {url}")

    inicio = time.time()
    try:
        r = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
    except requests.RequestException as e:
        print(f"ERROR de conexión: {type(e).__name__}: {e}")
        return 1
    segundos = round(time.time() - inicio, 2)

    print(f"Código de respuesta: {r.status_code}")
    print(f"Content-Type: {r.headers.get('Content-Type')}")
    print(f"Tiempo: {segundos} s")
    print(f"Tamaño: {len(r.content)} bytes")
    print(f"SHA-256: {hashlib.sha256(r.content).hexdigest()}")

    try:
        datos = r.json()
    except ValueError:
        print("La respuesta no es JSON. Primeros 200 caracteres:")
        print(r.text[:200])
        return 1

    resultado = datos.get("result")
    print(f"success: {datos.get('success')}")
    if isinstance(resultado, list):
        print(f"Número de datasets en package_list: {len(resultado)}")
        print(f"Primeros 3 identificadores: {resultado[:3]}")
    else:
        print(f"'result' no es una lista. Tipo: {type(resultado).__name__}")
        return 1

    return 0 if r.status_code == 200 and datos.get("success") else 1


if __name__ == "__main__":
    sys.exit(main())