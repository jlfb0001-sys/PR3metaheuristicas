---
title: "Práctica 3 · Guía de uso de la aplicación, de los scripts y de la memoria LaTeX"
subtitle: "Metaheurísticas 2026/2027 · David Molina Gámez y Juan Luis Fernández Bayona"
---

# 0. Resumen en una página

1. La aplicación (`TSP.jar`) ejecuta SCH, SHMM, SHMP y Lin-Kernighan y **escribe un PDF de log por ejecución**. No hay que programar nada.
2. Son **252 ejecuciones de hormigas** (21 versiones × 4 instancias × 3 semillas) **+ 12 de Lin-Kernighan**. A mano con la interfaz es inviable: se usan los scripts de `scripts/`.
3. Flujo completo, en 5 comandos:

```
python scripts/comprobar_entorno.py                  # una vez por equipo
python scripts/lanzar.py --quien david  --workers 2  # David: SCH + SHMP + LK
python scripts/lanzar.py --quien juanlu --workers 2  # Juanlu: SHMM
python scripts/consolidar.py --quien david           # logs PDF -> datos/resultados_david.csv
python scripts/generar_tablas.py                     # CSV -> tablas, estadística y figuras en memoria/
```

4. La memoria está en `memoria/` (LaTeX). Las **tablas, figuras y cifras clave las generan los scripts** (carpetas `memoria/tablas` y `memoria/figuras`); lo que se escribe a mano son los párrafos de texto, donde el LaTeX avisa con **[PENDIENTE: …]** en rojo y **[REVISAR: …]** en naranja.
5. Tiempo de cómputo estimado: unas **20 h en secuencial** en total (≈ 9 h David + ≈ 11 h Juanlu), cota máxima 43 h. Con 2 procesos en paralelo por equipo, una noche larga por persona.

# 1. Contenido de la carpeta `practica3/`

| Carpeta / fichero | Qué es | ¿Se toca? |
|---|---|---|
| `aplicacion/TSP.jar` | La aplicación del profesor (Java ≥ 15) | No |
| `instancias/` | `a280`, `pr144`, `u1060` corregidos + `wi29`, `dj38`, `qa194` (solo pruebas). **Falta `ch130.tsp`**: copiarlo de la práctica 1 | Añadir ch130 |
| `scripts/ajustes.py` | Semillas, instancias, tiempos, parámetros fijos, reparto de trabajo | Solo si cambia algo |
| `scripts/lanzar.py` | Lanza las ejecuciones (paralelo, reanudable) | Se usa |
| `scripts/consolidar.py` | Lee los logs y crea `datos/resultados_<quien>.csv` | Se usa |
| `scripts/generar_tablas.py` | Tablas LaTeX, tests estadísticos, figuras, macros de cifras | Se usa |
| `scripts/dibujar_ruta.py` | Dibuja el recorrido de las mejores soluciones | Se usa |
| `scripts/estado.py`, `comprobar_entorno.py`, `generar_configs.py` | Utilidades | Se usan |
| `experimentos/` | Salida bruta de cada ejecución (la crea `lanzar.py`) | No (no subir a Git) |
| `datos/` | CSV de resultados, mejores costes conocidos, datos de P1 y P2 | `p1_p2.csv` (prerrellenado: verificar) |
| `memoria/` | Proyecto LaTeX completo | Sí: los capítulos |
| `planificacion/` | Plan general y un plan para cada uno | Se consulta |
| `docs/` | Esta guía y el manual de usuario del profesor | No |

# 2. Puesta en marcha (≈ 20 minutos, en cada equipo)

