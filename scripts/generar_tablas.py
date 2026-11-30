#!/usr/bin/env python3
"""
GENERADOR DE TABLAS, ESTADÍSTICA Y FIGURAS PARA LA MEMORIA
==========================================================
Lee  datos/resultados_*.csv  (los de David y Juanlu juntos)  y escribe en memoria/:
   tablas/*.tex      tablas listas para \\input{}  (con caption y label)
   tablas/numeros.tex macros \\SCHMejor, \\SHMMFriedmanP ... para citar cifras SIN copiarlas a mano
   figuras/*.pdf     figuras vectoriales
y datos/mejores_p3.json  (la mejor versión de cada familia, que usa la fase 4).

Uso:
   python scripts/generar_tablas.py                 # todas las fases con datos
   python scripts/generar_tablas.py --fases 1 2     # solo SCH y SHMP
   python scripts/generar_tablas.py --instancias wi29 dj38   # (solo para pruebas)

Criterio de "mejor versión" (el mismo que en la práctica 2): menor RANGO MEDIO POR INSTANCIA,
donde en cada instancia las versiones se ordenan por su coste medio en las 3 semillas.
Empate -> menor desviación media (%) respecto al mejor conocido.
Contrastes: Friedman sobre los bloques (instancia x semilla) + W de Kendall;
comparaciones por pares: Wilcoxon contra la mejor, con corrección de Holm.
"""
import argparse
import json
import sys
import warnings

import numpy as np
import pandas as pd
from scipy import stats

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import ajustes as A
import comun as C

warnings.filterwarnings("ignore")
ALFA = 0.05
FAMILIAS = {1: "SCH", 2: "SHMP", 3: "SHMM"}
COLORES = ["#0072B2", "#D55E00", "#009E73", "#CC79A7", "#E69F00", "#56B4E9", "#000000", "#F0E442"]


# ----------------------------------------------------------------------------- formato
def num(x, d=2):
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "--"
    s = f"{x:,.{d}f}"
    return s.replace(",", "\x00").replace(".", ",").replace("\x00", "\\,")


def pval(p):
    if p is None or np.isnan(p):
        return "--"
    return "$<0{,}001$" if p < 0.001 else num(p, 3)


def mt(x, d=2):
    """Número decimal para MODO MATEMÁTICO (coma sin espacio)."""
    return f"{x:.{d}f}".replace(".", "{,}")


def pcmp(p):
    """Para texto corrido: '$<0{,}001$' o '$=0{,}034$' (úsese tras '$p$ ')."""
    if p < 0.001:
        return "$<0{,}001$"
    return "$=" + f"{p:.3f}".replace(".", "{,}") + "$"


def neg(s, cond):
    return f"\\textbf{{{s}}}" if cond else s


def escribir(nombre, contenido):
    A.DIR_TABLAS.mkdir(parents=True, exist_ok=True)
    (A.DIR_TABLAS / nombre).write_text(contenido, encoding="utf-8")


def tabla(nombre, titulo, label, cabecera, filas, spec, nota=None, escala=True):
    """Escribe una tabla booktabs completa (table + caption + label)."""
    t = ["\\begin{table}[ht]", "\\centering", "\\small"]
    t.append("\\begin{adjustbox}{max width=\\linewidth}" if escala else "")
    t.append(f"\\begin{{tabular}}{{{spec}}}")
    t.append("\\toprule")
    for c in cabecera:
        t.append(c + " \\\\")
    t.append("\\midrule")
    for f in filas:
        t.append(f if f.strip() in ("\\midrule",) else f + " \\\\")
    t.append("\\bottomrule")
    t.append("\\end{tabular}")
    if escala:
        t.append("\\end{adjustbox}")
    cap = titulo + (f" \\emph{{{nota}}}" if nota else "")
    t.append(f"\\caption{{{cap}}}\\label{{tab:{label}}}")
    t.append("\\end{table}\n")
    escribir(nombre, "\n".join(x for x in t if x != ""))


# ----------------------------------------------------------------------------- datos
def cargar(instancias):
    ficheros = sorted(A.DIR_DATOS.glob("resultados_*.csv"))
    if not ficheros:
        sys.exit("No hay datos/resultados_*.csv. Ejecuta antes scripts/consolidar.py")
    df = pd.concat([pd.read_csv(f, dtype={"ruta": str}) for f in ficheros], ignore_index=True)
    df = df.sort_values("fecha").drop_duplicates(["version", "instancia", "semilla"], keep="last")
    df = df[df["instancia"].isin(instancias)].copy()
    mc = pd.read_csv(A.DIR_DATOS / "mejores_conocidos.csv").set_index("instancia")["mejor"]
    df["mejor"] = df["instancia"].map(mc)
    df["dev"] = (df["coste"] - df["mejor"]) / df["mejor"] * 100
    return df


