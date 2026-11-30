#!/usr/bin/env python3
"""
DIBUJA EL RECORRIDO DE UNA SOLUCIÓN (para la memoria)
=====================================================
Lee la ruta guardada en datos/resultados_*.csv y las coordenadas del .tsp.

  python scripts/dibujar_ruta.py --mejores            # la mejor ejecución global de cada instancia
  python scripts/dibujar_ruta.py --version SHMP_a1b1_R1 --instancia a280 --semilla 77693894
  python scripts/dibujar_ruta.py --version SHMP_a1b1_R1 --instancia u1060   # mejor semilla de esa versión

Salida: memoria/figuras/ruta_<instancia>_<version>.pdf  (y .png)
"""
import argparse
import sys

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import ajustes as A
import comun as C


def dibujar(fila, destino):
    coords = C.leer_tsp(C.fichero_instancia(fila["instancia"]))
    ruta = [int(x) for x in str(fila["ruta"]).split()]
    pts = [coords[c] for c in ruta] + [coords[ruta[0]]]
    xs, ys = zip(*pts)
    fig, ax = plt.subplots(figsize=(5.2, 4.6))
    ax.plot(xs, ys, "-", lw=0.7 if len(ruta) > 300 else 1.0, color="#0072B2", zorder=1)
    cx, cy = zip(*[coords[c] for c in ruta])
    ax.scatter(cx, cy, s=6 if len(ruta) > 300 else 14, color="#D55E00", zorder=2)
    ax.set_aspect("equal", adjustable="datalim")
    ax.set_title(f"{fila['instancia']} · {C.etiqueta_texto(fila['version'])} · coste {fila['coste']:,.1f}".replace(",", " "),
                 fontsize=9)
    ax.set_xticks([]); ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_visible(False)
    fig.tight_layout()
    A.DIR_FIGURAS.mkdir(parents=True, exist_ok=True)
    fig.savefig(destino)
    fig.savefig(str(destino).replace(".pdf", ".png"), dpi=200)
    plt.close(fig)
    print("->", destino)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--mejores", action="store_true")
    ap.add_argument("--version")
    ap.add_argument("--instancia")
    ap.add_argument("--semilla", type=int)
    args = ap.parse_args()
    ficheros = sorted(A.DIR_DATOS.glob("resultados_*.csv"))
    if not ficheros:
        sys.exit("No hay datos/resultados_*.csv")
    df = pd.concat([pd.read_csv(f, dtype={"ruta": str}) for f in ficheros]).sort_values("fecha")
    df = df.drop_duplicates(["version", "instancia", "semilla"], keep="last")
    if args.mejores:
        for inst in A.INSTANCIAS:
            s = df[df["instancia"] == inst]
            if s.empty:
                continue
            f = s.loc[s["coste"].idxmin()]
            dibujar(f, A.DIR_FIGURAS / f"ruta_{inst}_{f['version']}.pdf")
        return
    if not (args.version and args.instancia):
        sys.exit("Indica --mejores o bien --version e --instancia")
    s = df[(df["version"] == args.version) & (df["instancia"] == args.instancia)]
    if args.semilla:
        s = s[s["semilla"] == args.semilla]
    if s.empty:
        sys.exit("No hay esa ejecución")
    f = s.loc[s["coste"].idxmin()]
    dibujar(f, A.DIR_FIGURAS / f"ruta_{args.instancia}_{args.version}.pdf")


if __name__ == "__main__":
    main()