1. **Java ≥ 15** (`java -version`). Con Java 8 la aplicación no funciona (lo dijo la profesora). En Windows: Temurin/OpenJDK 17 o 21.
2. **Python ≥ 3.9** y `pip install -r requirements.txt` (numpy, pandas, scipy, matplotlib, pypdf). Los logs son PDF: los scripts los leen con `pdftotext` (poppler) si existe, y si no con `pypdf`, así que en Windows basta pypdf.
3. **LaTeX**: TeX Live, MiKTeX o Overleaf. Hace falta el paquete de español de babel (`babel-spanish`; viene en las distribuciones completas).
4. Copiar `ch130.tsp` a `instancias/`.
5. `python scripts/comprobar_entorno.py` debe terminar con «TODO LISTO».
6. **Piloto de 1 minuto**: `python scripts/lanzar.py --prueba` ejecuta 4 versiones sobre `wi29` y `dj38` con 2 s. Crea `experimentos/_prueba/`. Sus resultados **no sirven para la memoria**; solo comprueban que Java, los PDF y el parseo funcionan en vuestro equipo. Se puede borrar la carpeta después.

# 3. La aplicación `TSP.jar`, analizada

## 3.1 Dos formas de usarla

**Consola (la que usamos).** `java -jar TSP.jar config.txt`. El fichero `config.txt` agrupa todo: instancias, semillas, algoritmos y parámetros. Una sola orden ejecuta **todos los algoritmos × todas las instancias × todas las semillas** del fichero, uno tras otro. Opción `-Xmx4g` (antes de `-jar`) amplía la memoria si u1060 se queda corta.

**Interfaz gráfica.** `java -jar TSP.jar` sin argumentos (o doble clic). Sirve para ver una solución dibujada, no para el estudio, porque solo permite **un algoritmo, un conjunto de datos y un juego de parámetros cada vez**. Pasos (del manual de usuario):

1. *Pantalla inicial*: tres opciones: elegir conjunto de datos, elegir algoritmo, cargar solución.
2. *Conjunto de datos*: abre un selector de ficheros `.tsp` (formato TSPLIB). Si el fichero no es válido avisa y deja elegir otro.
3. *Algoritmo*: al elegirlo aparecen sus parámetros, con valores por defecto editables (los de `parametros/*.json`). Si un valor es erróneo avisa y no deja ejecutar. El botón de ejecutar solo se activa con dataset válido + algoritmo + parámetros válidos.
4. *Ejecución*: muestra las soluciones que va encontrando, su coste y el dataset. Hay botón de **detener**. En instancias grandes solo se ve parte de la solución; al pulsar sobre ella se abre una ventana con la solución completa.
5. *Fin*: muestra la mejor solución y su coste, y permite **generar informe** (el fichero de resultados, con el nombre y carpeta que queráis).
6. *Cargar solución*: abre un informe guardado y muestra algoritmo, dataset, solución y coste; hay botón para volver.

Útil en la memoria: ejecutar en la interfaz la mejor combinación una vez para capturar la imagen del recorrido. Pero `scripts/dibujar_ruta.py` hace lo mismo a partir de los datos, con todas las instancias y sin repetir ejecuciones.

## 3.2 El fichero `config.txt`: cada línea

Cada parámetro es `Nombre=valor` (varios valores separados por espacio). **Los nombres deben escribirse exactamente así**, sin tildes (los genera `lanzar.py`).

