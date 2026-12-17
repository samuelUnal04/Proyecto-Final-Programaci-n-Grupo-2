# Proyecto-Final-Programacion-Grupo-2-Circuito-RC

Este proyecto simula el comportamiento eléctrico y térmico de un circuito Resistencia Condensador (RC) durante los procesos de carga y descarga del condensador, incluye alertas de temperatura en la carcasa de la resistencia y comparación entre diferentes escenarios y materiales.

#Integrantes
Delgado Espinosa, Julián Emanuel
García Ortiz, Carol Sofía
Cendales Correa, Samuel David

La estructura de este repositorio está compuesto de ambos archivos:
* Proyecto_rccolab.ipynb - este es el notebook principal que realizamos en Google Colab
* Simulador_rc.py - este es el código completo en python

Funcionalidades del proyecto

El programa cuenta con un menú compuesto de 6 opciones:

1. Ingresar parámetros: Solicita y valida los 8 datos físicos del circuito (voltaje de la fuente, resistencia, área y distancia entre placas, constante dieléctrica E_r, masa, calor específico y temperatura ambiente).
2. Simular carga y descarga: Calcula la capacitancia C, la constante de tiempo tau = R * C y simula paso a paso (dt = \tau / 20) la carga hasta el 99% y la descarga hasta el 1% usando el método de Euler. Registra alertas térmicas cuando la temperatura cruza los 60 °C o 100 °C.
3. Guardar la última simulación: Almacena los resultados del escenario actual en memoria.
4. Comparar escenarios: Muestra una tabla comparativa con los diferentes escenarios guardados.
5. Ejecutar pruebas: Verifica las fórmulas físicas principales con valores conocidos e imprime OK o ERROR.
6. Salir: Finaliza el programa.

Se declara el uso de la inteligencia artifical en la función de probar() ya que fue necesario obtener con ella los valores normales de funcionamiento de un circuito de esta categoría.
