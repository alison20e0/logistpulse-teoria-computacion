---
title: "Análisis estratégico · Escenario B: ¿podemos prometer «ruta óptima garantizada»?"
subtitle: "Proyecto final · Teoría de la Computación · LOGISTPULSE · USFQ"
author: "Equipo: Alison Estrella · Renata Novoa"
date: "Quito, 27 de noviembre de 2026"
lang: es
---

## 1. La decisión

Un cliente corporativo pide «ruta óptima garantizada» para sus despachos multi-parada. **Decidimos sí prometerla, pero solo para viajes de hasta 15 paradas, calculada con un algoritmo exacto en menos de 2 s.** Por encima de ese tamaño prometemos una **ruta factible verificada**, sin optimalidad, con la brecha máxima que podemos certificar. Hoy el validador del agente limita los viajes a 12 paradas (`MAX_STOPS = 12`), así que **todos los viajes actuales caben en la garantía**.

**Del negocio a la clase de complejidad.** La entrada es una matriz de costos de (n+1)×(n+1), donde el nodo 0 es el origen y n las paradas, más un presupuesto B = batería − reserva de 20 %. Cada unidad de costo equivale a 1 % de batería y 2 min de robot (`models.py`, `assumptions.json`).

- **Versión de decisión: TSP-DEC.** «¿Existe un ciclo que visite cada parada una vez con costo ≤ B?» Es **NP-completo**. El certificado es el orden de paradas, y el verificador V (`verify_tour`, `verify_certificate`) comprueba que sea una permutación de 1..n y que su costo sea ≤ B en **O(n)**.
- **Versión de optimización:** «dame el ciclo de costo mínimo». Es **NP-difícil**.
- **Lo que promete el cliente es la segunda, y V no la certifica.** V prueba *factibilidad*, no *optimalidad*. No conocemos un certificado corto de que una ruta sea óptima: afirmar que ningún ciclo cuesta menos de c es una pregunta coNP. La garantía de óptimo descansa en que el solver sea exacto (Held-Karp, O(n²·2ⁿ)) y esté probado, no en V.
- **Las tres preguntas son decidibles:** hay (n−1)! ciclos finitos. El límite es de **complejidad** (tiempo y memoria), no de decidibilidad.

## 2. Evidencia del laboratorio

**Ejecuciones propias**, en una máquina de 2 CPU, Python 3, desde `deberes/teoria-computacion`:

- **`make test-teoria`:** 185 pruebas aprobadas y 1 omitida, frente a las 186 «en verde» que declara la hoja.
- **`python -m np_lab.bench tsp 6 … 12`** (semilla 1): la fuerza bruta pasa de 0,39 s con n = 9 a 3,9 s con n = 10, y llega al límite de 10 s desde n = 11. **Held-Karp** responde en 0,03 s con n = 12.
- **Experimentos propios** (`python -m analisis.experimento_garantia`, archivo `analisis/resultados.json`):

| n paradas | 12 | 15 | 16 | 17 | 18 | 19 | 25 (extrapolado ×2,3 por parada) | 40 |
|---|---|---|---|---|---|---|---|---|
| Held-Karp, tiempo | 0,03 s | **0,37 s** | 0,85 s | 1,95 s | 4,5 s | 10,0 s | ~25 min | inviable |
| Held-Karp, memoria pico | 18 MB | 29 MB | 42 MB | 71 MB | 126 MB | 252 MB | ~16 GB | inviable |

| Calidad en 30 semillas (frente al óptimo) | n = 8 | n = 10 | n = 12 | n = 14 |
|---|---|---|---|---|
| Vecino más cercano (NN), brecha media / máxima | 10 % / 50 % | 13 % / 50 % | 14 % / 45 % | 17 % / 53 % |
| NN + 2-opt, brecha media / máxima | 1,3 % / 14 % | 3,6 % / 14 % | 2,4 % / 17 % | 4,3 % / 18 % |
| Veces que NN + 2-opt halló el óptimo | 26 / 30 | 18 / 30 | 22 / 30 | 17 / 30 |

**Con n = 40** (flota 10×, 10 semillas), sin poder calcular el óptimo:

| Método | Tiempo por viaje | Costo medio | Brecha certificada frente a la cota |
|---|---|---|---|
| NN + 2-opt | 7 ms | 62,6 | 16–36 % |
| OR-Tools con búsqueda local guiada (sustituto del solver externo) | 2 s | 59,4 (≈ 5 % mejor) | 16–29 % |

