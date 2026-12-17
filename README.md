# Carga y descarga de un condensador en un circuito RC

Proyecto final de Programación de Computadores, Grupo 2.

Este proyecto simula el comportamiento eléctrico y térmico de un circuito Resistencia Condensador (RC) durante los procesos de carga y descarga del condensador, incluye alertas de temperatura en la carcasa de la resistencia y comparación entre diferentes escenarios y materiales.

## Integrantes

- Delgado Espinosa, Julián Emanuel
- García Ortiz, Carol Sofía
- Cendales Correa, Samuel David

## Estructura del repositorio

La estructura de este repositorio está compuesta por estos archivos:

- `Proyecto_rccolab.ipynb`: el notebook principal que realizamos en Google Colab.
- `Simulador_rc.py`: el código completo en Python.
- `README.md`: este archivo.

## ¿Cómo funciona?

La idea es sencilla. Al principio el condensador está vacío, así que todo el voltaje de la fuente cae sobre la resistencia y la corriente es la más alta. A medida que el condensador se carga, su voltaje sube, a la resistencia le llega cada vez menos, y la corriente va bajando hasta casi cero.

Para simularlo usamos el **método de Euler**: en lugar de resolver la ecuación de una sola vez, avanzamos en pasos pequeños de tiempo y, en cada uno, sumamos lo que cambió.

```
valor_nuevo = valor_actual + (qué tan rápido cambia) × dt
```

Las fórmulas que usamos son estas:

| Qué calculamos | Fórmula |
|---|---|
| Capacitancia | C = E_0 · E_r · A / d |
| Constante de tiempo | tau = R · C |
| Cómo cambia el voltaje al cargar | dV/dt = (V_ent − V) / (R · C) |
| Cómo cambia el voltaje al descargar | dV/dt = −V / (R · C) |
| Corriente | I = (V_ent − V) / R |
| Potencia disipada | P = I² · R |
| Cómo se calienta la carcasa | dT/dt = P / (M · c) |

Aquí E_0 = 8.854 × 10⁻¹² F/m es la permitividad del vacío, y el paso de tiempo es `dt = tau / 20`.

Dos datos que ayudan a leer los resultados: cuando pasa un tiempo igual a tau el condensador llega al 63% de su carga, y necesita unas 4.6 veces tau para llegar al 99%.

## ¿Qué hace el programa?

- Nos pide los datos del circuito, con sus unidades, y revisa que sean mayores a 0.
- Simula la carga hasta el 99% del voltaje de la fuente y luego la descarga hasta el 1%.
- Muestra una tabla cada 10 pasos con el tiempo, el voltaje, la corriente, la potencia y la temperatura.
- Nos avisa cuando la carcasa se pone en temperatura **alta** (desde 60 °C) o **crítica** (desde 100 °C).
- Termina con un resumen: capacitancia, constante de tiempo, tiempos al 63% y al 99%, voltaje mínimo, máximo y final, temperatura máxima y cuántos pasos tomó cada etapa.
- Guarda las simulaciones como escenarios y las compara en una tabla.
- Trae pruebas automáticas para comprobar que los cálculos están bien.

## ¿Qué necesitas para usarlo?

Solo Python 3 y un notebook de Jupyter o Google Colab. No usamos ninguna librería externa.

Para ejecutarlo:

1. Abre el notebook.
2. Ejecuta todas las celdas en orden. Cada función está en su propia celda y la celda de abajo la prueba.
3. La última celda llama a `menu()`, que se queda abierto hasta que elijas salir.

Si prefieres usar el archivo de Python, ejecútalo desde la terminal:

```
python Simulador_rc.py
```

## El menú

| Opción | Qué hace |
|---|---|
| 1 | Ingresar los datos del circuito |
| 2 | Simular la carga y la descarga |
| 3 | Guardar la última simulación como escenario |
| 4 | Comparar los escenarios guardados |
| 5 | Ejecutar las pruebas de las funciones |
| 6 | Salir |

Para comparar dos materiales: ingresa los datos con un primer valor de E_r, simula y guarda. Después repite con los mismos datos pero otro E_r, y usa la opción 4. Para comparar hacen falta al menos 2 escenarios guardados.

## Datos que pide el programa

