# Comparación de dos controladores implementados en FPGA para un convertidor buck

Al modificar la tensión de entrada de un convertidor buck o la resistencia conectada a su salida, se presenta una variación en la tensión que se desea regular. La magnitud de esta variación y el tiempo que tarda el sistema en retornar a la condición de operación inciden en el error registrado durante el ensayo. Por esta razón, al comparar dos controladores es necesario establecer sobre qué intervalo se calcula el error.

Para realizar la comparación se seleccionaron seis condiciones de funcionamiento en las que se contaba con registros del controlador IIR y del controlador basado en una red neuronal artificial. En cada tramo se calculó el promedio del valor absoluto del error, expresado en cuentas del conversor analógico digital. Los valores de la tabla corresponden a la totalidad del tramo registrado.

| Perturbación | MAE IIR | MAE ANN |
|---|---:|---:|
| Entrada de 10,3 a 12,3 V | 13,947 | 0,265 |
| Entrada de 10,3 a 8,3 V | 49,682 | 0,176 |
| Carga de 5 a 10 Ω | 2,881 | 0,076 |
| Carga de 5 a 47 Ω | 11,075 | 0,129 |
| Carga de 5 a 100 Ω | 86,901 | 0,072 |
| Carga de 5 Ω a 1 kΩ | 324,394 | 0,472 |

## Influencia del intervalo utilizado en el cálculo

Al aumentar la tensión de entrada de 10,3 a 12,3 V se obtuvo un error absoluto medio de 13,947 cuentas para el controlador IIR y de 0,265 para la ANN. Sin embargo, al tomar únicamente los últimos cinco segundos del mismo ensayo, los valores obtenidos fueron 0,181 y 0,249 cuentas, respectivamente.

En este caso, al incluir la respuesta inicial se obtiene un menor error para la ANN, mientras que al final del tramo el menor valor corresponde al IIR. Para determinar si la diferencia se debe principalmente a la amplitud del transitorio o al tiempo de recuperación se requiere observar la evolución temporal de la señal. Ambas contribuciones quedan agrupadas al calcular un único promedio.

## Reproducción de la comparación

El archivo [resultados.csv](resultados.csv) conserva el número de muestras, la duración y los dos promedios de cada registro. El [programa de comparación](comparar.py) agrupa los ensayos por perturbación y calcula la diferencia entre los promedios de cada pareja. Se ejecuta desde la raíz con `python3 comparar.py`.

Las mediciones se realizaron en sesiones diferentes y las duraciones de los registros no son idénticas. Los valores corresponden a las condiciones indicadas en la tabla. Se publican los resultados agregados de la evaluación. La [descripción modular de la ANN](https://github.com/Rosnnel/ANN-Modular-Verilog) utiliza coeficientes de prueba para verificar el circuito de manera independiente.

Diseño y desarrollo de Rosnnel Moncada. La [licencia de estudio individual](LICENSE) permite estudiar y modificar el material en privado. La docencia institucional que requiera autorización se ofrece mediante licencia de pago. El uso comercial se acuerda por separado.
