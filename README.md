# Regulación de un convertidor buck mediante dos controladores digitales

Este estudio experimental compara dos controladores digitales implementados en FPGA para regular la tensión de salida de un convertidor reductor de corriente continua (*buck*). El primero se basa en un filtro de respuesta infinita al impulso (IIR) y el segundo en una red neuronal artificial (ANN).

Para evaluar el comportamiento de los controladores se introdujeron variaciones en la tensión de entrada y en la resistencia de carga. En ambos casos se midió la diferencia entre la referencia y la tensión de salida durante el intervalo registrado y durante los últimos cinco segundos de ese mismo intervalo.

## Error de regulación

El controlador modifica el ciclo de trabajo de la señal que gobierna el interruptor del convertidor, es decir, la fracción de cada periodo durante la cual se mantiene encendido. Al cambiar la tensión de entrada o la carga, el tiempo que tarda en ajustarse el ciclo de trabajo y la magnitud de la variación de la salida inciden en el error que se registra durante el ensayo.

Para cuantificar este error se promediaron los valores absolutos de las diferencias entre la referencia y las muestras de la salida. De esta manera, una desviación por encima de la referencia y otra de igual magnitud por debajo de ella contribuyen en igual medida al promedio. La tabla presenta el error absoluto medio (MAE), expresado en cuentas del conversor analógico a digital, para la totalidad de cada registro.

| Perturbación | MAE IIR | MAE ANN |
|---|---:|---:|
| Entrada de 10,3 a 12,3 V | 13,947 | 0,265 |
| Entrada de 10,3 a 8,3 V | 49,682 | 0,176 |
| Carga de 5 a 10 Ω | 2,881 | 0,076 |
| Carga de 5 a 47 Ω | 11,075 | 0,129 |
| Carga de 5 a 100 Ω | 86,901 | 0,072 |
| Carga de 5 Ω a 1 kΩ | 324,394 | 0,472 |

## Influencia del intervalo de medida

Al aumentar la tensión de entrada de 10,3 a 12,3 V se obtuvo un error de 13,947 cuentas para el IIR y de 0,265 cuentas para la ANN. Al tomar únicamente los últimos cinco segundos se obtuvieron 0,181 y 0,249 cuentas, respectivamente. Así, en este ensayo el menor error durante el registro completo corresponde a la ANN y al finalizar el registro corresponde al IIR.

El cálculo sobre la totalidad del intervalo incluye la respuesta inicial del convertidor. Para establecer cuánto contribuyeron la amplitud de la desviación y el tiempo de recuperación a la diferencia observada se requiere examinar la evolución temporal de la señal.

## Consulta de los resultados

En [resultados.csv](resultados.csv) se conservan el número de muestras, la duración y los dos promedios de cada ensayo. Las mediciones se realizaron en sesiones diferentes. En la primera pareja de ensayos, por ejemplo, los registros tienen una duración de 20,521 s para el IIR y de 22,449 s para la ANN.

Al ejecutar `python3 comparar.py` desde la raíz del repositorio, el [programa de comparación](comparar.py) agrupa los registros por perturbación e indica la diferencia entre los dos controladores para cada intervalo. Los datos publicados corresponden a los promedios de las seis parejas de ensayos. Para calcular el error sobre un intervalo diferente se requieren las muestras originales.

La [arquitectura modular de la red neuronal](https://github.com/Rosnnel/ANN-Modular-Verilog) se puede estudiar por separado mediante los coeficientes de prueba utilizados para verificar su funcionamiento en simulación.

Diseño y desarrollo de Rosnnel Moncada. La [licencia de estudio individual](LICENSE) permite estudiar y modificar el material en privado. La docencia institucional que requiera autorización se ofrece mediante licencia de pago. El uso comercial se acuerda por separado.