| Clave | Valores | Qué hace | Algoritmos |
|---|---|---|---|
| `Archivos` | `a280_fixed.tsp ...` | Instancias a ejecutar (rutas relativas a donde se lance) | Todos |
| `Semillas` | `77693894 ...` | Semillas del generador aleatorio. Misma semilla + misma instancia + mismos parámetros ⇒ mismo resultado | Todos |
| `Algoritmos` | `SCH SHMM SHMP Lin-Kerninghan` | Algoritmos a ejecutar (ojo: se escribe **Lin-Kerninghan**, con la errata) | — |
| `Iteraciones` | 10000 | Tope de iteraciones | Todos |
| `Segundos de ejecucion` | 600 | Tope de tiempo. Para cuando se cumple **el primero** de los dos topes | Todos |
| `Tamanio de la poblacion` | 10 | Nº de hormigas por iteración | SCH, SHMM, SHMP |
| `Alfa`, `Beta` | 1 ó 2 | Pesos de feromona y de distancia en la regla de transición | SCH, SHMM, SHMP |
| `q0` | 0.95 | Probabilidad de elección voraz en la regla de transición | SCH |
| `Actualizacion global de feromona` | 0.1 | Evaporación/aportación global | SCH (manual); también visible en los .json de SHMM y SHMP |
| `Actualizacion local de feromona` | 0.1 | Actualización en línea mientras se construye | SCH, SHMM, SHMP |
| `Feromona inicial` | 100 | Valor de arranque de la matriz | SCH, SHMP |
| `Reinicializacion` | true/false | Reinicia la matriz al estancarse | SHMM, SHMP |
| `Porcentaje de iteraciones para considerar estancamiento` | 0.05 | Fracción de iteraciones sin mejora que define estancamiento | SHMM, SHMP |
| `Probabilidad de mutacion` | 0.01 | Probabilidad de modificar la feromona de un arco | SHMP |
| `Hormiga que aporta feromona` | mejor global / mejor iteración / ambas | Quién refuerza. Nosotros: `mejor global` | SCH, SHMM |
| `Porcentaje de iteraciones inicial para usar mejor global` | 0.08 | Solo si aportan **ambas** hormigas: cada cuántas iteraciones (respecto al total) aporta la mejor global | SCH, SHMM |
| `Porcentaje de reduccion de iteraciones` | 0.005 | Solo con **ambas**: reduce el porcentaje anterior para que la mejor global aporte cada vez más a menudo | SCH, SHMM |
| `Suavizado de feromona` | true/false | Suavizado de la matriz | SHMM |
| `Coeficiente de suavizado de feromona` | 0.5 | Intensidad del suavizado | SHMM |
| `Numero de iteraciones para comprobar la convergencia` | 100 | Cada cuántas iteraciones se comprueba la convergencia | SHMM |
| `Factor de convergencia` | 0.05 | Umbral de convergencia | SHMM |
| `Pbest` | 0.05 | Se usa para calcular la feromona mínima | SHMM |

La columna «Algoritmos» y las descripciones salen del **anexo 1 del manual de usuario** y de los `parametros/*.json` de la aplicación. **Importante:** como fijamos `Hormiga que aporta feromona=mejor global`, los dos porcentajes de «ambas» (0.08 y 0.005) **no tienen efecto** en nuestros experimentos. Lin-Kernighan solo usa `Iteraciones` y `Segundos de ejecucion`.

## 3.3 Lo que hemos medido al ejecutarla (importante)

Estas observaciones salen de ejecuciones reales de la aplicación y condicionan el diseño de los scripts:

* **El log es un PDF**, no texto: `log/Algoritmos.<ALG>_<instancia>_<semilla>.pdf`. Contiene: algoritmo, conjunto de datos, parámetros usados, **mejor solución** (lista de ciudades), **coste**, **iteraciones realizadas**, **tiempo de ejecución (segundos enteros)** y después las coordenadas y *todas las distancias entre ciudades*.
* **El PDF es enorme** por esa lista de distancias: en a280 tiene unas 2\ 000–2\ 800 páginas (2–3 MB) y en **u1060, de 27\ 000 a 40\ 000 páginas (29–43 MB)**. Los datos útiles están en las primeras páginas. Por eso `lanzar.py` extrae el resultado y **borra los PDF de más de 10 MB** (ajustable en `ajustes.py`). Escribir ese PDF añade 40–60 s a cada ejecución de u1060 (no cuenta en el «Tiempo de ejecución» del log).
* **El nombre del log NO incluye la versión.** Dos versiones con la misma instancia y semilla se pisarían. Por eso `lanzar.py` usa **una carpeta por ejecución**: `experimentos/<versión>/<instancia>_<semilla>/`. Dentro de esa carpeta hay `cfg.txt` (la configuración usada), `log/…pdf`, `salida.txt` (consola) y `resultado.json`.
* **Si no existe la carpeta `log/` junto a donde se lanza, la aplicación no escribe nada y no da error.** `lanzar.py` la crea.
* **La JVM sigue viva ~60 s después de terminar** (hilos que no se cierran). `lanzar.py` detecta que el PDF está completo y cierra el proceso: ahorra 1 minuto por ejecución y no altera el resultado.
* **Velocidad** (equipo de referencia con 2 núcleos, a 10 s de ejecución): a280 ≈ 35–43 it/s, pr144 ≈ 110–260 it/s, **u1060 ≈ 3 it/s**. Consecuencias: ch130, pr144 y a280 terminan por las **10\ 000 iteraciones antes de los 600 s**; **u1060 agota los 600 s con solo ≈ 1\ 900 iteraciones**. Esto hay que explicarlo en la memoria: en u1060 el límite real es el tiempo, y por tanto depende del equipo.
* Lin-Kernighan termina en segundos (u1060: ~16 s en el equipo de referencia) con pocas iteraciones: no agota el tiempo.
* El campo `Tiempo de ejecución` es entero (segundos); en ejecuciones de pocos segundos hay mucha granularidad.