def pivote(df, versiones, instancias):
    """Matriz bloques (instancia, semilla) x versión, solo bloques completos."""
    sub = df[df["version"].isin(versiones)]
    piv = sub.pivot_table(index=["instancia", "semilla"], columns="version", values="coste")
    piv = piv.reindex(columns=versiones)
    completos = piv.dropna()
    if len(completos) < len(piv):
        print(f"  AVISO: {len(piv) - len(completos)} bloques incompletos descartados en el contraste")
    return completos


def rangos_instancia(df, versiones, instancias):
    m = df[df["version"].isin(versiones)].groupby(["instancia", "version"])["coste"].mean().unstack()
    m = m.reindex(index=[i for i in instancias if i in m.index], columns=versiones)
    return m, m.rank(axis=1, method="average")


def holm(ps):
    idx = np.argsort(ps)
    m = len(ps)
    aj = np.empty(m)
    mx = 0
    for k, i in enumerate(idx):
        mx = max(mx, (m - k) * ps[i])
        aj[i] = min(1.0, mx)
    return aj


def friedman(piv):
    k = piv.shape[1]
    if k < 3 or len(piv) < 2:
        return None
    chi, p = stats.friedmanchisquare(*[piv[c].values for c in piv.columns])
    return dict(chi=chi, p=p, W=chi / (len(piv) * (k - 1)), N=len(piv), k=k, gl=k - 1)


def wilcoxon_vs(piv, ref):
    otros = [c for c in piv.columns if c != ref]
    ps = []
    for o in otros:
        d = piv[ref].values - piv[o].values
        if np.allclose(d, 0):
            ps.append(1.0)
        else:
            try:
                ps.append(stats.wilcoxon(piv[ref].values, piv[o].values).pvalue)
            except ValueError:
                ps.append(1.0)
    ps = np.array(ps)
    return otros, ps, (holm(ps) if len(ps) else ps)


def elegir_mejor(df, versiones, instancias):
    medias, rk = rangos_instancia(df, versiones, instancias)
    dev = df[df["version"].isin(versiones)].groupby("version")["dev"].mean()
    tab = pd.DataFrame({"rango": rk.mean(axis=0), "dev": dev}).dropna()
    return tab.sort_values(["rango", "dev"]).index[0]