La cota inferior es el árbol de expansión mínima (MST), y es holgada: el óptimo exacto queda 24–28 % por encima de ella (n = 10–14), así que la «brecha certificada» sobrestima la real. Verificar un ciclo de 40 paradas tarda ~10 µs.

## 3. Alternativas

| Alternativa | Qué ganamos | Qué perdemos / riesgo | Garantía y cómputo por viaje | Costo |
|---|---|---|---|---|
| **A0 · No hacer nada** (no prometer) | Sin compromiso legal | Se pierde al cliente; la calidad no se comunica | Ninguna escrita · ≤ 0,03 s | USD 0 |
| **A1 · Óptimo sin condiciones** | Argumento comercial fuerte | **Imposible de cumplir** con más de ~17 paradas en 2 s; con 40 no hay exacto práctico | Solo hasta n ≈ 17 · crece ×2,3 por parada | Penalidades por incumplimiento (SUPUESTO) |
| **A2 · Garantía acotada** *(recomendada)* | Óptimo probado hasta n = 15; arriba, ruta verificada con brecha informada | Más de 15 paradas sin óptimo | **Sí**: Held-Karp + V · 0,37 s con n = 15 | ~16 h de ajuste (SUPUESTO) |
| **A3 · Solver externo** (servicio u OR-Tools) | ≈ 5 % mejor costo con n = 40 | Tampoco prueba óptimo; dependencia, datos afuera, costo de salida | Igual que la heurística si **conservamos V** · 2 s | 40–80 h + licencia o API (SUPUESTO); OR-Tools es libre |

**Criterios:** (1) garantía demostrable, con `proven=True` y V; (2) ≤ 2 s por viaje, el `time_limit_s` del plugin; (3) brecha frente al óptimo; (4) costo y dependencia. A2 domina a A1 en el criterio 1 y a A0 en el criterio 3. Frente a A3, gana en dependencia y empata en garantía, porque ningún método de búsqueda local prueba optimalidad.

## 4. Costos, beneficios y supuestos

- **Costo de no ser óptimo.** Con n = 12, NN pierde en promedio 14 % sobre un óptimo típico de ~36 unidades: ≈ 5 unidades por viaje, que son **≈ 10 min de robot, 5 % de batería y USD 0,29** (USD 0,06 por unidad, SUPUESTO del laboratorio). NN + 2-opt baja esa pérdida a ≈ 2,4 % (≈ USD 0,05 por viaje).
- **El costo más grave no es el dinero, sino la factibilidad.** Con la semilla 1 y n = 12, el óptimo cuesta 36 y NN cuesta 50. Con un presupuesto de 39, V **rechaza** la ruta de NN aunque exista una de 36. Un «no» de la heurística se convierte en un viaje dividido o en una espera de carga: más despachos fallidos y peor SLA.
- **Costo de garantizar el óptimo:** con n ≤ 15, menos de 0,4 s de CPU por viaje. Es despreciable.
- **Si n crece 10×** (de 8 a 40 paradas): Held-Karp pasa a ser inviable (~25 min y ~16 GB ya con n = 25). La garantía se convierte en brecha certificada, y para viajes grandes conviene **partir en sub-viajes de ≤ 15 paradas**. Cada sub-viaje mantiene el óptimo probado, pero la unión no es óptima globalmente.
- **El beneficio de la cadena es un supuesto, no una medición.** `make autonomia` estima un ahorro de USD +1 032/mes en el escenario normal, pero se apoya en que el despacho manual subestima la batería en 25 % (SUPUESTO). En el escenario «manual sin errores», el sistema tiene **más** despachos fallidos que el manual (0,33 % frente a 0 %) y el ahorro cae a USD +174/mes.
- **Datos que cambiarían la conclusión** (se piden en `docs/SOLICITUD_DATOS_DANEC.md`): si más del 20 % de los viajes reales tiene más de 15 paradas, A3 gana peso; si los tiempos medidos difieren de la distancia Manhattan, el «óptimo» es de una matriz que no es la real; y el costo real del minuto de robot y la tasa de error del despacho manual.

## 5. Riesgos, gobernanza y límites

