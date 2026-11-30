#!/usr/bin/env python3
"""
Genera (o lista) los ficheros config.txt de las 22 versiones, SOLO para consultarlos o para
usarlos a mano en la aplicación. lanzar.py los genera solo; no hace falta ejecutar esto.

  python scripts/generar_configs.py --listar
  python scripts/generar_configs.py            # escribe config_versiones/<id>.txt (4 instancias x 3 semillas)
"""
import argparse

import ajustes as A
import comun as C


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--listar", action="store_true")
    args = ap.parse_args()
    vs = C.todas_las_versiones()
    if args.listar:
        print(f"{'id':<18} descripción")
        for i, v in enumerate(vs, 1):
            print(f"{v['id']:<18} {C.etiqueta_texto(v)}")
        print(f"\n{len(vs)} versiones (21 de hormigas + Lin-Kernighan)")
        return
    destino = A.RAIZ / "config_versiones"
    destino.mkdir(exist_ok=True)
    for v in vs:
        ficheros = [C.fichero_instancia(i).name for i in A.INSTANCIAS if C.fichero_instancia(i)]
        txt = C.texto_config(v, " ".join(ficheros), A.SEMILLAS, A.SEGUNDOS, A.ITERACIONES)
        (destino / f"{v['id']}.txt").write_text(txt)
    print(f"{len(vs)} ficheros en {destino}")


if __name__ == "__main__":
    main()