# ----------------------------------------------------------------------------- bloque de tablas de una fase
def fase(df, prefijo, versiones, etq, etq_txt, instancias, titulo_fase, numeros, factores=None):
    """Genera todas las tablas/figuras/macros para un conjunto de versiones."""
    versiones = [v for v in versiones if v in set(df["version"])]
    if len(versiones) < 2:
        print(f"  [{prefijo}] sin datos suficientes ({len(versiones)} versiones); se omite")
        return None
    insts = [i for i in instancias if i in set(df["instancia"])]
    sub = df[df["version"].isin(versiones)]
    medias, rk = rangos_instancia(df, versiones, insts)
    sd = sub.groupby(["instancia", "version"])["coste"].std(ddof=1).unstack().reindex(index=insts, columns=versiones)
    devm = sub.groupby(["instancia", "version"])["dev"].mean().unstack().reindex(index=insts, columns=versiones)
    itm = sub.groupby(["instancia", "version"])["iteraciones"].mean().unstack().reindex(index=insts, columns=versiones)
    tim = sub.groupby(["instancia", "version"])["tiempo_s"].mean().unstack().reindex(index=insts, columns=versiones)
    rango_medio = rk.mean(axis=0)
    dev_global = devm.mean(axis=0)
    mejor = sorted(versiones, key=lambda v: (rango_medio[v], dev_global[v]))[0]
    piv = pivote(df, versiones, insts)
    fr = friedman(piv)
    rb = piv.rank(axis=1).mean() if len(piv) else pd.Series(dtype=float)
    cab_i = " & ".join(f"\\textbf{{{i}}}" for i in insts)
    P = prefijo

    # 1) costes medios (desviación típica)
    filas = []
    for v in versiones:
        celdas = []
        for i in insts:
            m, s = medias.loc[i, v], sd.loc[i, v]
            celdas.append(neg(f"{num(m, 1)} ({num(s, 1)})", np.isclose(m, medias.loc[i].min())))
        filas.append(f"{etq[v]} & " + " & ".join(celdas))
    tabla(f"{P}_costes.tex", f"{titulo_fase}: coste medio (desviación típica) en las 3 semillas. En negrita, el menor coste medio de cada instancia.",
          f"{P}_costes", [f"\\textbf{{Versión}} & {cab_i}"], filas, "l" + "r" * len(insts))

    # 2) desviación respecto al mejor conocido
    filas = []
    for v in versiones:
        celdas = [neg(num(devm.loc[i, v], 2), np.isclose(devm.loc[i, v], devm.loc[i].min())) for i in insts]
        celdas.append(neg(num(dev_global[v], 2), np.isclose(dev_global[v], dev_global.min())))
        filas.append(f"{etq[v]} & " + " & ".join(celdas))
    tabla(f"{P}_desv.tex", f"{titulo_fase}: desviación media (\\%) respecto al mejor coste conocido.",
          f"{P}_desv", [f"\\textbf{{Versión}} & {cab_i} & \\textbf{{Media}}"], filas, "l" + "r" * (len(insts) + 1))

    # 3) rangos
    orden = sorted(versiones, key=lambda v: (rango_medio[v], dev_global[v]))
    filas = []
    for pos, v in enumerate(orden, 1):
        celdas = [num(rk.loc[i, v], 1) for i in insts]
        rbv = rb[v] if v in rb.index else np.nan
        filas.append(f"{pos} & {etq[v]} & " + " & ".join(celdas) + f" & {neg(num(rango_medio[v], 2), pos == 1)} & {num(rbv, 2)}")
    nota = None
    if fr:
        nota = (f"Friedman sobre {fr['N']} bloques (instancia $\\times$ semilla): $\\chi^2_F={mt(fr['chi'])}$, "
                f"{fr['gl']} g.l., $p$ {pcmp(fr['p'])}; $W$ de Kendall $={mt(fr['W'])}$.")
    tabla(f"{P}_rangos.tex", f"{titulo_fase}: ranking por rango medio (menor es mejor). El rango por instancia se calcula con el coste medio de las 3 semillas.",
          f"{P}_rangos", [f"\\textbf{{\\#}} & \\textbf{{Versión}} & {cab_i} & \\textbf{{Rango medio}} & \\textbf{{Rango bloques}}"],
          filas, "rl" + "r" * (len(insts) + 2), nota)

    # 4) iteraciones y tiempo
    filas = []
    for v in versiones:
        celdas = [num(itm.loc[i, v], 0) for i in insts] + [num(tim.loc[i, v], 0) for i in insts]
        filas.append(f"{etq[v]} & " + " & ".join(celdas))
    k = len(insts)
    tabla(f"{P}_tiempos.tex", f"{titulo_fase}: iteraciones realizadas y tiempo de ejecución (s), medias en las 3 semillas.",
          f"{P}_tiempos", [f" & \\multicolumn{{{k}}}{{c}}{{\\textbf{{Iteraciones}}}} & \\multicolumn{{{k}}}{{c}}{{\\textbf{{Tiempo (s)}}}}",
                           f"\\textbf{{Versión}} & {cab_i} & {cab_i}"], filas, "l" + "r" * (2 * k))

    # 5) Wilcoxon contra la mejor
    if len(piv) >= 6 and len(versiones) >= 2:
        otros, ps, pa = wilcoxon_vs(piv, mejor)
        filas = [f"{etq[o]} & {pval(p)} & {pval(q)} & {'sí' if q < ALFA else 'no'}" for o, p, q in zip(otros, ps, pa)]
        tabla(f"{P}_wilcoxon.tex", f"{titulo_fase}: Wilcoxon de la mejor versión ({etq[mejor]}) frente a cada una de las demás, sobre {len(piv)} bloques, con corrección de Holm.",
              f"{P}_wilcoxon", ["\\textbf{Versión comparada} & \\textbf{$p$} & \\textbf{$p$ (Holm)} & \\textbf{Dif. signif. ($\\alpha=0{,}05$)}"],
              filas, "lrrc")

    # 6) efecto de factores
    if factores and len(piv):
        filas = []
        for nombre, mapa in factores:
            niveles = {}
            for v in versiones:
                niveles.setdefault(mapa(v), []).append(v)
            for niv, vs in sorted(niveles.items()):
                filas.append(f"{nombre} & {niv} & {len(vs)} & {num(np.mean([rb[v] for v in vs if v in rb.index]), 2)} & "
                             f"{num(np.mean([dev_global[v] for v in vs]), 2)}")
            filas.append("\\midrule")
        filas = filas[:-1]
        tabla(f"{P}_factores.tex", f"{titulo_fase}: efecto de cada factor. Rango medio en bloques y desviación media (\\%) de las versiones de cada nivel (menor es mejor).",
              f"{P}_factores", ["\\textbf{Factor} & \\textbf{Nivel} & \\textbf{Versiones} & \\textbf{Rango bloques} & \\textbf{Desv. media (\\%)}"],
              filas, "llrrr")

    # macros
    numeros[f"{P}Mejor"] = etq[mejor]
    numeros[f"{P}MejorId"] = mejor.replace("_", "\\_")
    numeros[f"{P}NVersiones"] = str(len(versiones))
    numeros[f"{P}MejorDesv"] = num(dev_global[mejor], 2)
    numeros[f"{P}MejorRango"] = num(rango_medio[mejor], 2)
    if fr:
        numeros[f"{P}FriedmanChi"] = num(fr["chi"], 2)
        numeros[f"{P}FriedmanGl"] = str(fr["gl"])
        numeros[f"{P}FriedmanP"] = pcmp(fr["p"])
        numeros[f"{P}KendallW"] = num(fr["W"], 2)
        numeros[f"{P}Bloques"] = str(fr["N"])

    # figuras
    figuras_fase(df, P, versiones, insts, orden, rango_medio, etq_txt)
    return dict(mejor=mejor, rango=rango_medio, dev=dev_global, friedman=fr)


