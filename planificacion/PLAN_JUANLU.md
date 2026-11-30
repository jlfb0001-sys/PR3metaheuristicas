---
title: "Práctica 3 · Plan individual de Juan Luis (Juanlu) Fernández Bayona"
subtitle: "Metaheurísticas 2026/2027 · DNI 77690940E · Ejecuciones: SHMM · Responsable de LaTeX e integración"
---

# Tu papel en una frase

Ejecutas **SHMM (12 versiones)**, eres el **responsable del proyecto LaTeX y de la integración** (repositorio, portada, compilación, PDF final), escribes los capítulos **2 (parámetros), 3 (SHMM), 4 (aplicación)**, la **fase 3** de resultados, los análisis **6.2, 6.3, 6.4 y 6.7**, las **conclusiones** y los **anexos**. Revisas los capítulos de David. Dedicación estimada: **≈ 45 h** (S1: 5 h · S2: 12 h · S3: 17 h · S4: 11 h).

Lee antes la `GUIA_APLICACION_Y_LATEX.md` completa, sobre todo las secciones 4 a 7.

# Tu carga de cómputo

| Bloque | Versiones | Ejecuciones | Estimado (secuencial) | Con `--workers 2` |
|---|---|---|---|---|
| SHMM con reinicialización y suavizado | `SHMM_a1b1_R1_S1`, `SHMM_a2b1_R1_S1`, `SHMM_a1b2_R1_S1` | 36 | ≈ 2,8 h | ≈ 1,4 h |
| SHMM sin reinicialización, con suavizado | `…_R0_S1` (×3) | 36 | ≈ 2,8 h | ≈ 1,4 h |
| SHMM con reinicialización, sin suavizado | `…_R1_S0` (×3) | 36 | ≈ 2,8 h | ≈ 1,4 h |
| SHMM sin reinicialización ni suavizado | `…_R0_S0` (×3) | 36 | ≈ 2,8 h | ≈ 1,4 h |
| **Total** | **12** | **144** | **≈ 11,3 h (cota 24,6 h)** | **≈ 5,7 h** |

# SESIÓN 1 · Jue 26 nov – Dom 29 nov (≈ 5 h) · Entrega interna: dom 29 nov 22:00

**Jueves 26 (tarde-noche)**

- [ ] Instalar **Java ≥ 15**, **Python ≥ 3.9**, `pip install -r requirements.txt`, y una distribución LaTeX (o usar Overleaf). Comprobar `babel-spanish`.
- [ ] Descomprimir `practica3/`. **Crear el repositorio Git** (o carpeta compartida) y subir todo; dar acceso a David. `experimentos/` ya está en `.gitignore`.
- [ ] `python scripts/comprobar_entorno.py` → «TODO LISTO». (ch130: David la copia a `instancias/` y la sube.)
- [ ] **Piloto:** `python scripts/lanzar.py --prueba` → «Errores: 0».
- [ ] **Compilar la memoria:** `cd memoria && latexmk -pdf main.tex`. Debe generar un PDF de ~12 páginas con avisos rojos `[PENDIENTE]`. Si falla por español: `tlmgr install babel-spanish`.
- [ ] `python scripts/lanzar.py --quien juanlu --listar --workers 2` y anotar los núcleos de tu equipo.

**Viernes 27**

- [ ] **Reunión de 15 min con David** (piloto, `--workers`, reparto).
- [ ] **Lanzar** (mejor el jueves por la noche si el piloto va bien):

```
python scripts/lanzar.py --quien juanlu --workers 2
```

  Equipo enchufado, sin suspensión, sin otras tareas pesadas (u1060 depende del tiempo: la carga distorsiona las iteraciones). `Ctrl+C` interrumpe y el mismo comando continúa.

**Sábado 28 – domingo 29**

- [ ] Cada ~6 h: `python scripts/estado.py` (esperado: 12/12 en cada una de las 12 versiones SHMM).
- [ ] **Portada** (`portada.tex`, `preambulo.tex`): comprobar nombres, DNI (77690940E y 77693894D), grupo 2 (10:30–12:30) Grupo 6, guion 3, algoritmos y fecha.
- [ ] **Capítulo 2** (`02_parametros.tex`): ya hay un borrador con las tablas de parámetros y versiones. Revisarlo contra el enunciado y el manual (la columna «Algoritmos que lo usan» sigue el anexo 1 del manual).
- [ ] **Capítulo 4** (`04_aplicacion.tex`): corto. Completar `\pendiente{N}` (nº de procesos), equipos usados (CPU/RAM) y quién ejecutó qué.
- [ ] **Capítulo 3, parte SHMM**: reescribir con tus palabras. Hechos ya verificados con el manual: solo aporta feromona la mejor global (o la de iteración); feromona acotada en [τmin, τmax]; matriz inicial con feromona máxima; `Pbest` calcula la feromona mínima; convergencia cada 100 iteraciones con factor 0,05; **con «mejor global» fijada, los porcentajes 0,08 y 0,005 no intervienen**. Queda un `\revisar` sobre qué hace la detección de convergencia y cómo se calcula τmax: preguntar a la profesora el lunes 14 o buscarlo en el manual.
- [ ] `git add . && git commit -m "S1 Juanlu" && git push`.

