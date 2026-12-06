# Evidencia de ejecución (corrida de 2026-12-06, Python 3.13.18, 2 CPU)

Salidas literales de los comandos. Reproducir desde la raíz del repositorio.

## make test-teoria
```
cd deberes/teoria-computacion && python3 -m pytest -q
..........s............................................................. [ 38%]
........................................................................ [ 77%]
..........................................                               [100%]
185 passed, 1 skipped in 5.03s
```

## python -m np_lab.bench tsp 6 7 8 9 10 11 12  (semilla 1)
```
n,algoritmo,estado,segundos,costo
6,brute_force,ok,0.0007,28
6,held_karp,ok,0.0002,28
6,nearest_neighbor,ok,0.0,30
7,brute_force,ok,0.0051,28
7,held_karp,ok,0.0004,28
7,nearest_neighbor,ok,0.0,30
8,brute_force,ok,0.0468,32
8,held_karp,ok,0.0009,32
8,nearest_neighbor,ok,0.0,34
9,brute_force,ok,0.4002,36
9,held_karp,ok,0.0026,36
9,nearest_neighbor,ok,0.0,46
10,brute_force,ok,4.2216,36
10,held_karp,ok,0.0061,36
10,nearest_neighbor,ok,0.0,36
11,brute_force,timeout,10.0,None
11,held_karp,ok,0.0145,36
11,nearest_neighbor,ok,0.0,36
12,brute_force,timeout,10.0,None
12,held_karp,ok,0.0601,36
12,nearest_neighbor,ok,0.0,50
```

## python -m analisis.demo --n 12 --seed 1
```

Instancia random_tsp(n=12, semilla=1) · presupuesto B = 39 (óptimo + 10 %) · cota inferior (MST) = 25
algoritmo               costo  vs óptimo  segundos  V(x,c) acepta  proven
Held-Karp (exacto)         36       +0 %    0.0379           True    True
vecino más cercano         50      +39 %    0.0000          False   False
NN + 2-opt                 36       +0 %    0.0004           True   False
```

## python -m analisis.demo --n 12 --buscar 30
```

n=12: brecha del vecino más cercano contra Held-Karp en 30 semillas
  semilla  30: NN 58 vs óptimo 40  (+45 %)
  semilla   1: NN 50 vs óptimo 36  (+39 %)
  semilla   8: NN 44 vs óptimo 32  (+38 %)
  semilla  13: NN 46 vs óptimo 36  (+28 %)
  semilla   4: NN 46 vs óptimo 36  (+28 %)
  NN fue óptimo en 8 de 30 semillas
```

## python -m analisis.demo --n 40 --seed 1
```

Instancia random_tsp(n=40, semilla=1) · presupuesto B = 72 (óptimo desconocido; se usa NN+2-opt + 10 %) · cota inferior (MST) = 50
algoritmo               costo  vs óptimo  segundos  V(x,c) acepta  proven
vecino más cercano         82          —    0.0001          False   False
NN + 2-opt                 66          —    0.0072           True   False
Brecha CERTIFICADA de NN+2-opt: a lo sumo +32 % sobre el óptimo (vía cota MST)
```