def figuras_fase(df, P, versiones, insts, orden, rango_medio, etq_txt):
    A.DIR_FIGURAS.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.size": 8, "axes.spines.top": False, "axes.spines.right": False})
    # dispersión por semilla y media, una subfigura por instancia
    n = len(insts)
    fig, axs = plt.subplots(1, n, figsize=(2.6 * n + 1.2, 0.34 * len(versiones) + 1.6), sharey=True, squeeze=False)
    for ax, inst in zip(axs[0], insts):
        for j, v in enumerate(reversed(orden)):
            d = df[(df["version"] == v) & (df["instancia"] == inst)]["dev"]
            ax.scatter(d, [j] * len(d), s=14, color="#9ecae1", zorder=2)
            ax.scatter([d.mean()], [j], s=28, color="#08519c", marker="D", zorder=3)
        ax.set_yticks(range(len(orden)))
        ax.set_yticklabels([etq_txt[v] for v in reversed(orden)])
        ax.set_title(inst)
        ax.set_xlabel("desviación (%)")
        ax.grid(axis="x", alpha=.3)
    fig.tight_layout()
    fig.savefig(A.DIR_FIGURAS / f"fig_{P}_desv.pdf")
    plt.close(fig)
    # rango medio
    fig, ax = plt.subplots(figsize=(5.2, 0.28 * len(versiones) + 1))
    vals = [rango_medio[v] for v in orden]
    ax.barh(range(len(orden)), vals[::-1], color="#0072B2")
    ax.set_yticks(range(len(orden)))
    ax.set_yticklabels([etq_txt[v] for v in orden[::-1]])
    ax.set_xlabel("rango medio por instancia (menor = mejor)")
    ax.grid(axis="x", alpha=.3)
    fig.tight_layout()
    fig.savefig(A.DIR_FIGURAS / f"fig_{P}_rangos.pdf")
    plt.close(fig)


