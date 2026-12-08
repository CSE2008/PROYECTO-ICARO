import my_numpy as np

def calcular_energia(t_tel, rapidez, densidad, coeficiente_area):
  t = np.asarray(t_tel, dtype=float)
  v = np.asarray(rapidez, dtype=float)
  if t.ndim != 1 or v.ndim != 1:
    raise ValueError("t_tel y rapidez deben ser vectores unidimensionales.")
  if t.shape != v.shape or t.size < 2:
    raise ValueError("t_tel y rapidez deben tener la misma longitud (al menos 2 muestras).")
  if not np.all(np.isfinite(t)) or not np.all(np.isfinite(v)):
    raise ValueError("Los tiempos y velocidades deben ser finitos.")
  if np.any(t < 0) or np.any(v < 0):
    raise ValueError("Los tiempos y las rapideces no pueden ser negativos.")
  rho = float(densidad)
  k = float(coeficiente_area)
  if not np.isfinite(rho) or not np.isfinite(k) or rho < 0 or k < 0:
    raise ValueError("La densidad y C_D*A deben ser finitos y no negativos.")
  dt = np.diff(t)
  if np.any(dt <= 0):
    raise ValueError("Los tiempos deben estar ordenados estrictamente de menor a mayor.")
  # Potencia disipada (no el trabajo con signo de la fuerza sobre la sonda).
  potencia = 0.5 * k * rho * v**3
  if not np.all(np.isfinite(potencia)):
    raise ValueError("Desbordamiento numérico al calcular la potencia.")
  # Regla compuesta de los trapecios, sin bucles explícitos.
  energia_tramos = (potencia[:-1] + potencia[1:]) * dt / 2.0
  energia_total = float(np.sum(energia_tramos))
  return potencia, energia_total

def interpretar_energia(energia_total, potencia, altura_ref=405.0, intervalo=None):
  """Frase física e indicadores para consola o interfaz."""
  p = np.asarray(potencia, dtype=float)
  tramo = f"{intervalo[0]:g}–{intervalo[1]:g} s" if intervalo is not None else "intervalo registrado"
  return (f"Energía disipada ({tramo}): {energia_total:,.2f} J "
          f"({energia_total/1000:.2f} kJ)\n"
          f"Potencia máxima: {np.max(p)/1000:.2f} kW "
          f"(densidad evaluada a {altura_ref:g} m).\n"
          "La resistencia extrae energía mecánica de la sonda: "
          "su trabajo sobre ella es negativo, -W_drag.")

if __name__ == "__main__":
  from prueba_energia import ejecutar_prueba
  ejecutar_prueba(mostrar_grafica=True)