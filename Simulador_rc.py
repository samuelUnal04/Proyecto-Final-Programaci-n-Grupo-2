#constante para la capacitancia en quimica
E_0 = 8.854e-12
def calcular_potencia(V_de_fuente, R): #esta funcion recibe el voltaje y la resistencia iniciales y realiza el cálculo para obtener la potencia actual
  P = (V_de_fuente**2)/R
  return P
