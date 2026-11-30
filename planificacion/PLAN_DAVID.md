---
title: "Práctica 3 · Plan individual de David Molina Gámez"
subtitle: "Metaheurísticas 2026/2027 · DNI 77693894D · Ejecuciones: SCH, SHMP y Lin-Kernighan"
---

# Tu papel en una frase

Ejecutas **SCH (3 versiones), SHMP (6) y Lin-Kernighan (1)**, verificas los datos de las prácticas 1 y 2 para la fase 5, y escribes los capítulos **1 (problema)** y **3 (SCH, SHMP, LK)**, las **fases 1, 2, 4 y 5** de resultados y los apartados de análisis **6.1, 6.5 y 6.6**. Revisas los capítulos de Juanlu. Dedicación estimada: **≈ 45 h** repartidas en 3 semanas (S1: 4 h · S2: 12 h · S3: 18 h · S4: 11 h).

Lee antes la `GUIA_APLICACION_Y_LATEX.md`, secciones 0 a 5.

# Tu carga de cómputo

| Bloque | Versiones | Ejecuciones | Tiempo estimado (secuencial) | Con `--workers 2` |
|---|---|---|---|---|
| SCH | `SCH_a1b1`, `SCH_a2b1`, `SCH_a1b2` | 36 | ≈ 2,8 h | ≈ 1,4 h |
| SHMP | `SHMP_a1b1_R1`, `_a2b1_R1`, `_a1b2_R1`, `_a1b1_R0`, `_a2b1_R0`, `_a1b2_R0` | 72 | ≈ 5,6 h | ≈ 2,8 h |
| Lin-Kernighan | `LK` | 12 | minutos | minutos |
| **Total** | **10** | **120** | **≈ 8,6 h (cota 18,6 h)** | **≈ 4,3 h** |

# SESIÓN 1 · Jue 26 nov – Dom 29 nov (≈ 4 h) · Entrega interna: dom 29 nov 22:00

**Jueves 26 (tarde-noche)**

- [ ] Instalar **Java ≥ 15** (`java -version`) y **Python ≥ 3.9**; `pip install -r requirements.txt`.
- [ ] Descomprimir el proyecto `practica3/`. Copiar `ch130.tsp` (de tu práctica 1) a `instancias/`.
- [ ] `python scripts/comprobar_entorno.py` → debe decir «TODO LISTO».
- [ ] **Piloto:** `python scripts/lanzar.py --prueba`. Comprobar que acaba con «Errores: 0» (≈ 20–60 s). Si hay errores, mirar `experimentos/_prueba/.../salida.txt`.
- [ ] Medir tu equipo: `python scripts/lanzar.py --quien david --listar --workers 2` (estimación) y anotar el número de núcleos.

**Viernes 27**

- [ ] **Verificar `datos/p1_p2.csv`** (ya viene prerrellenado desde tus memorias):
  - P1 = Búsqueda Tabú: comparar con la tabla 5.2 de la memoria de la práctica 1 (medias por instancia: a280 4 909,51 · ch130 9 383,62 · pr144 140 374,36 · u1060 953 676,64).
  - P2 = GEN OX2 E=2, kB=3, kW=2: comparar con la tabla 37 del anexo A de la práctica 2 (medias: ch130 14 678,51 · pr144 210 009,48 · a280 12 777,27 · u1060 3 044 402,96).
  - Los tiempos están en segundos (los logs los daban en ms).
- [ ] **Reunión de 15 min con Juanlu:** resultado del piloto, `--workers` de cada uno, confirmar el reparto.
- [ ] **Lanzar** (mejor el jueves por la noche si el piloto va bien):

```
python scripts/lanzar.py --quien david --workers 2
```

  Equipo enchufado, sin suspensión, sin otras tareas pesadas. Con `Ctrl+C` se interrumpe; el mismo comando continúa donde se quedó.

**Sábado 28 – domingo 29**

- [ ] Cada ~6 h: `python scripts/estado.py`. Esperado al terminar: 12/12 en cada una de tus 10 versiones.
- [ ] **Capítulo 1** (`memoria/capitulos/01_problema.tex`): ya hay un borrador. Adaptarlo con las palabras de la práctica 2 (apartado 1): descripción, restricciones, representación, función objetivo, tabla de instancias. Resolver el `\revisar` de los mejores costes conocidos.
- [ ] **Capítulo 3, partes SCH y LK** (`03_algoritmos.tex`): reescribir con tus palabras los borradores de SCH y Lin-Kernighan. Recordad: **breve, sin pseudocódigo**, y qué diferencia a cada algoritmo de los demás.
- [ ] `git add . && git commit -m "S1 David" && git push`.

