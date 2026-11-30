#!/usr/bin/env python3
"""
LANZADOR DE EXPERIMENTOS (reanudable y en paralelo)
===================================================
Cada ejecución = (versión, instancia, semilla) se lanza en su PROPIA carpeta
   experimentos/<version>/<instancia>_<semilla>/
porque la aplicación nombra el log solo con algoritmo+instancia+semilla (sin la versión):
si dos versiones compartieran carpeta, una pisaría el log de la otra.

Al terminar cada ejecución se extrae el resultado y se guarda en resultado.json; si
relanzas el script, las ejecuciones ya hechas se saltan (puedes parar con Ctrl+C y seguir).

Ejemplos
  python scripts/lanzar.py --quien david --workers 2        # reparto de David (SCH+SHMP+LK)
  python scripts/lanzar.py --quien juanlu --workers 2       # reparto de Juanlu (SHMM)
  python scripts/lanzar.py --versiones SCH_a1b2 --workers 1
  python scripts/lanzar.py --prueba                          # ensayo de 2 s con wi29/dj38
  python scripts/lanzar.py --quien david --listar            # solo cuenta y estima tiempo
"""
import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from pathlib import Path

import ajustes as A
import comun as C

lock = threading.Lock()
procesos = set()


def tareas(versiones, instancias, semillas):
    out = []
    for v in versiones:
        for inst in instancias:
            for s in semillas:
                out.append((v, inst, s))
    return out



def log_completo(carpeta):
    """True si el PDF del log existe, termina en %%EOF y su tamaño ya no cambia."""
    pdfs = list((carpeta / "log").glob("*.pdf"))
    if not pdfs:
        return False
    pdf = pdfs[0]
    try:
        t1 = pdf.stat().st_size
        with open(pdf, "rb") as f:
            f.seek(max(0, t1 - 1024))
            cola = f.read()
        return b"%%EOF" in cola
    except OSError:
        return False


def esperar_fin(p, carpeta, limite):
    """La aplicación deja la JVM viva ~60 s tras terminar (hilos del pool). En cuanto el
    log PDF está completo se cierra el proceso: no cambia ningún resultado y ahorra 1 min/ejecución."""
    t0 = time.time()
    estable = 0
    while p.poll() is None:
        if time.time() - t0 > limite:
            raise TimeoutError
        estable = estable + 1 if log_completo(carpeta) else 0
        if estable >= 3:               # 3 sondeos seguidos (~3 s) con el PDF cerrado
            p.terminate()
            try:
                p.wait(timeout=10)
            except subprocess.TimeoutExpired:
                p.kill()
            return
        time.sleep(1)

