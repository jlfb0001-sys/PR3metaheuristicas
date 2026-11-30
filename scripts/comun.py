"""Funciones comunes: versiones, ficheros de configuración, lectura de logs PDF, CSV."""
import csv
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import ajustes as A

# ----------------------------------------------------------------------------
# VERSIONES (las 21 de hormigas + Lin-Kernighan)
# ----------------------------------------------------------------------------

def _bool(b):
    return "true" if b else "false"


def id_version(alg, alfa=None, beta=None, reinic=None, suav=None):
    """Identificador único y legible de una versión: SCH_a1b2, SHMP_a1b1_R1, SHMM_a2b1_R0_S1."""
    if alg == "LK":
        return "LK"
    s = f"{alg}_a{alfa}b{beta}"
    if alg in ("SHMP", "SHMM"):
        s += f"_R{int(bool(reinic))}"
    if alg == "SHMM":
        s += f"_S{int(bool(suav))}"
    return s


def todas_las_versiones():
    """Lista de dicts en el mismo orden que el enunciado."""
    v = []
    for a, b in A.COMBOS_AB:
        v.append(dict(alg="SCH", alfa=a, beta=b, reinic=None, suav=None))
    for r in (True, False):
        for a, b in A.COMBOS_AB:
            v.append(dict(alg="SHMP", alfa=a, beta=b, reinic=r, suav=None))
    for s in (True, False):
        for r in (True, False):
            for a, b in A.COMBOS_AB:
                v.append(dict(alg="SHMM", alfa=a, beta=b, reinic=r, suav=s))
    v.append(dict(alg="LK", alfa=None, beta=None, reinic=None, suav=None))
    for x in v:
        x["id"] = id_version(x["alg"], x["alfa"], x["beta"], x["reinic"], x["suav"])
    return v


def etiqueta(v):
    """Etiqueta LaTeX de una versión (v = dict o id)."""
    if isinstance(v, str):
        d = {x["id"]: x for x in todas_las_versiones()}
        v = d.get(v)
        if v is None:
            return v
    if v["alg"] == "LK":
        return "Lin-Kernighan"
    s = f"{v['alg']} $\\alpha={v['alfa']},\\beta={v['beta']}$"
    ex = []
    if v["alg"] in ("SHMP", "SHMM"):
        ex.append("reinic." if v["reinic"] else "sin reinic.")
    if v["alg"] == "SHMM":
        ex.append("suav." if v["suav"] else "sin suav.")
    if ex:
        s += ", " + ", ".join(ex)
    return s


def etiqueta_texto(v):
    """Etiqueta en texto plano (para gráficas de matplotlib)."""
    if isinstance(v, str):
        d = {x["id"]: x for x in todas_las_versiones()}
        v = d[v]
    if v["alg"] == "LK":
        return "LK"
    s = f"{v['alg']} a{v['alfa']}b{v['beta']}"
    if v["alg"] in ("SHMP", "SHMM"):
        s += " R" if v["reinic"] else " noR"
    if v["alg"] == "SHMM":
        s += " S" if v["suav"] else " noS"
    return s


# ----------------------------------------------------------------------------
# FICHEROS
# ----------------------------------------------------------------------------

def fichero_instancia(nombre):
    for cand in A.CANDIDATOS_FICHERO.get(nombre, [nombre + ".tsp"]):
        p = A.DIR_INSTANCIAS / cand
        if p.exists():
            return p
    return None


def nombre_corto(dataset):
    """'a280_fixed.tsp' -> 'a280'."""
    s = Path(dataset).name
    s = re.sub(r"\.tsp$", "", s, flags=re.I)
    s = re.sub(r"_fixed$", "", s, flags=re.I)
    return s


def leer_tsp(path):
    """Devuelve {id_ciudad(1..n): (x, y)}."""
    coords = {}
    en_seccion = False
    for linea in Path(path).read_text(errors="ignore").splitlines():
        t = linea.strip()
        if t.startswith("NODE_COORD_SECTION"):
            en_seccion = True
            continue
        if t == "EOF":
            break
        if en_seccion and t:
            p = t.split()
            if len(p) >= 3:
                coords[int(p[0])] = (float(p[1]), float(p[2]))
    return coords


def texto_config(v, instancia_fichero, semillas, segundos, iteraciones):
    """Contenido del config.txt de la aplicación para UNA versión."""
    p = dict(A.PARAMS_BASE)
    lineas = [
        f"Archivos={instancia_fichero}",
        "Semillas=" + " ".join(str(s) for s in semillas),
        f"Algoritmos={A.NOMBRE_APP[v['alg']]}",
        f"Iteraciones={iteraciones}",
        f"Segundos de ejecucion={segundos}",
        f"Tamanio de la poblacion={p.pop('Tamanio de la poblacion')}",
        f"Alfa={v['alfa'] if v['alfa'] is not None else 1}",
        f"Beta={v['beta'] if v['beta'] is not None else 1}",
        f"q0={p.pop('q0')}",
        f"Actualizacion global de feromona={p.pop('Actualizacion global de feromona')}",
        f"Actualizacion local de feromona={p.pop('Actualizacion local de feromona')}",
        f"Feromona inicial={p.pop('Feromona inicial')}",
        f"Reinicializacion={_bool(v['reinic'])}",
    ]
    for k in ["Porcentaje de iteraciones para considerar estancamiento",
              "Probabilidad de mutacion", "Hormiga que aporta feromona",
              "Porcentaje de iteraciones inicial para usar mejor global"]:
        lineas.append(f"{k}={p.pop(k)}")
    lineas.append(f"Suavizado de feromona={_bool(v['suav'])}")
    for k in ["Porcentaje de reduccion de iteraciones",
              "Numero de iteraciones para comprobar la convergencia",
              "Factor de convergencia", "Coeficiente de suavizado de feromona", "Pbest"]:
        lineas.append(f"{k}={p.pop(k)}")
    return "\n".join(lineas) + "\n"