**Entregable S1 (dom 29 nov 22:00):** tus ejecuciones en marcha o terminadas; `p1_p2.csv` verificado; capítulo 1 en LaTeX compilando.

# SESIÓN 2 · Lun 30 nov – Dom 6 dic (≈ 12 h) · Entrega: dom 6 dic 22:00

**Lunes 30 nov** (sin clase)

- [ ] `python scripts/estado.py`. Si falta alguna ejecución o hay `ERROR`, relanzar el mismo comando de `lanzar.py` (solo hace lo que falta).
- [ ] Cuando esté todo: `python scripts/consolidar.py --quien david` → crea `datos/resultados_david.csv`. Debe listar tus 10 versiones con `12/12 OK`.
- [ ] **Subir `datos/resultados_david.csv` a Git** y avisar a Juanlu.

**Martes 1 dic** (► 22:00: las 264 ejecuciones completas)

- [ ] Recibir `resultados_juanlu.csv` (en `datos/`).
- [ ] `python scripts/generar_tablas.py` → genera todas las tablas, contrastes y figuras. Anotar la salida «Mejores versiones».
- [ ] **Sanity check** de los resultados: abrir `memoria/tablas/SCH_desv.tex`, `SHMP_desv.tex`: ¿hay desviaciones absurdas? ¿alguna versión con un coste idéntico en las tres semillas (posible fallo)? Consultar `experimentos/<versión>/<instancia>_<semilla>/resumen_log.txt` o el PDF si algo extraña.
- [ ] Subir `memoria/tablas/` y `memoria/figuras/` generadas.
- [ ] **Capítulo 3, parte SHMP**: descripción breve (evaporación de todo, refuerzo de la mejor global, penalización de la peor, mutación, reinicialización).

**Miércoles 2 – jueves 3 dic**

- [ ] **Fase 1 (SCH)** en `05_resultados.tex`, apartado 5.1: sustituir el `\pendiente` por 1–2 párrafos con las macros: versión ganadora `\SCHMejor`, desviación `\SCHMejorDesv`, Friedman `\SCHFriedmanChi`, `\SCHFriedmanP`, y los pares significativos de la tabla `SCH_wilcoxon`. No repetir toda la tabla.
- [ ] **Fase 2 (SHMP)**, apartado 5.2: ídem con `\SHMPMejor`… Mirar en `SHMP_factores` el efecto de la reinicialización.

**Viernes 4 – domingo 6 dic**

- [ ] Pulir capítulos 1 y 3 (qué diferencia a cada algoritmo).
- [ ] **Revisar** capítulos 2 y 4 de Juanlu (sábado 5): errores, parámetros mal copiados, frases confusas. Dejar comentarios.
- [ ] Compilar `latexmk -pdf main.tex` y mirar que tus capítulos no tengan `[PENDIENTE]` salvo los de fases 4/5.

**Entregable S2 (dom 6 dic 22:00):** capítulos 1 y 3 completos; fases 1 y 2 con texto; `resultados_david.csv` subido; revisión de 2 y 4 hecha.

# SESIÓN 3 · Lun 7 dic – Dom 13 dic (≈ 18 h) · Entrega: dom 13 dic 22:00

**Lunes 7 dic** (sin clase) – **Fase 4**

- [ ] En 5.4 (`COMP_*`): tabla de costes, desviaciones, rangos y Wilcoxon de *mejor SCH, mejor SHMP, mejor SHMM y LK*. Comentar: ¿LK gana a las hormigas? ¿Qué cuesta en tiempo (LK: segundos; hormigas: hasta 600 s)? Macros `\COMPMejor`, `\COMPFriedmanChi`, `\COMPFriedmanP`.

**Martes 8 dic** (festivo, día ligero)

- [ ] `python scripts/dibujar_ruta.py --mejores` → `memoria/figuras/ruta_<instancia>_<versión>.pdf`. Insertar 2–4 figuras en 5.6 con `\figautoancho{...}` (ejemplo en la guía §6.4), con el coste de cada una.

**Miércoles 9 dic** – **Análisis 6.1: influencia de α y β**

- [ ] Con `SCH_factores`, `SHMP_factores`, `SHMM_factores`: qué combinación (α,β) gana en cada algoritmo; si coincide; por instancia (mirar `*_desv`). Explicar: β = 2 más voraz (más peso de la distancia), α = 2 más peso de la feromona. Hipótesis a contrastar: β = 2 mejora mucho al principio; en u1060, con ≈ 1 900 iteraciones, domina la regla voraz.

