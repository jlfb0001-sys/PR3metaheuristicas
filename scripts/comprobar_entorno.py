#!/usr/bin/env python3
"""Comprueba que el equipo tiene todo lo necesario. Ejecutar la primera vez."""
import os
import re
import shutil
import subprocess
import sys

import ajustes as A
import comun as C

ok = True


def linea(bien, texto):
    global ok
    ok &= bien
    print(("[ OK ] " if bien else "[FALLO] ") + texto)


# Java >= 15
if shutil.which("java"):
    r = subprocess.run(["java", "-version"], capture_output=True, text=True)
    m = re.search(r'version "(\d+)(?:\.(\d+))?', r.stderr + r.stdout)
    mayor = int(m.group(1)) if m else 0
    if mayor == 1:
        mayor = int(m.group(2))
    linea(mayor >= 15, f"Java versión {mayor} (se necesita >= 15)")
else:
    linea(False, "No hay 'java' en el PATH")
linea(A.JAR.exists(), f"TSP.jar en {A.JAR}")
linea(shutil.which("pdftotext") is not None, "pdftotext (poppler) disponible (opcional si hay pypdf)")
try:
    import pypdf  # noqa
    linea(True, "pypdf instalado")
except ImportError:
    linea(shutil.which("pdftotext") is not None, "pypdf NO instalado (pip install pypdf) y sin pdftotext")
for mod in ["numpy", "pandas", "scipy", "matplotlib"]:
    try:
        __import__(mod)
        linea(True, f"python: {mod}")
    except ImportError:
        linea(False, f"python: falta {mod} -> pip install -r requirements.txt")
for i in A.INSTANCIAS:
    p = C.fichero_instancia(i)
    linea(p is not None, f"instancia {i}: {p.name if p else 'NO ENCONTRADA en instancias/'}")
print(f"\nNúcleos del equipo: {os.cpu_count()}  (usa --workers como mucho núcleos-1)")
print("TODO LISTO" if ok else "Hay fallos: corrígelos antes de lanzar.")
sys.exit(0 if ok else 1)