## make autonomia
```
> SIMULACIÓN con supuestos explícitos (decision_lab/assumptions.json). Los ahorros NO son reales hasta usar datos de operación.

### Autonomía · escenario «normal»  (20 días simulados, semilla 1)

| Caso | Despachos fallidos | SLA a tiempo | SLA corporativo | Aprobaciones/día | Viajes sin aprobar | Horas-persona/día | Costo/día (USD) | Ahorro/mes vs manual |
|---|---|---|---|---|---|---|---|---|
| manual_fifo | 19.17 % | 98.2 % | 93.0 % | 0.0 | 0 % | 2.00 | 77 | +0 |
| sistema_plazo · nivel 1 | 0.33 % | 99.7 % | 98.6 % | 13.6 | 0 % | 1.13 | 30 | +1,032 |
| sistema_plazo · nivel 2 | 0.50 % | 99.7 % | 98.6 % | 7.7 | 43 % | 0.84 | 28 | +1,078 | 

### Autonomía · escenario «pico»  (20 días simulados, semilla 1)

| Caso | Despachos fallidos | SLA a tiempo | SLA corporativo | Aprobaciones/día | Viajes sin aprobar | Horas-persona/día | Costo/día (USD) | Ahorro/mes vs manual |
|---|---|---|---|---|---|---|---|---|
| manual_fifo | 25.42 % | 90.0 % | 71.9 % | 0.0 | 0 % | 4.00 | 191 | +0 |
| sistema_plazo · nivel 1 | 0.25 % | 98.2 % | 93.1 % | 16.0 | 0 % | 1.33 | 44 | +3,241 |
| sistema_plazo · nivel 2 | 0.25 % | 98.6 % | 93.8 % | 12.4 | 23 % | 1.16 | 42 | +3,289 | 

### Autonomía · escenario «flota_reducida»  (20 días simulados, semilla 1)

| Caso | Despachos fallidos | SLA a tiempo | SLA corporativo | Aprobaciones/día | Viajes sin aprobar | Horas-persona/día | Costo/día (USD) | Ahorro/mes vs manual |
|---|---|---|---|---|---|---|---|---|
| manual_fifo | 14.67 % | 93.8 % | 79.6 % | 0.0 | 0 % | 2.00 | 73 | +0 |
| sistema_plazo · nivel 1 | 0.33 % | 97.7 % | 91.5 % | 11.7 | 0 % | 0.97 | 29 | +963 |
| sistema_plazo · nivel 2 | 0.50 % | 97.3 % | 89.4 % | 7.1 | 42 % | 0.76 | 29 | +974 | 

### Autonomía · escenario «manual_sin_errores»  (20 días simulados, semilla 1)

| Caso | Despachos fallidos | SLA a tiempo | SLA corporativo | Aprobaciones/día | Viajes sin aprobar | Horas-persona/día | Costo/día (USD) | Ahorro/mes vs manual |
|---|---|---|---|---|---|---|---|---|
| manual_fifo | 0.00 % | 99.8 % | 99.3 % | 0.0 | 0 % | 2.00 | 38 | +0 |
| sistema_plazo · nivel 1 | 0.33 % | 99.7 % | 98.6 % | 13.6 | 0 % | 1.13 | 30 | +174 |
| sistema_plazo · nivel 2 | 0.50 % | 99.7 % | 98.6 % | 7.7 | 43 % | 0.84 | 28 | +220 | 

```