**Entregable S1 (dom 29 nov 22:00):** SHMM en marcha o terminado; repositorio operativo con LaTeX compilando; portada y capítulos 2 y 4 en borrador.

# SESIÓN 2 · Lun 30 nov – Dom 6 dic (≈ 12 h) · Entrega: dom 6 dic 22:00

**Lunes 30 nov** (sin clase)

- [ ] `python scripts/estado.py`; relanzar si falta algo (`lanzar.py` solo repite lo pendiente).
- [ ] Al completar: `python scripts/consolidar.py --quien juanlu` → `datos/resultados_juanlu.csv`; las 12 versiones deben salir `12/12 OK`.
- [ ] **Subir el CSV** y avisar a David.

**Martes 1 dic** (► 22:00: 264 ejecuciones completas)

- [ ] Recibir `resultados_david.csv`. `python scripts/generar_tablas.py` (David también lo hace; compararéis la salida «Mejores versiones»: debe coincidir).
- [ ] **Sanity check** de SHMM: `memoria/tablas/SHMM_desv.tex`, `SHMM_tiempos.tex`. Mirar que las versiones con reinicialización hagan un número de iteraciones razonable, que no haya costes idénticos entre versiones distintas y que las desviaciones sean plausibles.
- [ ] Verificar que el proyecto compila con los datos reales y que las tablas se ven bien (anchos, números con coma decimal). Si algo no cuadra, avisar: la plantilla de tablas está en `scripts/generar_tablas.py`.

**Miércoles 2 – jueves 3 dic**

- [ ] **Fase 3 (SHMM)** en 5.3: 1–2 párrafos con macros `\SHMMMejor`, `\SHMMMejorDesv`, `\SHMMFriedmanChi`, `\SHMMFriedmanP`, `\SHMMKendallW`, y los pares significativos de `SHMM_wilcoxon`. Mirar `SHMM_factores` (α/β, reinicialización, suavizado).

**Viernes 4 – domingo 6 dic**

- [ ] Pulir capítulos 2, 3 (SHMM) y 4.
- [ ] **Revisar** capítulos 1 y 3 de David (sábado 5): imprecisiones sobre el problema, descripciones de SCH/SHMP/LK, comentarios.
- [ ] **Bibliografía:** comprobar que todas las citas compilan y aparecen en la lista (`referencias.bib`).

**Entregable S2 (dom 6 dic 22:00):** capítulos 2, 3 (SHMM) y 4 completos; fase 3 con texto; `resultados_juanlu.csv` subido; revisión de 1 y 3 hecha.

# SESIÓN 3 · Lun 7 dic – Dom 13 dic (≈ 17 h) · Entrega: dom 13 dic 22:00

**Lunes 7 dic** (sin clase) – **Análisis 6.2: reinicialización y suavizado**

- [ ] Con `SHMP_factores` y `SHMM_factores`: ¿reinicializar ayuda? Comparar *pares* de versiones idénticas salvo la reinicialización (mismas α, β) en `SHMP_rangos`/`SHMM_rangos`. ¿Aporta algo el suavizado? ¿Depende de la instancia? Con ≈ 1 900 iteraciones en u1060 y estancamiento definido como el 5 % de 10 000 = 500 iteraciones sin mejora, ¿llega a reiniciarse alguna vez en u1060? Argumentarlo con las iteraciones de `SHMM_tiempos`.

**Martes 8 dic** (festivo, día ligero)

- [ ] Esqueleto de la **conclusión** (`07_conclusiones.tex`) y del anexo B (comandos, fragmento de un log PDF, tabla de equipos).

**Miércoles 9 dic** – **Análisis 6.3: iteraciones y tiempo**

- [ ] Con `*_tiempos`: en ch130, pr144 y a280 mandan las 10 000 iteraciones; en u1060 manda el tiempo (≈ 1 900 iteraciones en 600 s en un equipo de referencia). Qué implica para la comparación: una versión más lenta hace menos iteraciones. Mencionar que el límite por tiempo hace que u1060 dependa del equipo y por eso cada fase se ejecutó en un único equipo.

**Jueves 10 dic** – **Análisis 6.4: dispersión entre semillas**

- [ ] Con las figuras `fig_SCH_desv`, `fig_SHMP_desv`, `fig_SHMM_desv`: qué versiones son estables; qué diferencias caen dentro del ruido de las semillas; relación con el tamaño de la instancia.

**Viernes 11 dic** – **Análisis 6.7: limitaciones y anexos**

- [ ] 6.7: 3 semillas y 4 instancias (poca potencia de los contrastes), límite por tiempo dependiente del equipo, parámetros no explorados, presupuestos distintos entre prácticas.
- [ ] **Anexo A:** comprobar que se incluyen las tablas completas (`anexo_SCH`, `anexo_SHMP`, `anexo_SHMM`, `anexo_LK`) y que caben.
- [ ] **Anexo B:** comandos usados, fragmento de un log (cabecera con parámetros, coste, iteraciones, tiempo) y los equipos usados.

**Sábado 12 – domingo 13 dic**