# 4. Ejecutar los experimentos

## 4.1 Qué versiones hay

`python scripts/generar_configs.py --listar` muestra las 22 versiones con su identificador:

* `SCH_a1b1`, `SCH_a2b1`, `SCH_a1b2` (3)
* `SHMP_a1b1_R1`, `SHMP_a2b1_R1`, `SHMP_a1b2_R1`, `SHMP_a1b1_R0`, `SHMP_a2b1_R0`, `SHMP_a1b2_R0` (6; `R1` = con reinicialización)
* `SHMM_a1b1_R1_S1` … `SHMM_a1b2_R0_S0` (12; `R` = reinicialización, `S` = suavizado)
* `LK` (1)

## 4.2 Lanzar

```
python scripts/lanzar.py --quien david  --workers 2    # SCH + SHMP + LK  (10 versiones, 120 ejecuciones)
python scripts/lanzar.py --quien juanlu --workers 2    # SHMM             (12 versiones, 144 ejecuciones)
python scripts/lanzar.py --listar --quien david        # solo estima tiempo, no ejecuta
python scripts/lanzar.py --versiones SHMM_a1b2_R0_S1   # una versión concreta
python scripts/lanzar.py --quien david --rehacer       # repetir también las ya hechas
```

* **Reanudable:** una ejecución con `resultado.json` se salta. Se puede parar con `Ctrl+C` y volver a lanzar el mismo comando.
* **`--workers N`**: procesos Java a la vez. Por defecto, la mitad de los núcleos. Máximo recomendado: núcleos − 1. El límite de 600 s hace que **demasiada carga distorsione los resultados**: si el equipo va saturado cada ejecución hace menos iteraciones. Regla: **no usar el equipo para otra cosa pesada mientras corre** y **comparar versiones de una misma fase siempre en el mismo equipo** (SHMM entero en el de Juanlu; SCH+SHMP en el de David).
* **Portátiles:** desactivar la suspensión, conectar a la corriente. Usar `--workers 1` si el portátil se calienta.
* Cada línea de progreso indica ejecución terminada, tiempo y horas restantes estimadas.
* `python scripts/estado.py` muestra cuántas ejecuciones hay hechas por versión.
* Si una ejecución da `ERROR`, mirar `experimentos/<versión>/<instancia>_<semilla>/salida.txt`; basta relanzar el mismo comando.

## 4.3 Si se prefiere la interfaz o se tienen PDF sueltos

`python scripts/consolidar.py --pdfs carpeta_con_pdfs --quien david` lee cualquier PDF de log y deduce la versión de los parámetros que lleva dentro. Útil si alguna ejecución se hizo a mano.

# 5. Guardar los resultados para la memoria

```
 lanzar.py            consolidar.py            generar_tablas.py              LaTeX
 experimentos/  ─►  datos/resultados_david.csv ─┐
 (PDF + json)       datos/resultados_juanlu.csv ┼─► memoria/tablas/*.tex  ─►  \tablaauto{...}
                    datos/p1_p2.csv  ───────────┘   memoria/figuras/*.pdf ─►  \figautoancho{...}
                    datos/mejores_conocidos.csv     memoria/tablas/numeros.tex ─► \SCHMejor ...
```

