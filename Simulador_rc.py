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