# ----------------------------------------------------------------------------
# LECTURA DE LOS LOGS (la aplicación genera PDF, no texto)
# ----------------------------------------------------------------------------

def texto_pdf(pdf, paginas=12):
    """Texto de las primeras páginas del PDF. Usa pdftotext si existe; si no, pypdf."""
    pdf = str(pdf)
    if shutil.which("pdftotext"):
        r = subprocess.run(["pdftotext", "-layout", "-l", str(paginas), pdf, "-"],
                           capture_output=True, text=True, errors="ignore")
        if r.returncode == 0 and r.stdout.strip():
            return r.stdout
    try:
        from pypdf import PdfReader
    except ImportError:
        sys.exit("Falta pypdf (pip install pypdf) o poppler (pdftotext).")
    rd = PdfReader(pdf)
    out = []
    for i in range(min(paginas, len(rd.pages))):
        out.append(rd.pages[i].extract_text() or "")
    return "\n".join(out)


def _si(s):
    return str(s).strip().lower() not in ("no", "false", "0", "")


def parsear_texto_log(txt):
    """Extrae del texto de un log los campos útiles. Devuelve dict o None si no es un log válido."""
    def g(patron, flags=0):
        m = re.search(patron, txt, flags)
        return m.group(1).strip() if m else None

    alg = g(r"Algoritmo:\s*(\S+)")
    coste = g(r"Coste:\s*([0-9.eE+\-]+)")
    if alg is None or coste is None:
        return None
    alg = {"Lin-Kerninghan": "LK", "Lin-Kernighan": "LK"}.get(alg, alg)
    ruta_txt = g(r"La mejor solución encontrada es:\s*(\[.*?\])\s*Coste:", re.S)
    ruta = [int(x) for x in re.findall(r"\d+", ruta_txt)] if ruta_txt else []
    alfa, beta = g(r"-Alfa:\s*(\d+)"), g(r"-Beta:\s*(\d+)")
    reinic = g(r"-Reinicializaci\S*[^:\n]*:\s*(\S+)")
    suav = g(r"-Suavizado de feromona:\s*(\S+)")
    return dict(
        algoritmo=alg,
        instancia=nombre_corto(g(r"Conjunto de datos:\s*(\S+)") or ""),
        semilla=int(g(r"-Semilla:\s*(-?\d+)") or 0),
        alfa=int(alfa) if alfa else None,
        beta=int(beta) if beta else None,
        reinic=_si(reinic) if reinic is not None else None,
        suavizado=_si(suav) if suav is not None else None,
        coste=float(coste),
        iteraciones=int(g(r"Número de iteraciones realizadas:\s*(\d+)") or 0),
        tiempo_s=int(g(r"Tiempo de ejecución:\s*(\d+)") or 0),
        iter_max=int(g(r"-Iteraciones:\s*(\d+)") or 0),
        seg_max=int(g(r"-Segundos de ejecución:\s*(\d+)") or 0),
        ruta=ruta,
    )


# ----------------------------------------------------------------------------
# CSV DE RESULTADOS
# ----------------------------------------------------------------------------
COLUMNAS = ["version", "algoritmo", "alfa", "beta", "reinic", "suavizado", "instancia",
            "semilla", "coste", "iteraciones", "tiempo_s", "tiempo_real_s", "maquina",
            "fecha", "ruta"]


def fila_csv(d, maquina="", fecha="", tiempo_real=""):
    return dict(
        version=id_version(d["algoritmo"], d["alfa"], d["beta"], d["reinic"], d["suavizado"]),
        algoritmo=d["algoritmo"], alfa=d["alfa"] if d["alfa"] is not None else "",
        beta=d["beta"] if d["beta"] is not None else "",
        reinic="" if d["reinic"] is None else int(d["reinic"]),
        suavizado="" if d["suavizado"] is None else int(d["suavizado"]),
        instancia=d["instancia"], semilla=d["semilla"], coste=repr(d["coste"]),
        iteraciones=d["iteraciones"], tiempo_s=d["tiempo_s"], tiempo_real_s=tiempo_real,
        maquina=maquina, fecha=fecha, ruta=" ".join(str(x) for x in d["ruta"]),
    )


def escribir_csv(path, filas):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNAS)
        w.writeheader()
        for fila in filas:
            w.writerow(fila)