1. **Al acabar cada alumno sus ejecuciones:** `python scripts/consolidar.py --quien david` (o `juanlu`). Crea `datos/resultados_<quien>.csv`: **una fila por ejecución** con versión, algoritmo, α, β, reinicialización, suavizado, instancia, semilla, coste, iteraciones, tiempo del log, tiempo real, máquina, fecha y la **ruta completa**. Informa de las versiones incompletas.
2. **Intercambiar el CSV** (Git, Drive o correo; pesa ~1 MB). Cada uno debe tener `resultados_david.csv` y `resultados_juanlu.csv` en `datos/`. `generar_tablas.py` los lee todos a la vez; si una ejecución está duplicada se queda con la más reciente.
3. **Revisar `datos/p1_p2.csv`** (fase 5). Ya viene **prerrellenado** con los resultados por semilla que figuran en vuestras memorias: **P1 = Búsqueda Tabú** (la mejor en calidad de la práctica 1, 12 filas) y **P2 = GEN OX2 E=2, kB=3, kW=2** (primera del ranking de la práctica 2, 12 filas; tiempo en segundos). Verificadlos contra las memorias y los logs. Ojo: la práctica 1 usó las semillas del DNI (77693894, 49839677, 76739948) pero **la práctica 2 usó 12345, 23456, 34567**; por eso la fase 5 empareja las semillas **por orden** (1ª, 2ª y 3ª de cada instancia), y la memoria debe decirlo. Para comparar otro algoritmo de una práctica, añadid sus filas y usad `--p1 NOMBRE` / `--p2 NOMBRE`.
4. **Generar todo:** `python scripts/generar_tablas.py` (o `--fases 1 2` para parciales). Escribe en `memoria/tablas/` y `memoria/figuras/` y `datos/mejores_p3.json`.
5. **Rutas:** `python scripts/dibujar_ruta.py --mejores` dibuja la mejor solución global de cada instancia (`memoria/figuras/ruta_<instancia>_<versión>.pdf/.png`).
6. **Copia de seguridad:** el CSV es lo importante. `experimentos/` se puede regenerar; los CSV no (cuestan ~20 h). Subirlos a Git/Drive nada más generarlos.
7. **Para el anexo de registros:** conservar un PDF de log pequeño (el de una instancia pequeña se conserva solo, <10 MB) y citar su cabecera (algoritmo, parámetros, coste, iteraciones, tiempo).

## 5.1 Qué calcula `generar_tablas.py`

Para cada fase (SCH → SHMP → SHMM) y para la fase 4 (mejores + LK) y 5 (global):

* Coste medio (desv. típica), desviación media (%) respecto al mejor conocido, iteraciones y tiempo medios.
* **Ranking por rango medio por instancia** (criterio de la práctica 2) y **rango medio sobre los bloques** instancia × semilla. **La mejor versión es la de menor rango medio por instancia** (empate: menor desviación).
* **Test de Friedman** (bloques = 4 instancias × 3 semillas = 12) con **W de Kendall**.
* **Wilcoxon** de la mejor contra cada una de las demás, con **corrección de Holm** (α = 0,05).
* **Efecto de cada factor** (α/β, reinicialización, suavizado): rango medio y desviación media por nivel.
* Anexos con **todos los costes individuales** de cada semilla.
* Figuras: dispersión por semilla y media por instancia, y barras de rango medio.

Avisos: con 12 bloques los contrastes tienen poca potencia; si hay bloques incompletos el script los descarta y lo avisa. Si queréis elegir la mejor versión con otro criterio (p. ej. equilibrio calidad/tiempo), editad `datos/mejores_p3.json` y relanzad solo `--fases 4 5` (no relancéis las fases 1-3, que lo sobrescriben).

# 6. Actualizar la memoria LaTeX

## 6.1 Estructura de `memoria/`