def anexo(df, nombre, versiones, etq, instancias, titulo):
    """Tabla larga con TODOS los resultados individuales (anexo)."""
    versiones = [v for v in versiones if v in set(df["version"])]
    if not versiones:
        return
    insts = [i for i in instancias if i in set(df["instancia"])]
    semillas = sorted(df["semilla"].unique())
    L = ["{\\footnotesize\\setlength{\\tabcolsep}{3.5pt}", "\\begin{longtable}{llrrrrr}",
         f"\\caption{{{titulo}}}\\label{{tab:{nombre}}}\\\\", "\\toprule",
         "\\textbf{Versión} & \\textbf{Inst.} & " + " & ".join(f"\\textbf{{S{k + 1}}}" for k in range(len(semillas))) + " & \\textbf{Media} & \\textbf{Desv. (\\%)} \\\\",
         "\\midrule", "\\endfirsthead", "\\toprule",
         "\\textbf{Versión} & \\textbf{Inst.} & " + " & ".join(f"\\textbf{{S{k + 1}}}" for k in range(len(semillas))) + " & \\textbf{Media} & \\textbf{Desv. (\\%)} \\\\",
         "\\midrule", "\\endhead", "\\bottomrule", "\\endfoot"]
    for v in versiones:
        for i in insts:
            d = df[(df["version"] == v) & (df["instancia"] == i)].set_index("semilla")["coste"]
            vals = [num(d.get(s, np.nan), 1) for s in semillas]
            m = d.mean()
            mejor = df[(df["instancia"] == i)]["mejor"].iloc[0]
            L.append(f"{etq[v]} & {i} & " + " & ".join(vals) + f" & {num(m, 1)} & {num((m - mejor) / mejor * 100, 2)} \\\\")
        L.append("\\midrule")
    L[-1] = ""
    L.append("\\end{longtable}}\n")
    escribir(f"{nombre}.tex", "\n".join(L))


# ----------------------------------------------------------------------------- fase 5
def fase5(df_p3, mejor_p3_id, etq_p3, instancias, numeros, p1_alg=None, p2_alg=None):
    f = A.DIR_DATOS / "p1_p2.csv"
    if not f.exists():
        print("  [GLOB] no existe datos/p1_p2.csv (formato en datos/LEEME.txt); fase 5 omitida")
        return
    ext = pd.read_csv(f)
    ext = ext[ext["instancia"].isin(instancias)]
    if ext.empty:
        print("  [GLOB] p1_p2.csv sin filas de las 4 instancias; omitida")
        return
    mc = pd.read_csv(A.DIR_DATOS / "mejores_conocidos.csv").set_index("instancia")["mejor"]
    ext["dev"] = (ext["coste"] - ext["instancia"].map(mc)) / ext["instancia"].map(mc) * 100
    filas_df, etq = [], {}
    elegidos = {}
    for pr, pedido in (("P1", p1_alg), ("P2", p2_alg)):
        sub = ext[ext["practica"].astype(str).str.upper().str.replace("PRACTICA", "P").str.strip() == pr]
        if sub.empty:
            print(f"  [GLOB] sin filas de {pr} en p1_p2.csv")
            return
        algs = sorted(sub["algoritmo"].unique())
        if pedido:
            alg = pedido
        elif len(algs) == 1:
            alg = algs[0]
        else:
            alg = sub.groupby("algoritmo")["dev"].mean().sort_values().index[0]
            print(f"  [GLOB] {pr}: varios algoritmos {algs}; se toma el de menor desviación media: {alg}. Usa --p1/--p2 para forzar.")
        s = sub[sub["algoritmo"] == alg].copy()
        # Las prácticas usaron semillas distintas: se emparejan por orden (1ª, 2ª, 3ª semilla de cada instancia)
        s = s.sort_values(["instancia", "semilla"])
        s["semilla"] = s.groupby("instancia").cumcount()
        s["version"] = f"{pr}:{alg}"
        etq[f"{pr}:{alg}"] = f"{pr}: {alg}".replace("_", "\\_")
        elegidos[pr] = f"{pr}:{alg}"
        filas_df.append(s[["version", "instancia", "semilla", "coste", "dev", "tiempo_s"]].assign(iteraciones=np.nan))
    p3 = df_p3[df_p3["version"] == mejor_p3_id].copy().sort_values(["instancia", "semilla"])
    p3["semilla"] = p3.groupby("instancia").cumcount()
    etq[mejor_p3_id] = "P3: " + etq_p3[mejor_p3_id]
    filas_df.append(p3[["version", "instancia", "semilla", "coste", "dev", "tiempo_s", "iteraciones"]])
    g = pd.concat(filas_df, ignore_index=True)
    g["mejor"] = g["instancia"].map(mc)
    vs = [elegidos["P1"], elegidos["P2"], mejor_p3_id]
    etq_txt = {v: etq[v].replace("\\_", "_").replace("$", "") for v in vs}
    res = fase(g, "GLOB", vs, etq, etq_txt, instancias, "Comparación global (prácticas 1, 2 y 3)", numeros)
    # figura de barras agrupadas
    insts = [i for i in instancias if i in set(g["instancia"])]
    fig, ax = plt.subplots(figsize=(6, 3.2))
    w = 0.8 / len(vs)
    for j, v in enumerate(vs):
        y = [g[(g["version"] == v) & (g["instancia"] == i)]["dev"].mean() for i in insts]
        ax.bar(np.arange(len(insts)) + j * w, y, w, label=etq_txt[v], color=COLORES[j])
    ax.set_xticks(np.arange(len(insts)) + w * (len(vs) - 1) / 2)
    ax.set_xticklabels(insts)
    ax.set_ylabel("desviación media (%)")
    ax.legend(frameon=False)
    ax.grid(axis="y", alpha=.3)
    fig.tight_layout()
    fig.savefig(A.DIR_FIGURAS / "fig_GLOB_barras.pdf")
    plt.close(fig)
    return res


