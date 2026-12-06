# Análisis propio del equipo · Escenario B («ruta óptima garantizada»)

Scripts nuevos del equipo: **no modifican `np_lab/`**, solo lo importan. Todo se ejecuta desde `deberes/teoria-computacion`.

| Comando | Qué produce | Tiempo aprox. |
|---|---|---|
| `python -m analisis.experimento_garantia` | E1–E4 → `analisis/resultados.json` (límite de Held-Karp, calidad de la heurística en 30 semillas, cota MST, n = 40 con OR-Tools si está instalado) | ~2 min |
| `python -m analisis.experimento_garantia limite` | Solo E1: tiempo y memoria de Held-Karp, n = 10..19 | ~20 s |
| `python -m analisis.demo --n 12 --seed 1` | Una instancia: Held-Karp vs NN vs NN+2-opt, con V y `proven` | < 1 s |
| `python -m analisis.demo --n 12 --buscar 30` | Peores semillas para el vecino más cercano | ~2 s |
| `python -m analisis.demo --n 40 --seed 1` | Sin exacto: heurística + brecha certificada por la cota MST | < 1 s |

OR-Tools es opcional (`pip install ortools`); sin él, E4 omite esa columna.

## Guion de la demostración en vivo (4 min)

1. **Pruebas** (20 s): `make test-teoria` → observado: **185 aprobadas, 1 omitida** (la hoja declara 186).
2. **Benchmark** (60 s): `python -m np_lab.bench tsp 6 7 8 9 10 11 12`. *Antes de dar Enter, predecir:* «la fuerza bruta se multiplica ~×10 por parada y no llega a n = 11; Held-Karp queda en milisegundos». Observado: 0,39 s → 3,9 s → timeout; Held-Karp 0,03 s con n = 12.
3. **Cambiar n en vivo** (60 s): `python -m analisis.experimento_garantia limite`. *Predecir:* «Held-Karp crece ×2,3 por parada y pasa los 2 s cerca de n = 17». Observado: 0,37 s (15) · 0,85 s (16) · 1,95 s (17) · 10 s (19).
4. **Cambiar la semilla; la heurística pierde** (60 s): `python -m analisis.demo --n 12 --seed 1` → NN 50 vs óptimo 36 (+39 %); **V rechaza la ruta de NN aunque existe una de 36**: un «no» de la heurística no prueba inviabilidad. Pedir al jurado una semilla: `--seed <k>` y predecir «NN será igual o peor que Held-Karp, nunca mejor».
5. **Crecimiento** (40 s): `python -m analisis.demo --n 40 --seed 1` → no hay exacto; solo ruta verificada y brecha certificada ≤ 32 %.

Nota: `np_lab.bench` no acepta semilla por línea de comandos (fija `seed=1`); por eso la demo usa `analisis.demo`.
