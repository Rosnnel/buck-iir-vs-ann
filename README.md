# Comparación de dos controladores implementados en FPGA para un convertidor buck

Una de las condiciones que se desea mantener al alimentar un circuito electrónico es que la tensión en sus terminales permanezca próxima al valor requerido, aun cuando cambie la corriente que consume. Si se dispone de una fuente de tensión continua de mayor valor, se puede utilizar un convertidor reductor, conocido como convertidor *buck*, para obtener la tensión de alimentación del circuito.

En este convertidor se modifica la fracción de cada periodo de conmutación durante la cual permanece encendido el interruptor. A esta relación se le denomina ciclo de trabajo. Para establecer el ajuste que se debe realizar, el controlador compara la tensión de salida medida con el valor de referencia. La diferencia entre ambos valores corresponde al error de regulación.

## Comparación de los controladores

Para determinar el ciclo de trabajo se evaluaron dos controladores digitales implementados en un dispositivo de lógica programable (FPGA). En el primero se utiliza un filtro de respuesta infinita al impulso (IIR), en el cual intervienen resultados de cálculos anteriores. En el segundo se utiliza una red neuronal artificial (ANN), cuyas neuronas combinan las entradas mediante sumas de productos y funciones de activación.

Al modificar la tensión de entrada o la resistencia conectada a la salida se produce una variación en la tensión que se desea regular. Durante la recuperación del sistema el error puede ser considerablemente mayor que el que se presenta una vez se estabiliza la salida. Por esta razón, el intervalo sobre el cual se realiza la comparación influye en el resultado obtenido.

Para evitar que los errores positivos se compensen con los negativos se calcula el promedio de sus valores absolutos. Este indicador se denomina error absoluto medio (MAE) y se expresa en cuentas del conversor analógico a digital. En la tabla se presenta el valor obtenido para la totalidad de cada registro en las seis condiciones para las cuales se dispone de mediciones con ambos controladores.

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

Las mediciones se realizaron en sesiones diferentes y las duraciones de los registros no son idénticas. Por ejemplo, en el primer par de ensayos se registraron 20,521 s para el IIR y 22,449 s para la ANN. El archivo contiene los promedios de cada intervalo. Para evaluar un intervalo diferente se requerirían las muestras originales.

La [descripción modular de la ANN](https://github.com/Rosnnel/ANN-Modular-Verilog) utiliza coeficientes de prueba para verificar el circuito de manera independiente.

Diseño y desarrollo de Rosnnel Moncada. La [licencia de estudio individual](LICENSE) permite estudiar y modificar el material en privado. La docencia institucional que requiera autorización se ofrece mediante licencia de pago. El uso comercial se acuerda por separado.
