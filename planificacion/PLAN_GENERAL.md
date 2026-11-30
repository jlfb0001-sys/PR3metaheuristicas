---
title: "Práctica 3 · Plan general de trabajo"
subtitle: "Metaheurísticas 2026/2027 · David Molina Gámez y Juan Luis (Juanlu) Fernández Bayona · Grupo 6"
---

# 1. Qué hay que entregar y cuándo

* **Entregable:** un único **PDF** (la memoria) en la plataforma virtual, **viernes 18 de diciembre de 2026, antes de las 23:00**. Nombre: `Fernandez-Bayona-Molina-Gamez-Guion3.pdf`. No hay código que entregar: la aplicación la da el profesorado.
* **Portada obligatoria:** los dos alumnos (nombre, apellidos, DNI), identificación del guion, grupo (2 · 10:30–12:30 · Grupo 6) y algoritmos.
* **Lo único que se evalúa es la memoria**, y la profesora ha pedido un **análisis de resultados más elaborado que en la práctica 2**. Por eso el plan reserva más tiempo para analizar y escribir que para ejecutar.
* **Fecha de control: lunes 14 de diciembre** (seguimiento en clase): hay que llevar **todas las ejecuciones hechas y la memoria bastante avanzada**. No hay clase el 30 de noviembre ni el 7 de diciembre.
* **Fecha interna de cierre: miércoles 16 de diciembre** (PDF final). Subida el jueves 17. El viernes 18 queda solo como colchón para emergencias.

# 2. Qué se ha decidido (resumen de la clase y de nuestro análisis)

| Tema | Decisión |
|---|---|
| Semillas | Las del DNI, como en la práctica 1: 77693894, 49839677, 76739948 |
| Instancias | a280, ch130, pr144, u1060 (ch130 se recupera de la práctica 1; las otras tres vienen corregidas en el ZIP) |
| Versiones | 3 SCH + 6 SHMP + 12 SHMM = 21 de hormigas, más Lin-Kernighan |
| Ejecuciones | 21 × 4 × 3 = **252** de hormigas + **12** de LK = 264 |
| Herramienta | Scripts propios (`scripts/`): lanzan, leen los logs PDF, calculan estadística y generan tablas y figuras para LaTeX |
| Criterio de «mejor versión» | Menor rango medio por instancia (como en la práctica 2); empate: menor desviación media |
| Contrastes | Friedman + W de Kendall; Wilcoxon contra la mejor con corrección de Holm |
| Mejor de la práctica 1 | Búsqueda Tabú (mejor en calidad). **Hay que justificar en la memoria** si se elige por calidad o por equilibrio calidad/tiempo |
| Mejor de la práctica 2 | GEN OX2 E=2, kB=3, kW=2 (primero de su ranking) |
| Descripción de algoritmos | Breve: cómo funciona y qué lo diferencia de los demás. Sin pseudocódigo ni diagramas de flujo |
| Figuras de rutas | Con `dibujar_ruta.py` (no hace falta la interfaz gráfica) |

# 3. Cómputo: cuánto hay que ejecutar

Medido con ejecuciones reales en un equipo de referencia de 2 núcleos (los vuestros serán más rápidos o más lentos; el piloto lo dirá):

| Instancia | Velocidad (it/s) | Cómo termina cada ejecución | Duración típica |
|---|---|---|---|
| ch130 | no medida (más rápida que pr144) | 10 000 iteraciones | ~1–1,5 min |
| pr144 | 110–260 | 10 000 iteraciones | ~1–1,5 min |
| a280 | 35–43 | 10 000 iteraciones | ~4–5 min |
| u1060 | ~3 | **600 s (tiempo)**: solo ≈ 1 900 iteraciones | ~10 min + 1 min de escritura del log |

| Reparto | Versiones | Ejecuciones | Secuencial (estimado) | Con 2 procesos en paralelo | Cota máxima |
|---|---|---|---|---|---|
| David: SCH + SHMP + LK | 10 | 120 | ≈ 8,6 h | ≈ 4,3 h | 18,6 h / 2 |
| Juanlu: SHMM | 12 | 144 | ≈ 11,3 h | ≈ 5,7 h | 24,6 h / 2 |
| **Total** | **22** | **264** | **≈ 20 h** | | **43 h** |