## make cadena
```
> SIMULACIÓN con supuestos explícitos (decision_lab/assumptions.json). Los ahorros NO son reales hasta usar datos de operación.

### Cadena completa · escenario «normal»  (20 días simulados, semilla 1)

| Paso | Falta de producto | Error de empaque | Fallidos de despacho | **Fallidos totales** | SLA a tiempo | Cajas/pedido (llenado) | Cobertura (días) | Horas-persona/día | Costo/día (USD) | Ahorro/mes vs manual |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 · todo manual | 12.0 % | 2.3 % | 16.7 % | **31.0 %** | 84.8 % | 1.62 (68 %) | 2.5 | 5.0 | 166 | +0 |
| 1 · + reposición con punto de pedido | 0.2 % | 3.0 % | 22.0 % | **25.2 %** | 96.0 % | 1.65 (69 %) | 3.7 | 5.7 | 156 | +214 |
| 2 · + packing optimizado | 0.2 % | 1.0 % | 23.5 % | **24.7 %** | 96.3 % | 1.64 (69 %) | 3.7 | 3.8 | 145 | +448 |
| 3 · + despacho optimizado | 0.2 % | 1.0 % | 0.5 % | **1.7 %** | 99.7 % | 1.64 (69 %) | 3.7 | 2.3 | 83 | +1,811 |

Costo/día por componente (USD): movimiento 20.6 · retrabajo 0.9 · penalidad_sla 0.4 · personal_planificacion 3.5 · inventario 16.5 · compras 13.8 · empaque 26.8 · reposicion_personal 0.3 · quiebres 0.4  (último paso) 

### Cadena completa · escenario «pico»  (20 días simulados, semilla 1)

| Paso | Falta de producto | Error de empaque | Fallidos de despacho | **Fallidos totales** | SLA a tiempo | Cajas/pedido (llenado) | Cobertura (días) | Horas-persona/día | Costo/día (USD) | Ahorro/mes vs manual |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 · todo manual | 10.2 % | 2.3 % | 25.3 % | **37.8 %** | 78.1 % | 1.59 (68 %) | 2.4 | 10.1 | 359 | +0 |
| 1 · + reposición con punto de pedido | 0.0 % | 2.8 % | 29.2 % | **32.1 %** | 85.2 % | 1.61 (68 %) | 3.6 | 11.3 | 343 | +361 |
| 2 · + packing optimizado | 0.0 % | 0.8 % | 27.1 % | **27.9 %** | 88.2 % | 1.60 (69 %) | 3.6 | 7.5 | 302 | +1,252 |
| 3 · + despacho optimizado | 0.0 % | 0.8 % | 0.4 % | **1.2 %** | 99.6 % | 1.60 (69 %) | 3.6 | 4.0 | 137 | +4,894 |

Costo/día por componente (USD): movimiento 29.6 · retrabajo 1.5 · penalidad_sla 1.0 · personal_planificacion 4.2 · inventario 32.7 · compras 15.2 · empaque 51.9 · reposicion_personal 0.4 · quiebres 0.0  (último paso) 

### Cadena completa · escenario «flota_reducida»  (20 días simulados, semilla 1)

| Paso | Falta de producto | Error de empaque | Fallidos de despacho | **Fallidos totales** | SLA a tiempo | Cajas/pedido (llenado) | Cobertura (días) | Horas-persona/día | Costo/día (USD) | Ahorro/mes vs manual |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 · todo manual | 12.0 % | 2.3 % | 17.2 % | **31.5 %** | 80.0 % | 1.62 (68 %) | 2.5 | 5.0 | 171 | +0 |
| 1 · + reposición con punto de pedido | 0.2 % | 3.0 % | 19.3 % | **22.5 %** | 90.5 % | 1.65 (69 %) | 3.7 | 5.7 | 156 | +329 |
| 2 · + packing optimizado | 0.2 % | 1.0 % | 18.5 % | **19.7 %** | 92.8 % | 1.64 (69 %) | 3.7 | 3.8 | 139 | +699 |
| 3 · + despacho optimizado | 0.2 % | 1.0 % | 0.5 % | **1.7 %** | 98.7 % | 1.64 (69 %) | 3.7 | 2.2 | 83 | +1,926 |

Costo/día por componente (USD): movimiento 19.5 · retrabajo 0.9 · penalidad_sla 1.6 · personal_planificacion 3.3 · inventario 16.5 · compras 13.8 · empaque 26.8 · reposicion_personal 0.3 · quiebres 0.4  (último paso) 

### Cadena completa · escenario «manual_sin_errores»  (20 días simulados, semilla 1)

| Paso | Falta de producto | Error de empaque | Fallidos de despacho | **Fallidos totales** | SLA a tiempo | Cajas/pedido (llenado) | Cobertura (días) | Horas-persona/día | Costo/día (USD) | Ahorro/mes vs manual |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 · todo manual | 12.0 % | 2.3 % | 0.0 % | **14.3 %** | 87.0 % | 1.62 (68 %) | 2.5 | 5.0 | 131 | +0 |
| 1 · + reposición con punto de pedido | 0.2 % | 3.0 % | 0.0 % | **3.2 %** | 98.2 % | 1.65 (69 %) | 3.7 | 5.7 | 111 | +439 |
| 2 · + packing optimizado | 0.2 % | 1.0 % | 0.0 % | **1.2 %** | 99.2 % | 1.64 (69 %) | 3.7 | 3.8 | 97 | +744 |
| 3 · + despacho optimizado | 0.2 % | 1.0 % | 0.5 % | **1.7 %** | 99.7 % | 1.64 (69 %) | 3.7 | 2.3 | 83 | +1,045 |

Costo/día por componente (USD): movimiento 20.6 · retrabajo 0.9 · penalidad_sla 0.4 · personal_planificacion 3.5 · inventario 16.5 · compras 13.8 · empaque 26.8 · reposicion_personal 0.3 · quiebres 0.4  (último paso) 

```

## No ejecutado
Código Java del laboratorio, pipelines de GitHub Actions, stack con Docker y consultas SQL contra un Postgres real.