```
memoria/
  main.tex            raíz: orden de capítulos; \borradorfalse al final
  preambulo.tex       paquetes y macros (\pendiente, \revisar, \tablaauto, \figautoancho...)
  portada.tex         portada con los datos de la normativa (alumnos, DNI, guion, grupo, algoritmos)
  referencias.bib     bibliografía (TSPLIB, ACS, MMAS, BWAS, Lin-Kernighan, Demšar)
  capitulos/
    01_problema.tex      ESCRIBIR/ADAPTAR (de la memoria de la práctica 2)
    02_parametros.tex    ESCRIBIR: revisar tablas de parámetros y versiones
    03_algoritmos.tex    ESCRIBIR: descripciones BREVES, sin pseudocódigo
    04_aplicacion.tex    ESCRIBIR: corto; equipos, procesos, cobertura
    05_resultados.tex    TABLAS AUTOMÁTICAS + 1-2 párrafos por fase
    06_analisis.tex      ESCRIBIR (lo más valorado): preguntas guía incluidas
    07_conclusiones.tex  ESCRIBIR (máx. 1 página)
    A_resultados_completos.tex   automático
    B_registros.tex      comandos usados + fragmento de log
  tablas/    GENERADO (no editar)      figuras/  GENERADO (no editar)
```

## 6.2 Qué se escribe a mano y qué no

* **Nunca se editan** los ficheros de `tablas/` ni `figuras/`: se regeneran con `generar_tablas.py` y se perderían los cambios. Si una tabla no os gusta, se cambia el script.
* **Se escriben** los capítulos `.tex`. Cada hueco está marcado con `\pendiente{…}` (rojo); borrar la marca y escribir el párrafo. Los textos en `\revisar{…}` (naranja) son afirmaciones que **no he podido verificar contra el código de la aplicación**: comprobarlas con el manual o con la profesora y borrar el aviso. Las descripciones de los algoritmos en el capítulo 3 son un borrador basado en las publicaciones originales y en el enunciado.

## 6.3 Cifras automáticas en el texto (sin copiar números a mano)

`numeros.tex` define macros que se usan dentro del texto; si cambian los datos, cambian solas:

| Macro (prefijo `SCH`, `SHMP`, `SHMM`, `COMP`, `GLOB`) | Contenido |
|---|---|
| `\SCHMejor` | Etiqueta LaTeX de la mejor versión (p. ej. «SCH $\alpha=1,\beta=2$») |
| `\SCHMejorId` | Identificador (p. ej. `SCH_a1b2`) |
| `\SCHMejorDesv` / `\SCHMejorRango` | Desviación media (%) / rango medio de la mejor |
| `\SCHFriedmanChi`, `\SCHFriedmanGl`, `\SCHFriedmanP`, `\SCHKendallW`, `\SCHBloques` | Estadísticos del test de Friedman. `\SCHFriedmanP` ya incluye el signo: «`$p$ \SCHFriedmanP`» → *p* < 0,001 |
| `\SCHNVersiones` | Nº de versiones comparadas |

`COMP` = fase 4 (mejor de SCH/SHMP/SHMM frente a LK); `GLOB` = fase 5. Ejemplo de frase:

```
En la fase 1 la mejor versión es \SCHMejor, con una desviación media del \SCHMejorDesv\,\%
($\chi^2_F=\SCHFriedmanChi$, $p$ \SCHFriedmanP).
```

Las macros se usan **fuera de modo matemático** (llevan coma decimal en texto).

## 6.4 Insertar tablas y figuras

* Tabla generada: `\tablaauto{SCH_costes}` (nombre del fichero sin `.tex`). Si no existe, sale un aviso rojo en lugar de error. Ficheros por fase `P` ∈ {SCH, SHMP, SHMM, COMP, GLOB}: `P_costes`, `P_desv`, `P_rangos`, `P_wilcoxon`, `P_tiempos`, `P_factores` (en fases 1-3).
* Figuras de fase: `\figautoancho{fig_SHMP_desv}{1}{Pie de figura}{shmp_desv}` (fichero sin extensión, ancho relativo a la línea, pie, etiqueta). Disponibles: `fig_<P>_desv`, `fig_<P>_rangos`, `fig_GLOB_barras`.
* Rutas: `\figautoancho{ruta_a280_SHMP_a1b1_R1}{0.6}{Mejor recorrido en a280}{ruta_a280}`.
* Referenciar: `tabla~\ref{tab:SCH_rangos}`, `figura~\ref{fig:shmp_desv}`.
* Una tabla escrita a mano: copiar el patrón de `02_parametros.tex` (entorno `table` con `booktabs`).