| Dato | Unidad |
|---|---|
| Voltaje de la fuente | V |
| Resistencia | ohm |
| Área de las placas | m² |
| Distancia entre las placas | m |
| Constante dieléctrica E_r | sin unidades (aire = 1, vidrio = 5) |
| Masa de la resistencia | kg |
| Calor específico de la carcasa | J/(kg·°C) |
| Temperatura ambiente | °C |

Todos tienen que ser mayores a 0, menos la temperatura ambiente, que puede ser cualquier valor.

## Cómo está organizado el código

Lo dividimos en funciones pequeñas para que cada una haga una sola cosa:

- **Cálculos del circuito:** `calcular_capacitancia`, `calcular_constante_tiempo`, `calcular_corriente` y `calcular_potencia`.
- **Pasos de la simulación:** `calcular_modelo_del_circuito` y `voltaje_actualizado` para la carga, `calcular_modelo_descarga` y `voltaje_descarga` para la descarga, y `temperatura_carcasa` para el calentamiento.
- **Alertas:** `estado_temperatura` clasifica la temperatura como normal, alta o crítica.
- **Entrada de datos:** `sistema_variables` pide y valida los 8 datos.
- **Simulación:** `simulacion_circuito` junta todo lo anterior, recorre la carga y la descarga, y devuelve los resultados.
- **Salida:** `mostrar_tabla`, `mostrar_resumen` y `comparacion_circuitos`.
- **Pruebas y menú:** `probar` verifica los cálculos con valores conocidos, y `menu` une todo.

La simulación se detiene cuando se cumple su condición (99% en la carga, 1% en la descarga) o, como seguro, a los 200 pasos por etapa, para que nunca se quede en un ciclo infinito. La descarga solo empieza si la carga llegó al 99%.

## Un ejemplo para probarlo

Con valores de laboratorio normales el calentamiento es tan pequeño que casi no se nota, así que para el ejemplo usamos valores grandes:

```
Voltaje de la fuente: 100 V
Resistencia: 100 ohm
Área de las placas: 100 m²
Distancia entre placas: 0.001 m
Masa de la resistencia: 0.000001 kg
Calor específico: 900 J/(kg·°C)
Temperatura ambiente: 25 °C
```

Comparamos aire (E_r = 1) con vidrio (E_r = 5):

| E_r | C (F) | tau (s) | Tiempo al 99% (s) | Pasos carga / descarga | Temp. máxima (°C) | Alerta |
|---|---|---|---|---|---|---|
| 1 | 8.854e-07 | 8.854e-05 | 3.984e-04 | 90 / 90 | 34.99 | No |
| 5 | 4.427e-06 | 4.427e-04 | 1.992e-03 | 90 / 90 | 74.95 | Sí, temperatura alta (paso 95) |

## ¿Qué aprendimos?

Con un E_r mayor el condensador guarda más carga (más capacitancia), así que tarda más en llenarse y en vaciarse. Y como la resistencia disipa ½·C·V² en cada etapa, también se genera más calor: con E_r = 5 la energía y el aumento de temperatura son unas 5 veces mayores que con E_r = 1.

El número de pasos es el mismo en los dos casos porque el paso de tiempo `dt` se ajusta a tau. En ambos, el tiempo al 63% sale casi igual a tau, como dice la teoría.

## Limitaciones

Queremos ser claros con lo que el programa no hace:

- No hay pérdidas de calor, así que la carcasa solo se calienta y nunca se enfría.
- Euler es una aproximación. Con `dt = tau / 20` el error es menor al 1% del voltaje de la fuente.
- La descarga se detiene al 1%, así que el voltaje final queda cerca de ese valor y no exactamente en él.
- En la descarga la corriente aparece negativa, porque va en sentido contrario a la de la carga.
- El voltaje mínimo siempre es 0, porque el condensador empieza descargado.
- Si se escribe una letra donde va un número, el programa se detiene con un error.

## Ideas para mejorarlo

- Agregar enfriamiento hacia el ambiente: dT/dt = (P − h·(T − T_ambiente)) / (M·c).
- Hacer gráficas de V(t), I(t), P(t) y T(t) con matplotlib.
- Comparar el resultado de Euler con la solución exacta, V(t) = V₀·(1 − e^(−t/RC)).
- Evitar que el programa se caiga cuando se escriben letras.