**Jueves 10 dic** – **Fase 5: comparación con las prácticas 1 y 2**

- [ ] Ejecutar `python scripts/generar_tablas.py --fases 5` (usa `datos/p1_p2.csv` y el mejor de la fase 4).
- [ ] Decidir y **justificar por escrito** qué es «mejor» en la práctica 1: Tabú (calidad) frente a Búsqueda Local (rapidez). Si queréis también la BL, añadid sus filas a `p1_p2.csv` y usad `--p1 "nombre"`.
- [ ] Texto 5.5: tablas `GLOB_*` y figura `fig_GLOB_barras`. Avisar de: (a) presupuestos distintos (evaluaciones/iteraciones frente a tiempo), (b) **semillas distintas en la práctica 2** (12345, 23456, 34567): se emparejan por orden.

**Viernes 11 dic** – **Análisis 6.5 (tamaño de instancia) y 6.6 (cercanía al óptimo)**

- [ ] 6.5: cómo cambia la desviación de ch130 a u1060 y si cambia el orden de versiones; relacionarlo con las iteraciones que alcanza u1060.
- [ ] 6.6: desviación de la mejor solución de cada instancia respecto al mejor conocido, y por qué se queda lejos.

**Sábado 12 – domingo 13 dic**

- [ ] **Leer** el análisis 6.2, 6.3, 6.4, 6.7 y las conclusiones de Juanlu; comentarios.
- [ ] Corregir tus partes. Compilar con todo. Subir a Git.

**Entregable S3 (dom 13 dic 22:00):** fases 1, 2, 4, 5 completas; análisis 6.1, 6.5, 6.6; rutas insertadas; sin `[PENDIENTE]` propios.

# SESIÓN 4 · Lun 14 dic – Jue 17 dic (≈ 11 h)

- [ ] **Lunes 14 – seguimiento con la profesora:** llevar el PDF compilado, la lista de versiones con 12/12 ejecuciones (`estado.py`) y las dudas (p. ej. qué hace la aplicación al detectar convergencia en SHMM, o cómo se calculan τmax/τmin). Anotar sus comentarios.
- [ ] **Lunes 14 – martes 15: revisión cruzada.** Revisas los capítulos 2, 4, 5.3 (fase 3), 6.2–6.4, 6.7, 7 y anexos de Juanlu. Lista concreta:
  - ¿Cada cifra citada en el texto coincide con la tabla? (usar macros)
  - ¿Faltan `\pendiente` / `\revisar`? (`grep -rn "pendiente\|revisar" memoria/capitulos`)
  - ¿Hay afirmaciones sin evidencia o explicaciones que no se desprenden de los datos?
- [ ] **Miércoles 16:** lectura final del PDF completo (con `\borradorfalse` activo) y lista de erratas a Juanlu.
- [ ] **Jueves 17 (hasta las 18:00):** subir el PDF a la plataforma con Juanlu; descargar lo subido y abrirlo.

# Qué entregas a Juanlu y qué recibes

| Cuándo | Entregas | Recibes |
|---|---|---|
| Lun 30 nov | `datos/resultados_david.csv` | — |
| Mar 1 dic | `memoria/tablas`, `memoria/figuras` (generadas) | `datos/resultados_juanlu.csv` |
| Dom 6 dic | Cap. 1, 3 (SCH, SHMP, LK), fases 1 y 2 | Cap. 2, 3 (SHMM), 4, fase 3 |
| Dom 13 dic | Fases 4 y 5, análisis 6.1, 6.5, 6.6 | Análisis 6.2–6.4, 6.7, conclusiones, anexos |
| Mié 16 dic | Lista de erratas | PDF final |

# Comandos que vas a usar (chuleta)

```
python scripts/comprobar_entorno.py
python scripts/lanzar.py --prueba                       # piloto (no vale para la memoria)
python scripts/lanzar.py --quien david --listar          # estima, no ejecuta
python scripts/lanzar.py --quien david --workers 2       # ejecuta tu reparto
python scripts/estado.py                                 # progreso
python scripts/consolidar.py --quien david               # logs -> datos/resultados_david.csv
python scripts/generar_tablas.py                         # todo (con ambos CSV)
python scripts/generar_tablas.py --fases 5 --p1 "Busqueda Tabu"
python scripts/dibujar_ruta.py --mejores
cd memoria && latexmk -pdf main.tex
```