- [ ] **Conclusiones** (máximo 1 página): mejor configuración de cada algoritmo (`\SCHMejor`, `\SHMPMejor`, `\SHMMMejor`), mejor algoritmo de la práctica 3 (`\COMPMejor`) frente a LK, mejor de las tres prácticas y recomendación según prioridad (calidad o tiempo), qué se haría con más tiempo.
- [ ] **Leer** fases 4 y 5 y análisis 6.1, 6.5, 6.6 de David; comentarios.
- [ ] **Integrar y compilar todo.** Lista de `[PENDIENTE]` y `[REVISAR]` que quedan (`grep -rn "pendiente\|revisar" memoria/capitulos`) y reparto.

**Entregable S3 (dom 13 dic 22:00):** borrador completo y compilable; análisis 6.2–6.4, 6.7; conclusiones; anexos.

# SESIÓN 4 · Lun 14 dic – Jue 17 dic (≈ 11 h)

- [ ] **Lunes 14 – seguimiento con la profesora:** llevar el PDF compilado, `estado.py` con todo completo y la pregunta pendiente de SHMM (detección de convergencia y τmax/τmin). Anotar sus comentarios.
- [ ] **Lunes 14 – martes 15: revisión cruzada.** Revisas los capítulos 1 y 3 (SCH, SHMP, LK), 5.1, 5.2, 5.4, 5.5 y 6.1, 6.5, 6.6 de David. Lista:
  - ¿Cada cifra del texto coincide con las tablas (usar macros)?
  - ¿Las conclusiones se desprenden de los datos y de los tests (no se afirma «mejor» cuando Wilcoxon-Holm no es significativo sin decirlo)?
  - ¿Está explicada la diferencia de semillas con la práctica 2 y de presupuesto?
- [ ] **Martes 15:** aplicar correcciones de la profesora y de David.
- [ ] **Miércoles 16 (► PDF final 22:00):**
  1. Quitar el `%` de `% \borradorfalse` en `main.tex` (cualquier `[PENDIENTE]` dará error).
  2. Quitar todos los `\revisar` resueltos.
  3. `latexmk -C && latexmk -pdf main.tex` desde cero; mirar el log por *undefined reference/citation*.
  4. Comprobar portada, índice, numeración de tablas y figuras, anexos.
  5. Nombrar el fichero **`Fernandez-Bayona-Molina-Gamez-Guion3.pdf`**.
- [ ] **Jueves 17 (hasta las 18:00):** subir con David; descargar lo subido y abrirlo para comprobar que es el PDF correcto.

# Qué entregas a David y qué recibes

| Cuándo | Entregas | Recibes |
|---|---|---|
| Jue 26 nov | Repositorio con todo el proyecto y acceso | — |
| Lun 30 nov | `datos/resultados_juanlu.csv` | `datos/resultados_david.csv` |
| Dom 6 dic | Cap. 2, 3 (SHMM), 4, fase 3 | Cap. 1, 3 (SCH, SHMP, LK), fases 1 y 2 |
| Dom 13 dic | Análisis 6.2–6.4, 6.7, conclusiones, anexos | Fases 4 y 5, análisis 6.1, 6.5, 6.6 |
| Mié 16 dic | PDF final | Lista de erratas |

# Cómo se actualiza el LaTeX (resumen para ti, que eres el responsable)

1. **Nunca** se editan `memoria/tablas/*` ni `memoria/figuras/*`: salen de `generar_tablas.py` y `dibujar_ruta.py`.
2. Cuando lleguen datos nuevos: `consolidar.py` → intercambiar CSV → `generar_tablas.py` → subir `tablas/` y `figuras/` → `latexmk -pdf`.
3. Para citar una cifra en el texto, macro: `\SHMMMejor`, `\SHMMMejorDesv`, `\SHMMFriedmanChi`, `$p$ \SHMMFriedmanP`… (lista completa en la guía §6.3).
4. Para insertar una tabla: `\tablaauto{SHMM_rangos}`; una figura: `\figautoancho{fig_SHMM_desv}{1}{Pie}{shmm_desv}`.
5. Marcas de redacción: `\pendiente{…}` (rojo) = hay que escribir; `\revisar{…}` (naranja) = afirmación sin verificar. Antes de entregar no debe quedar ninguna.
6. Overleaf (si se usa): subir `memoria/` y, tras regenerar, volver a subir `tablas/` y `figuras/`.

# Comandos que vas a usar (chuleta)

```
python scripts/comprobar_entorno.py
python scripts/lanzar.py --prueba                       # piloto (no vale para la memoria)
python scripts/lanzar.py --quien juanlu --listar         # estima, no ejecuta
python scripts/lanzar.py --quien juanlu --workers 2      # ejecuta tu reparto
python scripts/estado.py                                 # progreso
python scripts/consolidar.py --quien juanlu              # logs -> datos/resultados_juanlu.csv
python scripts/generar_tablas.py                         # todo (con ambos CSV)
python scripts/dibujar_ruta.py --mejores
cd memoria && latexmk -pdf main.tex                      # compilar
cd memoria && latexmk -C                                 # limpiar auxiliares
```