# ----------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--fases", type=int, nargs="+", default=[1, 2, 3, 4, 5])
    ap.add_argument("--instancias", nargs="+", default=A.INSTANCIAS)
    ap.add_argument("--p1", help="algoritmo de la práctica 1 a comparar (nombre tal como está en p1_p2.csv)")
    ap.add_argument("--p2", help="algoritmo de la práctica 2 a comparar")
    args = ap.parse_args()

    df = cargar(args.instancias)
    vs_all = {v["id"]: v for v in C.todas_las_versiones()}
    etq = {i: C.etiqueta(v) for i, v in vs_all.items()}
    etq_txt = {i: C.etiqueta_texto(v) for i, v in vs_all.items()}
    numeros = {}
    mejores = {}

    def ids(alg):
        return [i for i, v in vs_all.items() if v["alg"] == alg]

    fact_ab = ("$(\\alpha,\\beta)$", lambda v: f"({vs_all[v]['alfa']},{vs_all[v]['beta']})")
    fact_r = ("Reinicialización", lambda v: "sí" if vs_all[v]["reinic"] else "no")
    fact_s = ("Suavizado", lambda v: "sí" if vs_all[v]["suav"] else "no")
    cfg = {1: ("SCH", [fact_ab], "Fase 1 (SCH)"),
           2: ("SHMP", [fact_ab, fact_r], "Fase 2 (SHMP)"),
           3: ("SHMM", [fact_ab, fact_r, fact_s], "Fase 3 (SHMM)")}
    for f in (1, 2, 3):
        if f not in args.fases:
            continue
        alg, factores, titulo = cfg[f]
        print(f"Fase {f}: {alg}")
        r = fase(df, alg, ids(alg), etq, etq_txt, args.instancias, titulo, numeros, factores)
        if r:
            mejores[alg] = r["mejor"]
        anexo(df, f"anexo_{alg}", ids(alg), etq, args.instancias, f"Resultados individuales de {alg} (S1, S2, S3 = las tres semillas).")

    if 4 in args.fases or 5 in args.fases:
        guardado = A.DIR_DATOS / "mejores_p3.json"
        prev = json.loads(guardado.read_text()) if guardado.exists() else {}
        prev.update(mejores)
        mejores = prev
    if 4 in args.fases:
        print("Fase 4: mejores de SCH / SHMP / SHMM frente a Lin-Kernighan")
        vs4 = [mejores[a] for a in ("SCH", "SHMP", "SHMM") if a in mejores] + (["LK"] if "LK" in set(df["version"]) else [])
        r4 = fase(df, "COMP", vs4, etq, etq_txt, args.instancias, "Fase 4 (mejores de la práctica 3 y Lin-Kernighan)", numeros)
        if r4:
            mejores["P3"] = r4["mejor"]
            if r4["friedman"] is None and len(vs4) >= 2:
                pass
        anexo(df, "anexo_LK", ["LK"], etq, args.instancias, "Resultados individuales de Lin-Kernighan.")
    if 5 in args.fases and "P3" in mejores:
        print("Fase 5: comparación global con las prácticas 1 y 2")
        fase5(df, mejores["P3"], etq, args.instancias, numeros, args.p1, args.p2)

    (A.DIR_DATOS / "mejores_p3.json").write_text(json.dumps(mejores, indent=1, ensure_ascii=False))
    macros = ["% GENERADO AUTOMÁTICAMENTE por scripts/generar_tablas.py. NO EDITAR A MANO."]
    for k, v in sorted(numeros.items()):
        macros.append(f"\\providecommand{{\\{k}}}{{{v}}}")
    escribir("numeros.tex", "\n".join(macros) + "\n")
    print("\nMejores versiones:", json.dumps(mejores, ensure_ascii=False))
    print(f"Tablas en {A.DIR_TABLAS}\nFiguras en {A.DIR_FIGURAS}")


if __name__ == "__main__":
    main()
