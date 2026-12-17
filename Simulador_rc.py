#constante para la capacitancia en quimica
E_0 = 8.854e-12
def calcular_potencia(V_de_fuente, R): #esta funcion recibe el voltaje y la resistencia iniciales y realiza el cálculo para obtener la potencia actual
  P = (V_de_fuente**2)/R
  return P
# Prueba calcular_potencia
resultado = calcular_potencia(10, 100)
print("Potencia obtenida:", resultado)


#para esta función usamos la fórmula que está en el punto 1 del documento pero sin pérdidas de calor
def temperatura_carcasa(T_actual, P, M, c, dt): # esta función  recibe la temperatura actual de la carcasa, la potencia disipada de la funcion anterior, la masa de la resistencia en kg, el calor específico de la carcasa y el cambio del tiempo
   dT_dt = P/(M*c)
   T_actual = T_actual + dT_dt*dt
   return T_actual

# Prueba temperatura_carcasa
resultado = temperatura_carcasa(20, 10, 2, 5, 1)
print("Temperatura obtenida:", resultado, "°C -- Esperada: 21.0 °C")

def calcular_corriente(V_de_fuente, V_actual,  R): #esta funcion recibe el voltaje de entrada y su resistencia, pero como el circuito se va cargando por el condensador, entonces necesitamos saber el voltaje verdadero para poder calcular la corriente en ese punto
  dV = (V_de_fuente - V_actual)
  I = dV/R
  return I

# Prueba calcular_corriente
resultado = calcular_corriente(10, 2, 4)
print("Corriente obtenida:", resultado, "A -- Esperada: 2.0 A")

def estado_temperatura(temperatura): #esta función recibe la temperatura de la carcasa y devuelve una alerta en caso que la temperatura sea alta o muy alta
    if temperatura >= 100:
        return "Alerta: temperatura crítica"
    elif temperatura >= 60:
        return "Alerta: temperatura alta"
    else:
        return "Temperatura normal"

# Prueba estado_temperatura
print("25 °C  ", estado_temperatura(25), "-- Esperado: Temperatura normal")
print("65 °C  ", estado_temperatura(65), "-- Esperado: Alerta: temperatura alta")
print("105 °C ", estado_temperatura(105), "-- Esperado: Alerta: temperatura crítica")

def calcular_modelo_del_circuito(V_de_fuente, V_actual, R, C): #esta funcion recibe ambos voltajes, la resistencia y la capacitancia que se calcula en la parte de química y regresa la velocidad o la razón de cambio del voltaje en el tiempo
  voltaje_real = V_de_fuente - V_actual
  dV_dt = voltaje_real/(R*C)
  return dV_dt


# Prueba calcular_modelo_del_circuito
resultado = calcular_modelo_del_circuito(10, 0, 100, 0.01)
print("dV/dt carga obtenido:", resultado, "V/s -- Esperado: 10.0 V/s")

def voltaje_actualizado(V_de_fuente, V_actual, R, C, dt): #esta función recibe ambos voltajes, la resistencia, la capacitancia y la razón de cambio del tiempo, pues en la función anterior se obtiene la razón de cambio del voltaje, en esta función se obtiene el valor de ese nuevo voltaje
  dV_dt = calcular_modelo_del_circuito(V_de_fuente, V_actual, R, C)
  V_nuevo = V_actual + dV_dt*dt
  return V_nuevo


# Prueba voltaje_actualizado
resultado = voltaje_actualizado(10, 0, 100, 0.01, 0.1)
print("Voltaje carga obtenido:", resultado, "V -- Esperado: 1.0 V")

def calcular_modelo_descarga(V_actual, R, C):
  dV_dt = -V_actual/(R*C)
  return dV_dt


# Prueba calcular_modelo_descarga
resultado = calcular_modelo_descarga(10, 100, 0.01)
print("dV/dt descarga obtenido:", resultado, "V/s -- Esperado: -10.0 V/s")

def voltaje_descarga(V_actual, R, C, dt):
  dV_dt = calcular_modelo_descarga(V_actual, R, C)
  V_nuevo = V_actual + dV_dt*dt
  return V_nuevo


# Prueba voltaje_descarga
resultado = voltaje_descarga(10, 100, 0.01, 0.1)
print("Voltaje descarga obtenido:", resultado, "V -- Esperado: 9.0 V")

