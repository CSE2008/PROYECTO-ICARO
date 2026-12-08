import numpy as np
import matplotlib.pyplot as plt
from energy import calcular_energia, interpretar_energia
from datos_prueba import (t_tel, x_tel, y_tel, q_tunel, F_drag_tunel,
altitudes_isa, densidades_isa)

def ejecutar_prueba(mostrar_grafica=False):
  # Reconstrucción de los apartados 2, 3 y 4 únicamente para poder probar el 5.
  k_cda = float(np.dot(q_tunel, F_drag_tunel) / np.dot(q_tunel, q_tunel))


  rho_405 = float(np.interp(405.0, altitudes_isa, densidades_isa))
  dt = float(t_tel[1] - t_tel[0])
  vx = np.empty_like(t_tel)
  vy = np.empty_like(t_tel)
  vx[0], vx[-1] = (x_tel[1]-x_tel[0])/dt, (x_tel[-1]-x_tel[-2])/dt
  vy[0], vy[-1] = (y_tel[1]-y_tel[0])/dt, (y_tel[-1]-y_tel[-2])/dt
  vx[1:-1] = (x_tel[2:] - x_tel[:-2])/(2*dt)
  vy[1:-1] = (y_tel[2:] - y_tel[:-2])/(2*dt)
  rapidez = np.sqrt(vx**2 + vy**2)
  potencia, energia_total = calcular_energia(t_tel, rapidez, rho_405, k_cda)
  # Comparación independiente: numpy.trapezoid en NumPy 2.x; trapz en versiones anteriores.
  metodo_numpy = getattr(np, "trapezoid", None)
  if metodo_numpy is None:
     metodo_numpy = np.trapz
  energia_numpy = float(metodo_numpy(potencia, t_tel))
  assert np.isclose(energia_total, energia_numpy, rtol=1e-12)
  assert potencia.shape == t_tel.shape
  assert np.all(potencia >= 0) and energia_total >= 0
  print(f"C_D*A calculado (apartado 2): {k_cda:.14f} m2")
  print(f"Densidad interpolada (apartado 3): {rho_405:.5f} kg/m3")
  print(f"Rapidez inicial / apogeo / final: {rapidez[0]:.3f} / {rapidez[9]:.3f} / {rapidez[-1]:.3f} m/s")
  print(f"Potencia inicial / t=4.5 s / final: {potencia[0]:.2f} / {potencia[9]:.2f} /{potencia[-1]:.2f} W")
  print(interpretar_energia(energia_total, potencia, intervalo=(t_tel[0],t_tel[-1])))
  print(f"Verificación NumPy: {energia_numpy:.5f} J - CORRECTO")

  fig, ax = plt.subplots(figsize=(9, 5.8))

  dibujar_vista_5(ax, t_tel, potencia, energia_total, 405.0)
  fig.tight_layout()
  fig.savefig("grafica_apartado5.png", dpi=180)
  if mostrar_grafica:
     plt.show()
  else:
     plt.close(fig)
  return energia_total
def dibujar_vista_5(ax, t_tel, potencia, energia_total, altura_actual=405.0):
  """Dibujo desacoplado del cálculo; se puede trasladar a interfaz.py."""
  ax.clear()
  kw = np.asarray(potencia)/1000.0
  ax.plot(t_tel, kw, color="#0284c7", lw=2.2, label="Potencia disipada")
  ax.fill_between(t_tel, kw, 0, color="#38bdf8", alpha=0.3,
                    label="Área integral: energía disipada")
  ax.set(title="ÍCARO · Apartado 5 · Disipación aerodinámica",
                    xlabel="Tiempo de vuelo [s]", ylabel="Potencia disipada [kW]")
  ax.grid(True, alpha=.4, ls="--")
  ax.legend(loc="upper right")
  ax.text(.03, .76, f"Energía: {energia_total/1000:.2f} kJ\nρ a {altura_actual:g} m",
          transform=ax.transAxes, fontsize=11,
          bbox=dict(boxstyle="round", facecolor="white", edgecolor="#0284c7"))
if __name__ == "__main__":
    ejecutar_prueba(mostrar_grafica=True)