Consecuencias: (a) **conviene lanzar el jueves por la noche o el viernes**, para tener todo el fin de semana de colchón; (b) en u1060 el límite real es el tiempo, no las iteraciones, así que **ese resultado depende de la velocidad del equipo**: cada fase debe ejecutarse entera en un único equipo; (c) mientras corran los experimentos **no se debe usar el equipo para tareas pesadas** (distorsionaría el número de iteraciones en u1060).

# 4. Las cuatro sesiones de trabajo

| Sesión | Fechas | Objetivo | Entregable interno (hora límite) |
|---|---|---|---|
| **S1 · Preparación y lanzamiento** | Jue 26 nov – Dom 29 nov | Entorno listo, piloto, ch130, **lanzar los experimentos**, LaTeX compilando con portada | **Dom 29 nov 22:00**: ejecuciones en marcha en los dos equipos; repo compartido con LaTeX compilando |
| **S2 · Datos y primera parte de la memoria** | Lun 30 nov – Dom 6 dic | Terminar ejecuciones, CSV, tablas; escribir capítulos 1–4 y el borrador de las fases 1–3 | **Mar 1 dic 22:00**: 264 ejecuciones completas y CSV intercambiados. **Dom 6 dic 22:00**: capítulos 1–4 y fases 1–3 escritos |
| **S3 · Resultados y análisis** | Lun 7 dic – Dom 13 dic | Fases 4 y 5, capítulo de análisis completo, conclusiones, anexos, rutas | **Dom 13 dic 22:00**: **borrador completo** de la memoria, sin `[PENDIENTE]` salvo detalles |
| **S4 · Revisión y entrega** | Lun 14 dic – Vie 18 dic | Seguimiento con la profesora (lun 14), revisión cruzada, PDF final | **Mié 16 dic 22:00**: PDF final cerrado. **Jue 17 dic 18:00**: subido a la plataforma |

# 5. Calendario día a día

(D = David, J = Juanlu; ► = punto de control)

| Fecha | David | Juanlu | Control |
|---|---|---|---|
| **Jue 26 nov** | Instalar Java ≥ 15, Python, `pip install`; `comprobar_entorno.py`; copiar ch130; piloto `--prueba` | Ídem; crear el repositorio Git; compilar `memoria/main.tex` | |
| **Vie 27 nov** | Verificar `p1_p2.csv`; decidir `--workers`; **lanzar SCH+SHMP+LK** | **Lanzar SHMM**; empezar capítulo 2 | ► Reunión 15 min: piloto OK, ch130 OK, ambos lanzados |
| **Sáb 28 nov** | Capítulo 1 (adaptar de la práctica 2). Mirar `estado.py` | Capítulo 4 (corto) y portada. Mirar `estado.py` | |
| **Dom 29 nov** | Capítulo 3: SCH y LK | Capítulo 3: SHMM | ► **S1 cerrada 22:00** |
| **Lun 30 nov** | (sin clase) Ver que terminaron; relanzar fallos; `consolidar.py --quien david`; subir CSV | Ídem con `--quien juanlu` | |
| **Mar 1 dic** | Capítulo 3: SHMP; `generar_tablas.py` con todos los datos | Revisar tablas de las 3 familias; sanity check de resultados | ► **264 ejecuciones completas 22:00** |
| **Mié 2 dic** | Fase 1 (SCH): texto sobre las tablas | Fase 3 (SHMM): texto sobre las tablas | |
| **Jue 3 dic** | Fase 2 (SHMP) | Fase 3 (SHMM): terminar | |
| **Vie 4 dic** | Cap. 1 y 3 pulidos | Cap. 2 y 4 pulidos | |
| **Sáb 5 dic** | Leer capítulos 2 y 4 de Juanlu | Leer capítulos 1 y 3 de David | |
| **Dom 6 dic** | Corregir | Corregir | ► **S2 cerrada 22:00** |
| **Lun 7 dic** | (sin clase) Fase 4: LK frente a mejores de cada familia | Análisis 6.2: reinicialización y suavizado | |
| **Mar 8 dic** | Festivo: día ligero (rutas: `dibujar_ruta.py --mejores`) | Festivo: día ligero | |
| **Mié 9 dic** | Análisis 6.1: efecto de α y β | Análisis 6.3: iteraciones y tiempo (u1060 limitado por tiempo) | |
| **Jue 10 dic** | Fase 5: comparación con prácticas 1 y 2 | Análisis 6.4: dispersión entre semillas | |
| **Vie 11 dic** | Análisis 6.5 (tamaño de instancia) y 6.6 (cercanía al óptimo) | Análisis 6.7 (limitaciones) y anexo B | |
| **Sáb 12 dic** | Leer análisis y conclusiones de Juanlu | Conclusiones (borrador); integrar | |
| **Dom 13 dic** | Corregir; PDF con todo | Compilar completo; lista de pendientes | ► **S3 cerrada 22:00: borrador completo** |
| **Lun 14 dic** | ► **Seguimiento con la profesora**: enseñar ejecuciones y memoria. Revisión cruzada | Ídem | ► Control de la profesora |
| **Mar 15 dic** | Aplicar las correcciones de la profesora y de la revisión cruzada | Ídem | |
| **Mié 16 dic** | Lectura final del PDF entero | `\borradorfalse`; compilar el PDF final; nombre del fichero | ► **PDF final 22:00** |
| **Jue 17 dic** | **Subir a la plataforma** (juntos) y comprobar que abre | | ► Entregado a las 18:00 |
| **Vie 18 dic** | Solo emergencias (límite 23:00) | | |