def ejecutar(tarea, args, maquina):
    v, inst, semilla = tarea
    carpeta = A.DIR_EXPERIMENTOS / v["id"] / f"{inst}_{semilla}"
    res = carpeta / "resultado.json"
    if res.exists() and not args.rehacer:
        return tarea, "saltada", 0.0
    fichero = C.fichero_instancia(inst)
    if fichero is None:
        return tarea, f"ERROR: falta el fichero de la instancia {inst} en instancias/", 0.0
    if carpeta.exists():
        shutil.rmtree(carpeta)
    (carpeta / "log").mkdir(parents=True)
    shutil.copy(fichero, carpeta / fichero.name)
    (carpeta / "cfg.txt").write_text(
        C.texto_config(v, fichero.name, [semilla], args.segundos, args.iteraciones))
    cmd = ["java"] + ([f"-Xmx{args.xmx}"] if args.xmx else []) + ["-jar", str(A.JAR), "cfg.txt"]
    t0 = time.time()
    try:
        p = subprocess.Popen(cmd, cwd=carpeta, stdout=open(carpeta / "salida.txt", "w"),
                             stderr=subprocess.STDOUT)
        with lock:
            procesos.add(p)
        try:
            esperar_fin(p, carpeta, args.segundos * 3 + 900)
        except TimeoutError:
            p.kill()
            return tarea, "ERROR: timeout", time.time() - t0
        finally:
            with lock:
                procesos.discard(p)
    except FileNotFoundError:
        return tarea, "ERROR: no se encuentra 'java' (instala Java 15 o superior)", 0.0
    real = time.time() - t0
    pdfs = list((carpeta / "log").glob("*.pdf"))
    if not pdfs:
        return tarea, "ERROR: la aplicación no generó el log (mira salida.txt)", real
    pdf = pdfs[0]
    d = C.parsear_texto_log(C.texto_pdf(pdf))
    if d is None:
        return tarea, "ERROR: no se pudo leer el log PDF", real
    d["version_esperada"] = v["id"]
    fila = C.fila_csv(d, maquina, datetime.now().isoformat(timespec="seconds"), f"{real:.1f}")
    if fila["version"] != v["id"]:
        return tarea, f"ERROR: el log dice {fila['version']} pero se lanzó {v['id']}", real
    res.write_text(json.dumps(fila, ensure_ascii=False))
    mb = pdf.stat().st_size / 1e6
    if mb > A.MAX_MB_PDF_CONSERVAR:
        (carpeta / "resumen_log.txt").write_text(C.texto_pdf(pdf, 3))
        pdf.unlink()
    return tarea, "ok", real


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--quien", choices=list(A.REPARTO), help="reparto de cómputo por alumno")
    ap.add_argument("--grupo", choices=["SCH", "SHMP", "SHMM", "LK"], nargs="+")
    ap.add_argument("--versiones", nargs="+", help="ids concretos, p.ej. SCH_a1b2 SHMP_a1b1_R1")
    ap.add_argument("--instancias", nargs="+", default=A.INSTANCIAS)
    ap.add_argument("--semillas", nargs="+", type=int, default=A.SEMILLAS)
    ap.add_argument("--segundos", type=int, default=A.SEGUNDOS)
    ap.add_argument("--iteraciones", type=int, default=A.ITERACIONES)
    ap.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) // 2))
    ap.add_argument("--xmx", default=None, help="memoria JVM, p.ej. 2g")
    ap.add_argument("--rehacer", action="store_true", help="repetir también las ya hechas")
    ap.add_argument("--listar", action="store_true", help="no ejecuta: cuenta y estima")
    ap.add_argument("--prueba", action="store_true",
                    help="ensayo rápido: wi29 y dj38, 1 semilla, 2 s (resultados NO válidos)")
    args = ap.parse_args()

    todas = C.todas_las_versiones()
    if args.versiones:
        sel = [v for v in todas if v["id"] in args.versiones]
        faltan = set(args.versiones) - {v["id"] for v in sel}
        if faltan:
            sys.exit(f"Versiones desconocidas: {faltan}. Mira scripts/generar_configs.py --listar")
    elif args.grupo:
        sel = [v for v in todas if v["alg"] in args.grupo]
    elif args.quien:
        sel = [v for v in todas if v["alg"] in A.REPARTO[args.quien]]
    else:
        sel = todas
    if args.prueba:
        args.instancias, args.semillas, args.segundos = ["wi29", "dj38"], args.semillas[:1], 2
        sel = [v for v in sel if v["id"] in ("SCH_a1b1", "SHMP_a1b1_R1", "SHMM_a1b1_R1_S1", "LK")] or sel[:4]
        global_exp = A.DIR_EXPERIMENTOS / "_prueba"
        A.DIR_EXPERIMENTOS = global_exp
        print(">> MODO PRUEBA: resultados en experimentos/_prueba (no usar para la memoria)")

    ts = tareas(sel, args.instancias, args.semillas)
    pend = [t for t in ts if args.rehacer or not (A.DIR_EXPERIMENTOS / t[0]["id"] / f"{t[1]}_{t[2]}" / "resultado.json").exists()]
    # Cota superior: todas las ejecuciones agotan el tiempo. Estimación "realista": en un equipo de referencia
    # ch130/pr144/a280 terminan por las 10000 iteraciones antes de los 600 s y u1060 agota el tiempo.
    def seg_max(t):
        return 20 if t[0]["alg"] == "LK" else args.segundos + (50 if t[1] == "u1060" else 5)

    def seg_real(t):
        if t[0]["alg"] == "LK":
            return 20
        tipico = {"ch130": 80, "pr144": 90, "a280": 300}.get(t[1])
        return (min(args.segundos, tipico) + 5) if tipico else args.segundos + (50 if t[1] == "u1060" else 5)

    cota = sum(seg_max(t) for t in pend)
    real = sum(seg_real(t) for t in pend)
    print(f"Versiones: {len(sel)} | ejecuciones totales: {len(ts)} | pendientes: {len(pend)}")
    print(f"Estimación con {args.workers} proceso(s) en paralelo: ~{real / args.workers / 3600:.1f} h "
          f"(secuencial ~{real / 3600:.1f} h); cota máxima {cota / args.workers / 3600:.1f} h. "
          f"Medidlo en vuestro equipo con el piloto.")
    if args.listar or not pend:
        return
    faltan = [i for i in args.instancias if C.fichero_instancia(i) is None]
    if faltan:
        sys.exit(f"Faltan ficheros .tsp en instancias/: {faltan} (ch130 hay que copiarlo de la práctica 1)")
    if not shutil.which("java"):
        sys.exit("No encuentro 'java'. Instala Java 15 o superior (con Java 8 la aplicación no funciona).")
    if not A.JAR.exists():
        sys.exit(f"No encuentro {A.JAR}")
    maquina = platform.node()
    hechas = errores = 0
    t0 = time.time()
    try:
        with ThreadPoolExecutor(max_workers=args.workers) as ex:
            futs = [ex.submit(ejecutar, t, args, maquina) for t in pend]
            for f in as_completed(futs):
                (v, inst, s), estado, seg = f.result()
                hechas += 1
                if estado.startswith("ERROR"):
                    errores += 1
                trans = time.time() - t0
                eta = trans / hechas * (len(pend) - hechas)
                print(f"[{hechas}/{len(pend)}] {v['id']:<18} {inst:<6} semilla {s}: {estado} "
                      f"({seg:.0f}s) | transcurrido {trans / 3600:.2f} h, quedan ~{eta / 3600:.2f} h",
                      flush=True)
    except KeyboardInterrupt:
        print("\nInterrumpido: matando procesos Java. Vuelve a lanzar el mismo comando para continuar.")
        with lock:
            for p in list(procesos):
                p.kill()
        sys.exit(1)
    print(f"Terminado. Errores: {errores}. Siguiente paso: python scripts/consolidar.py")


if __name__ == "__main__":
    main()