def calcular_capacitancia(E_r, A, d): # esta función recibe dos constantes, E_0 es fija y E_r depende de del material que se elija, tambien recibe el área de las placas de los materiales y la separación entre esas placas
  constante = E_0 * E_r
  capacitancia = (constante * A) / d
  return capacitancia


# Prueba calcular_capacitancia
resultado = calcular_capacitancia(2, 1, 0.01)
esperado = 1.7708e-9
print("Capacitancia obtenida:", resultado, "F -- Esperada:", esperado, "F")

def calcular_constante_tiempo(R, E_r, A, d): #esta función recibe la resistencia, E_r y el área y la distancia, calcula la capacitancia usando la función anterior y realiza la multiplicación para devolver la constante
  C = calcular_capacitancia(E_r, A, d)
  T = R*C
  return T

# Prueba calcular_constante_tiempo
resultado = calcular_constante_tiempo(1000, 2, 1, 0.01)
esperado = 1.7708e-6
print("Constante de tiempo obtenida:", resultado, "s -- Esperada:", esperado, "s")

def sistema_variables():
  V_de_fuente = 0
  while V_de_fuente <= 0:
    V_de_fuente = float(input("Ingresa el voltaje inicial en voltios: "))
    if V_de_fuente <= 0:
      print("El voltaje debe ser mayor a 0, vuelve a intentar: ")

  R = 0
  while R <= 0:
    R = float(input("Ingresa la resistencia en ohms: "))
    if R <= 0:
      print("La resistencia debe ser mayor a 0, vuelve a intentar: ")

  A = 0
  while A <= 0:
    A = float(input("Ingresa el area de las placas de tus materiales en metros cuadrados: "))
    if A <= 0:
      print("El area debe ser mayor a 0, vuelve a intentar: ")

  d = 0
  while d <= 0:
    d = float(input("Ingresa la distancia entre las placas de tus materiales en metros: "))
    if d <= 0:
      print("La distancia debe ser mayor a 0, vuelve a intentar: ")

  E_r = 0
  while E_r <= 0:
    E_r = float(input("Ingresa la constante de la resistencia de tu material: "))
    if E_r <= 0:
      print("La constante debe ser mayor a 0, vuelve a intentar: ")

  M = 0
  while M <= 0:
    M = float(input("Ingresa la masa de la resistencia en kilogramos: "))
    if M <= 0:
      print("La masa debe ser mayor a 0, vuelve a intentar: ")

  c = 0
  while c <= 0:
    c = float(input("Ingresa el calor de tu material: "))
    if c <= 0:
      print("El calor debe ser mayor a 0, vuelve a intentar: ")

  T_actual = float(input("Ingresa la temperatura ambiente en grados centigrados:"))

  print("Se guardaron tus datos")

  return V_de_fuente, R, A, d, E_r, M, c, T_actual

def mostrar_tabla(historial, intervalo): #esta funció recibe todo el historial de la simulación y también cada cuandos pasos mostrar una fila nueva de la tabla
    print("Paso | Tiempo (s) | Etapa | Voltaje (V) | Corriente (A) | Potencia (W) | Temperatura (°C)")
    for i in range(0, len(historial), intervalo):
        fila = historial[i]
        print(fila[0], "|", fila[1], "|", fila[2], "|", fila[3], "|", fila[4], "|", fila[5], "|", fila[6])
    if (len(historial) - 1) % intervalo != 0:
        fila = historial[len(historial) - 1]
        print(fila[0], "|", fila[1], "|", fila[2], "|", fila[3], "|", fila[4], "|", fila[5], "|", fila[6])

def mostrar_resumen(resultado): #esta función recibe los datos guardados de la simulación e imprime los datos con sus respectivas medidas
    print("Capacitancia: ", resultado[1])
    print("Constante de tiempo: ", resultado[2])
    if resultado[3] == -1:
        print("No se alcanzó el 63 % durante la carga.")
    else:
        print("Tiempo para llegar al 63 % (s): ", resultado[3])
    if resultado[4] == -1:
        print("No se alcanzó el 99 % durante la carga")
    else:
        print("Tiempo para llegar al 99 % (s): ", resultado[4])
    if resultado[5] == -1:
        print("La descarga no llegó al 1 % antes del límite de pasos")
    else:
        print("Duración de la descarga hasta el 1 %: ", resultado[5])
        print("Voltaje mínimo en el recorrido: ", resultado[6])
        print("Voltaje máximo en el recorrido: ", resultado[7])
        print("Voltaje final: ", resultado[8])
        print("Temperatura máxima: ", resultado[9])
        print("Pasos de carga: ", resultado[11])
        print("Pasos de descarga: ", resultado[12])
        print("Estado térmico máximo: ", estado_temperatura(resultado[9]))