| Riesgo | Prob. / impacto | Dueño | Control existente | Qué NO se verificó |
|---|---|---|---|---|
| Una heurística responde «no» y se interpreta como «imposible» | Media / alto | Jefe de despacho | `proven=False` + nota «no prueba que no exista» + V + aprobación humana | Que la interfaz muestre `proven` a quien aprueba |
| Se promete «óptimo» con una matriz que no es la real | Alta / medio | Analítica | Cláusula: «óptimo respecto de la matriz vigente al calcular» | Tiempos reales de la planta (el laboratorio usa Manhattan) |
| Un viaje con más de 15 paradas entra en la ruta exacta y supera los 2 s | Baja / medio | Ingeniería | `EXACT_DP_MAX_N = 15`, `MAX_STOPS = 12`, *timeout* del benchmark | Rendimiento en el servidor real, solo medido en una máquina de 2 CPU |
| El solver externo devuelve una ruta inválida | Baja / alto | Ingeniería | V se ejecuta siempre, sin importar el solver | Contrato y SLA de un proveedor real |
| Error del código exacto (bug) | Baja / alto | Ingeniería | 185 pruebas que pasan; Held-Karp coincide con la fuerza bruta en el benchmark | Código Java del laboratorio, GitHub Actions y el stack con Docker: **sin ejecutar** por el equipo |

**Dónde termina la garantía:** V asegura que la ruta **visita todas las paradas y cabe en la batería**, no que sea la mejor; `proven=True` asegura optimalidad **respecto de la matriz de costos**, no del tráfico real; y **nada** asegura el SLA si las condiciones cambian después del cálculo.

**Cláusula propuesta:**

> «Para cada viaje de hasta 15 paradas, LOGISTPULSE entrega la ruta de **costo mínimo** según la matriz de tiempos vigente al momento del cálculo, obtenida con un algoritmo exacto y marcada como *probada* en el registro de auditoría. Para viajes de más de 15 paradas, entrega una ruta **verificada** que visita cada parada exactamente una vez y respeta la reserva de batería, e informa en el registro su cota máxima de exceso sobre el óptimo. La garantía no cubre variaciones de tráfico, bloqueos ni cambios del pedido posteriores al cálculo.»

## 6. Recomendación y conexión con el Deber 3

- **Estrategia:** exacto hasta 15 paradas (fuerza bruta hasta 8, Held-Karp de 9 a 15); por encima, NN + 2-opt con V y la brecha registrada; un solver externo solo si los datos reales muestran viajes grandes frecuentes, y **conservando V**.
- **Autonomía: nivel 1.** En `make autonomia` (escenario normal), el nivel 2 baja las aprobaciones de 13,6 a 7,7 por día y libera 0,29 horas-persona por día (solo USD 46/mes más de ahorro), pero los despachos fallidos suben de 0,33 % a 0,50 %; en «flota reducida», el SLA corporativo cae de 91,5 % a 89,4 %. Con un cliente que exige garantía, no compensa. **Para pasar a nivel 2:** 8 semanas con datos reales en las que el nivel 2 no tenga más fallidos que el 1, y aprobación del cliente.
- **Qué cambió respecto al Deber 3:** se mantienen el nivel 1, el validador determinista y «el agente propone, V decide». Lo nuevo: ahora hay cifras medidas y no solo literatura; V verifica *factibilidad* pero no *optimalidad*, así que prometer el óptimo exige además un solver exacto probado; y el beneficio simulado depende de un supuesto, la tasa de error del despacho manual.
- **Próximo paso (30 días):** registrar n, `proven`, el costo y el tiempo de cómputo de cada viaje real, y pedir la matriz de tiempos medidos. La meta es que más del 95 % de los viajes queden en la zona de óptimo probado.

## Evidencia de la demostración

| Comando | Parámetro cambiado | Predicción | Observado |
|---|---|---|---|
| `python -m np_lab.bench tsp 6 … 12` | — | La fuerza bruta se vuelve ~10× más lenta por parada | 0,39 s → 3,9 s → *timeout* |
| `python -m analisis.demo --n 12 --seed 1` | semilla 1 | NN pierde y V rechaza su ruta | NN 50 frente a óptimo 36 (+39 %); V rechaza NN y acepta Held-Karp |
| `python -m analisis.demo --n 12 --buscar 30` | 30 semillas | NN óptimo en menos de un tercio de los casos | 8 de 30; el peor caso, +45 % (semilla 30) |
| `python -m analisis.demo --n 40 --seed 1` | n = 40 | Sin exacto; solo brecha certificada | NN + 2-opt 66, cota 50, a lo sumo +32 % |

**Declaración de uso de IA.** Usamos Claude (Anthropic) para leer el paquete, ejecutar los comandos, escribir los scripts `analisis/` y redactar un borrador de este informe. Verificamos a mano, ejecutando de nuevo los comandos de la tabla anterior, que las cifras coinciden con la salida en pantalla. No verificamos el código Java, los pipelines, el stack con Docker ni datos reales de la empresa. Cada integrante puede explicar y defender lo entregado.
