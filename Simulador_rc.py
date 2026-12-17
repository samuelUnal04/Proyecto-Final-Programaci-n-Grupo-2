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
