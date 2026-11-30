#!/usr/bin/env python3
"""Muestra cuántas ejecuciones hay hechas por versión (mira experimentos/ y los csv)."""
from pathlib import Path

import ajustes as A
import comun as C


def main():
    esperado = len(A.INSTANCIAS) * len(A.SEMILLAS)
    total = 0
    for v in C.todas_las_versiones():
        n = len(list((A.DIR_EXPERIMENTOS / v["id"]).glob("*/resultado.json")))
        total += n
        marca = "OK" if n == esperado else ("..." if n else "")
        print(f"{v['id']:<18} {n:>2}/{esperado} {marca}")
    print(f"\nTotal en este equipo: {total}/{esperado * len(C.todas_las_versiones())}")
    for f in sorted(A.DIR_DATOS.glob("resultados_*.csv")):
        print("CSV:", f.name, f"({sum(1 for _ in open(f, encoding='utf-8')) - 1} filas)")


if __name__ == "__main__":
    main()