# 6. Reparto de responsabilidades

| Bloque | David | Juanlu |
|---|---|---|
| Ejecuciones | SCH (3), SHMP (6), LK (1) | SHMM (12) |
| Datos externos | Verificar `p1_p2.csv` (prácticas 1 y 2) | — |
| Infraestructura (repo, LaTeX, scripts) | Colabora | **Responsable** |
| Cap. 1 Problema | **Responsable** | Revisa |
| Cap. 2 Parámetros | Revisa | **Responsable** |
| Cap. 3 Algoritmos | SCH, SHMP, LK | SHMM |
| Cap. 4 Aplicación | Revisa | **Responsable** |
| Cap. 5 Resultados | Fases 1, 2, 4, 5 | Fase 3 |
| Cap. 6 Análisis | 6.1 α/β, 6.5 tamaño, 6.6 óptimo | 6.2 reinic./suav., 6.3 iteraciones/tiempo, 6.4 dispersión, 6.7 limitaciones |
| Cap. 7 Conclusiones | Revisa | **Responsable** del borrador |
| Anexos | Revisa | **Responsable** |
| PDF final y subida | Lectura final | Compila; ambos suben |

Cada capítulo lo **revisa la otra persona**. Quien revisa deja comentarios (en Git, o en el PDF con comentarios, o en una lista); quien escribe corrige.

# 7. Cómo nos pasamos el trabajo

* **Repositorio Git** (recomendado) con `scripts/`, `memoria/`, `datos/`, `planificacion/`. `experimentos/` va en `.gitignore` (pesa mucho). Los CSV de `datos/` sí se suben (≈ 1 MB). Si no se usa Git: carpeta compartida con los mismos contenidos.
* **Cada uno edita solo sus capítulos** para evitar conflictos. `main.tex`, `preambulo.tex` y `portada.tex` los toca Juanlu.
* **Tablas y figuras de `memoria/tablas` y `memoria/figuras`:** las genera quien tenga los dos CSV (cualquiera de los dos tras intercambiarlos) y las sube; el otro hace `git pull`. **Nunca se editan a mano.**
* **Overleaf (opcional):** proyecto con la carpeta `memoria/`; los scripts se ejecutan en local y se suben `tablas/` y `figuras/`.
* **Copias de seguridad:** los CSV son lo irreemplazable (≈ 20 h de cómputo). Subirlos en cuanto se generen.

# 8. Cómo se hace un análisis «elaborado» (criterio de calidad de la memoria)

La profesora exige más análisis que en la práctica 2. Checklist: cada apartado debe responder **qué se ve, por qué ocurre y con qué evidencia** (tabla, test o figura).

