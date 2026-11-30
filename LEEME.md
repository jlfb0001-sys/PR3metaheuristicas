# Práctica 3 · Metaheurísticas · Sistemas de Hormigas para el TSP

Proyecto completo de trabajo (scripts + memoria LaTeX + planificación). **Empezad por `docs/GUIA_APLICACION_Y_LATEX.pdf`.**

```
practica3/
├── LEEME.md                     este fichero
├── requirements.txt             dependencias Python (pip install -r requirements.txt)
├── aplicacion/TSP.jar           la aplicación del profesor (Java >= 15)
├── instancias/                  .tsp (falta ch130.tsp: copiarlo de la práctica 1)
├── scripts/                     lanzar, consolidar, generar_tablas, dibujar_ruta, estado, comprobar_entorno
├── experimentos/                salida bruta de las ejecuciones (la crea lanzar.py)
├── datos/                       CSV de resultados, mejores conocidos, p1_p2.csv (prerrellenado)
├── memoria/                     PROYECTO LATEX (main.tex, capitulos/, tablas/ y figuras/ generadas)
├── planificacion/               PLAN_GENERAL, PLAN_DAVID, PLAN_JUANLU (.pdf y .md)
└── docs/                        guía de uso (.pdf/.md) y manual de usuario de la aplicación
```

Flujo mínimo:

```
pip install -r requirements.txt
python scripts/comprobar_entorno.py
python scripts/lanzar.py --prueba                      # piloto (no vale para la memoria)
python scripts/lanzar.py --quien david  --workers 2    # David:  SCH + SHMP + LK
python scripts/lanzar.py --quien juanlu --workers 2    # Juanlu: SHMM
python scripts/consolidar.py --quien david             # (o juanlu) -> datos/resultados_<quien>.csv
python scripts/generar_tablas.py                       # tablas + estadística + figuras para LaTeX
python scripts/dibujar_ruta.py --mejores
cd memoria && latexmk -pdf main.tex
```
# PR3metaheuristicas
