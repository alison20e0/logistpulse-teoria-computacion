"""Experimentos propios del equipo para el escenario B («ruta óptima garantizada»).

No modifica np_lab: solo lo importa. Uso (desde deberes/teoria-computacion):
    python -m analisis.experimento_garantia            # todo, escribe analisis/resultados.json
    python -m analisis.experimento_garantia limite     # solo E1 (tiempo y memoria de Held-Karp)

E1 · Límite práctico de Held-Karp: tiempo y memoria pico para n = 10..19 (semilla 1, proceso aparte, 60 s).
E2 · Calidad de la heurística en 30 semillas: brecha de NN y NN+2-opt contra el óptimo (Held-Karp).
E3 · Cota inferior (árbol de expansión mínima): cuánto se puede CERTIFICAR sin conocer el óptimo.
E4 · n = 40 (flota 10 ×): heurísticas y OR-Tools (si está instalado) con brecha certificada contra la cota.
"""
from __future__ import annotations

import json
import multiprocessing as mp
import resource
import statistics
import sys
import time
from pathlib import Path

from np_lab import tsp
from np_lab.instances import random_tsp

AQUI = Path(__file__).resolve().parent


# --------------------------------------------------------------- utilidades
def cota_inferior_mst(dist) -> int:
    """Todo ciclo que visita los n+1 nodos cuesta ≥ peso del árbol de expansión mínima (Prim, O(n²)).
    Válida porque la matriz es simétrica y no negativa (Manhattan)."""
    m = len(dist)
    en_arbol, mejor, total = [False] * m, [float("inf")] * m, 0
    mejor[0] = 0
    for _ in range(m):
        u = min((i for i in range(m) if not en_arbol[i]), key=lambda i: mejor[i])
        en_arbol[u], total = True, total + mejor[u]
        for v in range(m):
            if not en_arbol[v] and dist[u][v] < mejor[v]:
                mejor[v] = dist[u][v]
    return int(total)


def _hk_medido(q, n, seed):
    d = random_tsp(n, seed)
    t0 = time.perf_counter()
    _, c = tsp.held_karp(d)
    q.put((time.perf_counter() - t0, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024, c))


def held_karp_con_limite(n, seed=1, segundos=60):
    ctx = mp.get_context("spawn")
    q = ctx.Queue()
    p = ctx.Process(target=_hk_medido, args=(q, n, seed))
    p.start()
    p.join(segundos)
    if p.is_alive():
        p.terminate()
        p.join()
        return {"n": n, "estado": "timeout", "segundos": segundos}
    if q.empty():
        return {"n": n, "estado": "error"}
    s, mb, c = q.get()
    return {"n": n, "estado": "ok", "segundos": round(s, 3), "memoria_mb": round(mb, 1), "costo": c}


def ortools_tsp(dist, segundos=2):
    try:
        from ortools.constraint_solver import pywrapcp, routing_enums_pb2
    except ImportError:
        return None
    m = len(dist)
    man = pywrapcp.RoutingIndexManager(m, 1, 0)
    rt = pywrapcp.RoutingModel(man)
    cb = rt.RegisterTransitCallback(lambda i, j: dist[man.IndexToNode(i)][man.IndexToNode(j)])
    rt.SetArcCostEvaluatorOfAllVehicles(cb)
    prm = pywrapcp.DefaultRoutingSearchParameters()
    prm.first_solution_strategy = routing_enums_pb2.FirstSolutionStrategy.PATH_CHEAPEST_ARC
    prm.local_search_metaheuristic = routing_enums_pb2.LocalSearchMetaheuristic.GUIDED_LOCAL_SEARCH
    prm.time_limit.seconds = segundos
    t0 = time.perf_counter()
    sol = rt.SolveWithParameters(prm)
    seg = time.perf_counter() - t0
    idx, tour = rt.Start(0), []
    while not rt.IsEnd(idx):
        nodo = man.IndexToNode(idx)
        if nodo != 0:
            tour.append(nodo)
        idx = sol.Value(rt.NextVar(idx))
    return tour, tsp.tour_cost(dist, tour), seg


