# LOGISTPULSE · Teoría de la Computación · Proyecto final

**Escenario B: ¿podemos prometer «ruta óptima garantizada»?**

Equipo: Alison Estrella · Renata Novoa · USFQ · Teoría de la Computación

## Decisión

Sí se puede prometer la ruta óptima, pero solo para viajes de **hasta 15 paradas** (algoritmo exacto, 0,37 s con n=15). Por encima de ese tamaño se entrega una **ruta verificada** con su brecha declarada, sin promesa de óptimo. El validador V comprueba *factibilidad*, no optimalidad. Recomendación de autonomía: **nivel 1**.

## Qué contiene la entrega

| Ruta | Contenido |
|---|---|
| `deberes/teoria-computacion/informe/` | Informe estratégico (4 páginas, PDF y fuente en Markdown) |
| `deberes/teoria-computacion/presentacion/` | Diapositivas de la exposición (12 min) |
| `deberes/teoria-computacion/analisis/` | Scripts propios del equipo: demostración y experimentos (no modifican `np_lab/`) |
| `evidencia/EJECUCIONES.md` | Salida literal de las pruebas, el benchmark, la demostración, `make autonomia` y `make cadena` |
| `PREPARACION_SUSTENTACION.md` | Preguntas probables del jurado con respuesta y cifra |

El resto del repositorio (`base/`, `contracts/`, `docs/`, `deberes/teoria-computacion/np_lab/`) es el paquete base del docente, que el código del equipo utiliza.

## Cómo reproducir la evidencia

Requiere Python 3 y `pytest`. Desde la raíz del repositorio:

    make test-teoria
    make autonomia
    make cadena

Desde `deberes/teoria-computacion`:

    python -m np_lab.bench tsp 6 7 8 9 10 11 12
    python -m analisis.demo --n 12 --seed 1       # Held-Karp vs vecino más cercano vs NN+2-opt, con V
    python -m analisis.demo --n 12 --buscar 30    # peores semillas del vecino más cercano
    python -m analisis.demo --n 40 --seed 1       # sin exacto: brecha certificada
    python -m analisis.experimento_garantia       # E1-E4, escribe analisis/resultados.json (~2 min)

## Estado de la verificación

- `make test-teoria`: **185 pruebas aprobadas y 1 omitida** (falta `pglast`), frente a las 186 que declara el paquete.
- Los tiempos se midieron en una sola máquina (2 CPU). Los experimentos de calidad usan 30 semillas por tamaño.
- Los valores para n = 25 son una extrapolación del factor ×2,3 por parada, no una medición.
- **No se ejecutó:** código Java del laboratorio, pipelines de GitHub Actions, stack con Docker ni consultas SQL contra un Postgres real.
- Los ahorros de `make autonomia` y `make cadena` son simulación con supuestos ilustrativos, no resultados reales.

## Declaración de uso de IA

Usamos Claude (Anthropic) para leer el paquete, ejecutar los comandos, escribir los scripts de `analisis/` y redactar borradores del informe y de este repositorio. Verificamos a mano, ejecutando de nuevo los comandos, que las cifras del informe coinciden con la salida en pantalla. No verificamos el código Java, los pipelines, el stack con Docker ni datos reales de la empresa. Cada integrante puede explicar y defender lo entregado.
