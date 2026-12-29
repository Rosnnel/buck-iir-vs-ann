# IIR y ANN en FPGA · Resultados de regulación

¿Cambia la conclusión si solo comparamos los últimos cinco segundos de un ensayo? En la subida de tensión, la ANN obtiene un error medio de **0,265** cuentas ADC durante todo el tramo, frente a **13,947** del IIR. En los cinco segundos finales el IIR obtiene **0,181** frente a **0,249** de la ANN.

| Perturbación | MAE IIR | MAE ANN |
|---|---:|---:|
| Entrada de 10,3 a 12,3 V | 13,947 | 0,265 |
| Entrada de 10,3 a 8,3 V | 49,682 | 0,176 |
| Carga de 5 a 10 Ω | 2,881 | 0,076 |
| Carga de 5 a 47 Ω | 11,075 | 0,129 |
| Carga de 5 a 100 Ω | 86,901 | 0,072 |
| Carga de 5 Ω a 1 kΩ | 324,394 | 0,472 |

## Comparar las dos ventanas

Ejecuta `python3 comparar.py`. El [script](comparar.py) agrupa los [doce resúmenes experimentales](resultados.csv) en seis parejas y muestra la diferencia absoluta de los errores medios de ambos controladores. El MAE expresa el promedio del valor absoluto del error. Cada fila conserva la duración y el número de muestras de la sesión.

Las pruebas se realizaron en días diferentes y sus ventanas tienen duraciones distintas. La telemetría puede omitir transitorios breves. Los resultados describen estos ensayos y no prueban superioridad universal. La publicación se limita a resultados agregados. La [arquitectura de inferencia](https://github.com/Rosnnel/ANN-Modular-Verilog) se estudia por separado con valores sintéticos.

Rosnnel Moncada · [Licencia de estudio individual](LICENSE). Docencia institucional y uso comercial por acuerdo separado cuando se requiera autorización.