def _t(fn):
    t0 = time.perf_counter()
    out = fn()
    return out, time.perf_counter() - t0


# --------------------------------------------------------------- experimentos
def e1_limite(ns=range(10, 20)):
    filas = []
    for n in ns:
        f = held_karp_con_limite(n)
        filas.append(f)
        print("E1", f, flush=True)
        if f["estado"] != "ok":
            break
    return filas


def e2_calidad(ns=(8, 10, 12, 14), semillas=range(1, 31)):
    filas = []
    for n in ns:
        g_nn, g_2o, optimos_nn, optimos_2o = [], [], 0, 0
        for s in semillas:
            d = random_tsp(n, s)
            _, opt = tsp.held_karp(d)
            nn = tsp.nearest_neighbor(d)
            c_nn = tsp.tour_cost(d, nn)
            c_2o = tsp.tour_cost(d, tsp.two_opt(d, nn))
            g_nn.append(100 * (c_nn - opt) / opt)
            g_2o.append(100 * (c_2o - opt) / opt)
            optimos_nn += c_nn == opt
            optimos_2o += c_2o == opt
        f = {"n": n, "semillas": len(semillas),
             "nn_brecha_media": round(statistics.mean(g_nn), 1), "nn_brecha_max": round(max(g_nn), 1),
             "nn_optimos": optimos_nn,
             "2opt_brecha_media": round(statistics.mean(g_2o), 1), "2opt_brecha_max": round(max(g_2o), 1),
             "2opt_optimos": optimos_2o}
        filas.append(f)
        print("E2", f, flush=True)
    return filas


def e3_cota(ns=(10, 12, 14), semillas=range(1, 31)):
    filas = []
    for n in ns:
        holgura = []
        for s in semillas:
            d = random_tsp(n, s)
            _, opt = tsp.held_karp(d)
            holgura.append(100 * (opt - cota_inferior_mst(d)) / opt)
        f = {"n": n, "opt_sobre_cota_media": round(statistics.mean(holgura), 1), "opt_sobre_cota_max": round(max(holgura), 1)}
        filas.append(f)
        print("E3", f, flush=True)
    return filas


def e4_crecimiento(n=40, semillas=range(1, 11)):
    filas = []
    for s in semillas:
        d = random_tsp(n, s)
        lb = cota_inferior_mst(d)
        nn, t_nn = _t(lambda: tsp.nearest_neighbor(d))
        t2, t_2o = _t(lambda: tsp.two_opt(d, nn))
        c_nn, c_2o = tsp.tour_cost(d, nn), tsp.tour_cost(d, t2)
        _, t_v = _t(lambda: tsp.verify_tour(d, c_2o, t2))
        f = {"semilla": s, "cota": lb, "nn": c_nn, "nn_s": round(t_nn, 4), "2opt": c_2o, "2opt_s": round(t_2o, 3),
             "verificar_s": round(t_v, 6), "2opt_brecha_cert_max": round(100 * (c_2o - lb) / lb, 1)}
        ort = ortools_tsp(d)
        if ort:
            f.update({"ortools": ort[1], "ortools_s": round(ort[2], 2),
                      "ortools_brecha_cert_max": round(100 * (ort[1] - lb) / lb, 1),
                      "ortools_valido": tsp.verify_tour(d, ort[1], ort[0])})
        filas.append(f)
        print("E4", f, flush=True)
    return filas


def main(argv):
    if len(argv) > 1 and argv[1] == "limite":
        e1_limite()
        return 0
    res = {"E1_limite_held_karp": e1_limite(), "E2_calidad_heuristica": e2_calidad(),
           "E3_cota_inferior": e3_cota(), "E4_n40": e4_crecimiento(),
           "maquina": {"python": sys.version.split()[0], "cpus": mp.cpu_count()}}
    (AQUI / "resultados.json").write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
    print("escrito analisis/resultados.json")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