## 6.5 Compilar

* Terminal: `cd memoria && latexmk -pdf main.tex` (ejecuta bibtex y repite hasta resolver referencias). Limpiar: `latexmk -C`.
* **Overleaf:** subir la carpeta `memoria/` como proyecto (zip). Los scripts no se ejecutan allí: generar tablas/figuras en local y subir las carpetas `tablas/` y `figuras/` actualizadas. Si se usa Git con Overleaf, versionar `memoria/tablas` y `memoria/figuras`.
* Compilador: pdfLaTeX, texto en UTF-8.

## 6.6 Antes de entregar

1. En `main.tex`, tras `\input{preambulo}`, quitar el `%` de la línea `% \borradorfalse` de `main.tex`: con eso **cualquier `\pendiente` que quede da error de compilación**, así no se cuela ninguno.
2. Buscar `REVISAR` y `PENDIENTE` en todos los `.tex` (`grep -rn "revisar\|pendiente" memoria/capitulos`).
3. Comprobar la portada (los dos alumnos con nombre, apellidos y DNI, identificación del guion, grupo y algoritmos).
4. Nombre del fichero a subir (solo PDF): **`Fernandez-Bayona-Molina-Gamez-Guion3.pdf`**.
5. Leer el PDF entero una vez, mirando que ninguna cifra del texto contradiga las tablas.

# 7. Problemas frecuentes

| Síntoma | Causa / solución |
|---|---|
| `lanzar.py` dice «Faltan ficheros .tsp: ch130» | Copiar `ch130.tsp` de la práctica 1 a `instancias/` |
| «No encuentro java» o error de versión de clase | Instalar Java ≥ 15 |
| Una ejecución `ERROR: la aplicación no generó el log` | Mirar `salida.txt` de esa carpeta; casi siempre falta memoria: `--xmx 4g` |
| `generar_tablas.py` no encuentra datos | Ejecutar antes `consolidar.py` |
| Aviso «bloques incompletos descartados» | Faltan ejecuciones de alguna versión: `estado.py`, relanzar |
| El PDF sale con **[PENDIENTE: falta tablas/…]** | No se han generado aún las tablas de esa fase |
| LaTeX: «Unknown option spanish» | Instalar `babel-spanish` (TeX Live: `tlmgr install babel-spanish`) |
| Resultados distintos entre dos equipos | Normal en u1060 (límite por tiempo). No mezclar equipos dentro de una fase |

# 8. Qué se ha probado y qué no

**Probado en este entorno:** instalación, lectura de los logs PDF de las cuatro familias de algoritmos, lanzador en paralelo (con ejecuciones reales de pocos segundos en wi29, dj38, pr144, a280 y u1060), consolidación a CSV, dibujo de rutas, y generación de tablas/estadística/figuras con datos sintéticos de prueba, además de la compilación del LaTeX con y sin datos.

**No probado:** las ejecuciones completas de 600 s (los tiempos de la sección 3.3 son de un equipo de referencia y de ejecuciones cortas), el procesado de `p1_p2.csv` con vuestros datos reales y la compilación en vuestro equipo/Overleaf.

**Afirmaciones a verificar** (marcadas `\revisar` en el LaTeX): las fórmulas y mecanismos de los algoritmos del capítulo 3 siguen las publicaciones originales; la implementación de la aplicación puede diferir en detalles (p. ej. cómo se calculan τmax/τmin, qué hace la detección de convergencia, cuánto se modifica la feromona al mutar).