* [ ] **α y β:** qué combinación gana en cada algoritmo y por instancia; si coincide entre los tres; explicación mecanística (β alto ⇒ más voracidad, α alto ⇒ más peso de la feromona, riesgo de estancamiento).
* [ ] **Reinicialización y suavizado:** comparar *pares* de versiones idénticas salvo ese factor, con los rangos de la tabla de factores; ¿depende de la instancia? ¿tiene sentido que se llegue a estancar en u1060 con ≈ 1 900 iteraciones?
* [ ] **Iteraciones frente a tiempo:** en ch130/pr144/a280 mandan las 10 000 iteraciones; en u1060 manda el tiempo. Qué implica para la justicia de la comparación (una versión más lenta hace menos iteraciones en 600 s).
* [ ] **Estadística honesta:** Friedman con 12 bloques tiene poca potencia; un «no significativo» no prueba equivalencia. Citar $\chi^2_F$, *p*, W de Kendall y los pares significativos de Wilcoxon-Holm con las macros automáticas.
* [ ] **Dispersión entre semillas:** qué versiones son estables; qué diferencias caen dentro del ruido.
* [ ] **Tamaño de la instancia:** cómo cambia la desviación de 130 a 1 060 ciudades y si cambia el orden de las versiones.
* [ ] **Lin-Kernighan:** calidad frente a hormigas **y** coste en tiempo (segundos frente a 10 minutos).
* [ ] **Comparación global (fase 5):** justificar qué se considera «mejor» de la práctica 1; avisar de que los presupuestos son distintos (evaluaciones/iteraciones frente a tiempo) y de que las semillas de la práctica 2 eran otras (se emparejan por orden).
* [ ] **Cercanía al óptimo:** desviación de la mejor solución de cada instancia frente al mejor conocido y por qué falta (parámetros fijos, 3 semillas, 600 s).
* [ ] **Figuras de rutas** de las mejores soluciones, con su coste.
* [ ] **Limitaciones** (3 semillas, 4 instancias, límite por tiempo dependiente del equipo, parámetros no explorados).
* [ ] **Hipótesis que conviene contrastar** (no son conclusiones: salen de pruebas de 10 s): β = 2 mejora mucho al principio frente a β = 1; en u1060 las tres familias hacen un número parecido de iteraciones, así que gana la que mejor aproveche cada iteración.

# 9. Riesgos y plan B

| Riesgo | Probabilidad | Aviso temprano | Plan B |
|---|---|---|---|
| Las ejecuciones tardan más de lo estimado | Media | `lanzar.py` imprime las horas restantes; `estado.py` | Más procesos (`--workers`), tercer equipo para algunas versiones, pero **dentro de una fase un solo equipo**: repartir por fases, no por versiones |
| Se apaga o suspende un equipo | Media | Ejecuciones con `ERROR` o paradas | `lanzar.py` es reanudable: relanzar el mismo comando; desactivar suspensión |
| u1060 desborda memoria o disco | Baja | Errores en `salida.txt` | `--xmx 4g`; los PDF > 10 MB se borran solos tras leerlos |
| Falta ch130 o es distinta a la de P1 | Media | `comprobar_entorno.py` falla | Pedirla a la profesora o recuperarla de la práctica 1; confirmar que los mejores costes coinciden |
| Datos de P1/P2 mal transcritos | Baja | Desviaciones distintas a las de las memorias | Se han contrastado con las desviaciones publicadas (Tabú: 90,36 / 53,57 / 139,80 / 325,57 %; OX2 E2: 395,44 / 140,24 / 258,76 / 1 258,54 %); revisar contra los logs |
| Cifras del texto distintas a las tablas | Media | Revisión cruzada | Usar siempre las macros `\SCHMejor…`; regenerar y recompilar tras cualquier cambio de datos |
| Memoria sin terminar | Media | Hito del 6 y del 13 de dic | Se escriben **capítulos 1–4 mientras corren los experimentos**; el análisis empieza el 7 de dic con todos los datos |
| Aparecen `[PENDIENTE]` en el PDF final | Baja | Compilar con `\borradorfalse` el 13 y el 16 | El compilador se detiene con error si queda alguno |

# 10. Definición de «terminado»

1. 264 ejecuciones en los CSV (`consolidar.py` no avisa de versiones incompletas).
2. Fases 1–5 con tabla de costes, desviaciones, rangos y Wilcoxon, y texto que las comenta.
3. Capítulo de análisis con todos los puntos de la checklist del apartado 8.
4. Figuras de rutas de las 4 instancias.
5. `\borradorfalse` activo y compilación sin errores ni `PENDIENTE` ni `REVISAR`.
6. Portada con datos de los dos alumnos, guion, grupo y algoritmos.
7. PDF llamado `Fernandez-Bayona-Molina-Gamez-Guion3.pdf`, abierto y leído entero tras subirlo.
