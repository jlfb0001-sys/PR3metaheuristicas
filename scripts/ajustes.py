"""
AJUSTES CENTRALES DE LA PRÁCTICA 3
==================================
Es el ÚNICO fichero que hay que tocar para cambiar semillas, instancias, tiempos...
Todos los demás scripts leen de aquí.
"""
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent          # carpeta practica3/
JAR = RAIZ / "aplicacion" / "TSP.jar"
DIR_INSTANCIAS = RAIZ / "instancias"
DIR_EXPERIMENTOS = RAIZ / "experimentos"
DIR_DATOS = RAIZ / "datos"
DIR_MEMORIA = RAIZ / "memoria"
DIR_TABLAS = DIR_MEMORIA / "tablas"
DIR_FIGURAS = DIR_MEMORIA / "figuras"

# --- Instancias de la práctica (nombre corto -> fichero dentro de instancias/) ---
# ch130 NO viene en el ZIP de la práctica 3: copiarla a instancias/ (de la práctica 1)
# con el nombre ch130.tsp (o ch130_fixed.tsp, el script acepta ambos).
INSTANCIAS = ["a280", "ch130", "pr144", "u1060"]
CANDIDATOS_FICHERO = {
    "a280": ["a280_fixed.tsp", "a280.tsp"],
    "ch130": ["ch130.tsp", "ch130_fixed.tsp"],
    "pr144": ["pr144_fixed.tsp", "pr144.tsp"],
    "u1060": ["u1060_fixed.tsp", "u1060.tsp"],
    "wi29": ["wi29.tsp"], "dj38": ["dj38.tsp"], "qa194": ["qa194.tsp"],
}

# --- Semillas derivadas del DNI de los alumnos (las mismas que en la práctica 1; la práctica 2 usó 12345, 23456, 34567) ---
SEMILLAS = [77693894, 49839677, 76739948]

# --- Límites de cada ejecución (enunciado) ---
ITERACIONES = 10000
SEGUNDOS = 600

# --- Combinaciones (alfa, beta) del enunciado ---
COMBOS_AB = [(1, 1), (2, 1), (1, 2)]

# --- Parámetros fijos del enunciado. Las CLAVES son exactamente las de config.txt ---
PARAMS_BASE = {
    "Tamanio de la poblacion": "10",
    "q0": "0.95",
    "Actualizacion global de feromona": "0.1",
    "Actualizacion local de feromona": "0.1",
    "Feromona inicial": "100",
    "Porcentaje de iteraciones para considerar estancamiento": "0.05",
    "Probabilidad de mutacion": "0.01",
    "Hormiga que aporta feromona": "mejor global",
    "Porcentaje de iteraciones inicial para usar mejor global": "0.08",
    "Porcentaje de reduccion de iteraciones": "0.005",
    "Numero de iteraciones para comprobar la convergencia": "100",
    "Factor de convergencia": "0.05",
    "Coeficiente de suavizado de feromona": "0.5",
    "Pbest": "0.05",
}

# Nombre del algoritmo en el config.txt de la aplicación
NOMBRE_APP = {"SCH": "SCH", "SHMP": "SHMP", "SHMM": "SHMM", "LK": "Lin-Kerninghan"}

# Reparto del cómputo entre los dos alumnos (ver planificacion/)
REPARTO = {
    "david": ["SCH", "SHMP", "LK"],   # 9 versiones de hormigas + LK
    "juanlu": ["SHMM"],               # 12 versiones
}

# PDFs de log mayores que esto (MB) se borran tras extraer su contenido útil
# (los de u1060 pesan 30-45 MB cada uno y son ~63 ejecuciones). 0 = borrar siempre.
MAX_MB_PDF_CONSERVAR = 10