def simulacion_circuito(V_de_fuente, R, A, d, E_r, M, c, T_actual): #esta función recibe los 8 parámetros principales del circuito y devuelve una lista con los resultados calculados, los tiempos de carga y el historial de carga y descarga
    datos = [V_de_fuente, R, A, d, E_r, M, c, T_actual]
    V_fuente = datos[0]
    R = datos[1]
    A = datos[2]
    d = datos[3]
    E_r = datos[4]
    masa = datos[5]
    calor = datos[6]
    temperatura = datos[7]
    C = calcular_capacitancia(E_r, A, d)
    tau = calcular_constante_tiempo(R, E_r, A, d)
    dt = tau / 20 #se divide entre 20 porque un capacitor se llena en 5 tau, esto genera una igualdad de proporción
    limite_pasos = 200
    V_actual = 0
    tiempo = 0
    paso_total = 0
    paso_carga = 0
    paso_descarga = 0
    tiempo_63 = -1 #se usa -1 como bandera para saber si el circuito ya alcanzó el porcentaje requerido
    tiempo_99 = -1#se usa -1 como bandera para saber si el circuito ya alcanzó el porcentaje requerido
    tiempo_descarga = -1
    voltaje_minimo = V_actual
    voltaje_maximo = V_actual
    temperatura_maxima = temperatura
    historial = []
    estado_anterior = estado_temperatura(temperatura)
    if estado_anterior != "Temperatura normal":
        print(estado_anterior, "en el paso", paso_total, "con", temperatura, "°C")
    corriente = calcular_corriente(V_fuente, V_actual, R)
    potencia = calcular_potencia(corriente * R, R)
    historial.append([paso_total, tiempo, "Carga", V_actual, corriente, potencia, temperatura])

    while V_actual < 0.99 * V_fuente and paso_carga < limite_pasos:
        corriente = calcular_corriente(V_fuente, V_actual, R)
        potencia = calcular_potencia(corriente * R, R)
        V_actual = voltaje_actualizado(V_fuente, V_actual, R, C, dt)
        temperatura = temperatura_carcasa(temperatura, potencia, masa, calor, dt)
        tiempo = tiempo + dt
        paso_total = paso_total + 1
        paso_carga = paso_carga + 1
        estado_actual = estado_temperatura(temperatura)
        if estado_actual != estado_anterior:
            print ("Se presentó ", estado_anterior, "en el paso ", paso_total, " con una temperatura de ", temperatura, " °C ")
            estado_anterior = estado_actual
        if V_actual >= 0.63 * V_fuente and tiempo_63 == -1:
            tiempo_63 = tiempo
        if V_actual >= 0.99 * V_fuente and tiempo_99 == -1:
            tiempo_99 = tiempo
        if V_actual > voltaje_maximo:
            voltaje_maximo = V_actual
        if temperatura > temperatura_maxima:
            temperatura_maxima = temperatura
        corriente = calcular_corriente(V_fuente, V_actual, R)
        potencia = calcular_potencia(corriente * R, R)
        historial.append([paso_total, tiempo, "Carga", V_actual, corriente, potencia, temperatura])

    inicio_descarga = tiempo
    if tiempo_99 != -1:
        while V_actual > 0.01 * V_fuente and paso_descarga < limite_pasos:
            corriente = calcular_corriente(0, V_actual, R)
            potencia = calcular_potencia(corriente * R, R)
            V_actual = voltaje_descarga(V_actual, R, C, dt)
            temperatura = temperatura_carcasa(temperatura, potencia, masa, calor, dt)
            tiempo = tiempo + dt
            paso_total = paso_total + 1
            paso_descarga = paso_descarga + 1
            estado_actual = estado_temperatura(temperatura)
            if estado_actual != estado_anterior:
                print(estado_actual, "en el paso", paso_total, "con", temperatura, "°C")
                estado_anterior = estado_actual
            if V_actual < voltaje_minimo:
                voltaje_minimo = V_actual
            if temperatura > temperatura_maxima:
                temperatura_maxima = temperatura
            corriente = calcular_corriente(0, V_actual, R)
            potencia = calcular_potencia(corriente * R, R)
            historial.append([paso_total, tiempo, "Descarga", V_actual, corriente, potencia, temperatura])
        if V_actual <= 0.01 * V_fuente:
            tiempo_descarga = tiempo - inicio_descarga
    else:
        print("No se inició la descarga porque la carga no llegó al 99 %.")

    resultado = [datos, C, tau, tiempo_63, tiempo_99, tiempo_descarga, voltaje_minimo, voltaje_maximo, V_actual, temperatura_maxima, historial, paso_carga, paso_descarga]
    mostrar_tabla(historial, 10)
    mostrar_resumen(resultado)
    return resultado

