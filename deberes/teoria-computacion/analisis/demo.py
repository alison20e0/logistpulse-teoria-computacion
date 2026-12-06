"""Demostración en vivo: cambie n o la semilla, PREDIGA y luego ejecute.

    python -m analisis.demo --n 12 --seed 1        # una instancia: Held-Karp vs vecino más cercano vs NN+2-opt
    python -m analisis.demo --n 12 --buscar 30     # recorre 30 semillas y muestra dónde pierde más la heurística
    python -m analisis.demo --n 40 --seed 1        # tamaño donde el exacto ya no es opción: solo heurística + cota

Qué mirar: el verificador V acepta las tres rutas si caben en el presupuesto, pero solo Held-Karp prueba
que la ruta es ÓPTIMA (proven=True). V comprueba factibilidad, no optimalidad.
"""
from __future__ import annotations

import argparse
import time

from np_lab import tsp
from np_lab.instances import random_tsp

from .experimento_garantia import cota_inferior_mst

LIMITE_EXACTO = 15  # política propuesta: exacto hasta 15 paradas (0,37 s medido; margen ~5× bajo el límite de 2 s)


def medir(fn):
    t0 = time.perf_counter()
    out = fn()
    return out, time.perf_counter() - t0


def una(n, seed, holgura):
    d = random_tsp(n, seed)
    cota = cota_inferior_mst(d)
    nn, t_nn = medir(lambda: tsp.nearest_neighbor(d))
    dos, t_2o = medir(lambda: tsp.two_opt(d, nn))
    filas = [("vecino más cercano", nn, t_nn, False), ("NN + 2-opt", dos, t_nn + t_2o, False)]
    opt = None
    if n <= 19:
        (hk, opt), t_hk = medir(lambda: tsp.held_karp(d))
        filas.insert(0, ("Held-Karp (exacto)", hk, t_hk, True))
    presupuesto = int((opt if opt is not None else tsp.tour_cost(d, dos)) * (1 + holgura))
    print(f"\nInstancia random_tsp(n={n}, semilla={seed}) · presupuesto B = {presupuesto} "
          f"(óptimo{'' if opt is not None else ' desconocido; se usa NN+2-opt'} + {int(holgura * 100)} %) · cota inferior (MST) = {cota}")
    print(f"{'algoritmo':22} {'costo':>6} {'vs óptimo':>10} {'segundos':>9} {'V(x,c) acepta':>14} {'proven':>7}")
    for nombre, tour, seg, proven in filas:
        c = tsp.tour_cost(d, tour)
        brecha = f"+{100 * (c - opt) / opt:.0f} %" if opt else "—"
        print(f"{nombre:22} {c:6d} {brecha:>10} {seg:9.4f} {str(tsp.verify_tour(d, presupuesto, tour)):>14} {str(proven):>7}")
    if opt is None:
        c = tsp.tour_cost(d, dos)
        print(f"Brecha CERTIFICADA de NN+2-opt: a lo sumo +{100 * (c - cota) / cota:.0f} % sobre el óptimo (vía cota MST)")
    elif n > LIMITE_EXACTO:
        print(f"Nota: n={n} supera el límite propuesto de {LIMITE_EXACTO} paradas para prometer óptimo en ≤ 2 s.")


def buscar(n, k):
    print(f"\nn={n}: brecha del vecino más cercano contra Held-Karp en {k} semillas")
    res = []
    for s in range(1, k + 1):
        d = random_tsp(n, s)
        _, opt = tsp.held_karp(d)
        c = tsp.tour_cost(d, tsp.nearest_neighbor(d))
        res.append((100 * (c - opt) / opt, s, c, opt))
    res.sort(reverse=True)
    for g, s, c, opt in res[:5]:
        print(f"  semilla {s:3d}: NN {c} vs óptimo {opt}  (+{g:.0f} %)")
    print(f"  NN fue óptimo en {sum(1 for g, *_ in res if g == 0)} de {k} semillas")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=12)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--holgura", type=float, default=0.10, help="presupuesto = óptimo × (1 + holgura)")
    ap.add_argument("--buscar", type=int, default=0, help="recorrer k semillas")
    a = ap.parse_args()
    buscar(a.n, a.buscar) if a.buscar else una(a.n, a.seed, a.holgura)
