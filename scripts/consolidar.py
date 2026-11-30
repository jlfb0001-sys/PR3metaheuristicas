#!/usr/bin/env python3
"""
CONSOLIDAR RESULTADOS -> datos/resultados_<quien>.csv
=====================================================
Recoge todos los experimentos/**/resultado.json y escribe UN csv (con la ruta incluida).
Cada alumno genera el suyo y se lo pasa al otro; generar_tablas.py lee todos los
datos/resultados_*.csv a la vez (si hay duplicados, gana el más reciente).

  python scripts/consolidar.py --quien david
  python scripts/consolidar.py --quien juanlu
  python scripts/consolidar.py --pdfs ruta/a/carpeta_con_pdfs --quien david   # PDFs sueltos
"""
import argparse
import json
import sys
from datetime import datetime

import ajustes as A
import comun as C


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--quien", default="david")
    ap.add_argument("--pdfs", help="carpeta con PDFs de log sueltos (p.ej. lanzados desde la interfaz)")
    ap.add_argument("--experimentos", default=str(A.DIR_EXPERIMENTOS))
    args = ap.parse_args()

    filas = []
    if args.pdfs:
        from pathlib import Path
        for pdf in sorted(Path(args.pdfs).rglob("*.pdf")):
            d = C.parsear_texto_log(C.texto_pdf(pdf))
            if d:
                filas.append(C.fila_csv(d, args.quien, datetime.now().isoformat(timespec="seconds")))
            else:
                print("saltado (no es un log):", pdf)
    else:
        from pathlib import Path
        for j in sorted(Path(args.experimentos).glob("*/*/resultado.json")):
            filas.append(json.loads(j.read_text()))
    if not filas:
        sys.exit("No hay resultados todavía.")
    salida = A.DIR_DATOS / f"resultados_{args.quien}.csv"
    C.escribir_csv(salida, filas)
    print(f"{len(filas)} ejecuciones -> {salida}")

    # Resumen de cobertura
    esperado = len(A.INSTANCIAS) * len(A.SEMILLAS)
    cuenta = {}
    for f in filas:
        cuenta[f["version"]] = cuenta.get(f["version"], 0) + 1
    for v in C.todas_las_versiones():
        if v["id"] in cuenta:
            n = cuenta[v["id"]]
            print(f"  {v['id']:<18} {n:>2}/{esperado} {'OK' if n == esperado else '<-- INCOMPLETA'}")


if __name__ == "__main__":
    main()