def comparacion_circuitos(resultados): #esta función muestra los datos de cada simulación para poder compararlos
  if len(resultados) == 0:
    print("No hay resultados para comparar")
  else:
    print("E_r -- Calor -- Constante -- Tiempo de carga a 63% -- Tiempo de carga a 99% -- Tiempo total -- Voltaje final -- Temperatura máxima")
    i = 1
    for j in resultados:
      E_r = round(j[0][4], 2)
      C = round(j[1], 2)
      T = round(j[2], 2)
      t_63 = round(j[3], 2)
      t_99 = round(j[4], 2)
      t = round(j[5], 2)
      V_fin = round(j[6], 2)
      T_max = round(j[7], 2)
      print(i, "--", j[0], "--", j[1], "--", j[2], "--", j[3], "--", j[4], "--", j[5], "--", j[6], "--", j[7])
      i += 1

def probar(): #esta función se encarga de probar valores suministrados por la ia y imprime ok o error para verificar que las fórmulas estén bien
    diferencia = calcular_capacitancia(2, 1, 0.01) - 1.7708e-9
    if -1e-18 < diferencia < 1e-18:
        print("OK: capacitancia")
    else:
        print("ERROR: capacitancia")
    diferencia = calcular_constante_tiempo(1000, 2, 1, 0.01) - 1.7708e-6
    if -1e-15 < diferencia < 1e-15:
        print("OK: constante de tiempo")
    else:
        print("ERROR: constante de tiempo")
    if calcular_corriente(10, 0, 1000) == 0.01:
        print("OK: corriente inicial")
    else:
        print("ERROR: corriente inicial")
    if calcular_potencia(10, 1000) == 0.1:
        print("OK: potencia")
    else:
        print("ERROR: potencia")
    if voltaje_actualizado(10, 0, 1000, 0.001, 0.05) == 0.5:
        print("OK: paso de carga")
    else:
        print("ERROR: paso de carga")
    if voltaje_descarga(10, 1000, 0.001, 0.05) == 9.5:
        print("OK: paso de descarga")
    else:
        print("ERROR: paso de descarga")
    if temperatura_carcasa(20, 10, 2, 5, 1) == 21:
        print("OK: temperatura")
    else:
        print("ERROR: temperatura")

def menu(): #esta función muestra el menú principal con todas las opciones
    datos = []
    escenarios = []
    resultado_actual = []
    while True:
        print("1. Ingresar parámetros")
        print("2. Simular carga y descarga")
        print("3. Guardar la última simulación")
        print("4. Comparar escenarios")
        print("5. Ejecutar pruebas")
        print("6. Salir")
        opcion = input("Elige una opción: ")
        if opcion == "1":
            datos = sistema_variables()
            resultado_actual = []
        elif opcion == "2":
            if len(datos) == 0:
                print("Primero ingresa los parámetros en la opción 1")
            else:
                resultado_actual = simulacion_circuito(datos[0], datos[1], datos[2], datos[3], datos[4], datos[5], datos[6], datos[7])
        elif opcion == "3":
            if len(resultado_actual) == 0:
                print("Primero ejecuta una simulación en la opción 2")
            else:
                escenarios.append(resultado_actual)
                print("Escenario", len(escenarios), "guardado en memoria")
        elif opcion == "4":
            comparacion_circuitos(escenarios)
        elif opcion == "5":
            probar()
        elif opcion == "6":
            print("Fin del programa")
            return
        else:
            print("Opción no válida")


menu()
