"""PROYECTO ÍCARO | APARTADO 5 | ENERGÍA DISIPADA POR LA ATMÓSFERA."""
import numpy as np
from formulas import my_trapezoid


# ============================================================================
# APARTADO 5 | Potencia y energía mediante trapecios
# ============================================================================

def calcular_energia(t_tel, rapidez, densidad, coeficiente_area):
    """Recibe t (s), rapidez (m/s), rho (kg/m³) y K=C_D*A (m²).

    Devuelve (potencia en W, energía disipada en J), o None.
    Integra sobre el intervalo de telemetría recibido, 0 a 8 s en el guion.
    La energía disipada es positiva; el trabajo del rozamiento es su opuesto.
    """
    t = np.array(t_tel, dtype=float, copy=True)
    if t.ndim != 1:
        print("ERROR: dimensiones incorrectas.")
        return None
    v = np.array(rapidez, dtype=float, copy=True)
    if v.ndim != 1:
        print("ERROR: dimensiones incorrectas.")
        return None
    if len(t) < 2 or len(t) != len(v):
        print('ERROR: se requieren al menos dos tiempos y rapideces compatibles.')
        return None
    if densidad < 0 or coeficiente_area < 0:
        print('ERROR: densidad y coeficiente no pueden ser negativos.')
        return None
    potencia = np.zeros(len(t))
    for i in range(len(t)):
        if t[i] < 0 or v[i] < 0:
            print('ERROR: tiempos y rapideces no pueden ser negativos.')
            return None
        potencia[i] = 0.5 * coeficiente_area * densidad * v[i] ** 3
    energia_total = my_trapezoid(potencia, t)
    if energia_total is None:
        return None
    return potencia, energia_total


def interpretar_energia(energia_total, potencia, altura_ref=405.0, intervalo=None):
    """APARTADO 5: devuelve una interpretación con unidades, o None.

    Entradas: energía (J), vector de potencias (W), altura (m) e intervalo (s).
    """
    p = np.array(potencia, dtype=float, copy=True)
    if p.ndim != 1:
        print("ERROR: dimensiones incorrectas.")
        return None
    if len(p) == 0:
        print('ERROR: se necesita un vector de potencias no vacio.')
        return None
    if energia_total < 0:
        print('ERROR: energia o altura de referencia incorrectas.')
        return None
    maxima = 0.0
    for valor in p:
        if valor < 0:
            print('ERROR: potencia disipada negativa.')
            return None
        if valor > maxima:
            maxima = valor
    tramo = 'intervalo registrado'
    if intervalo is not None:
        extremos = np.array(intervalo, dtype=float, copy=True)
        if extremos.ndim != 1:
            print("ERROR: dimensiones incorrectas.")
            return None
        if len(extremos) != 2 or extremos[0] < 0 or extremos[1] <= extremos[0]:
            print('ERROR: intervalo de interpretacion incorrecto.')
            return None
        tramo = f'{extremos[0]:g}–{extremos[1]:g} s'
    return (f'Energia disipada ({tramo}): {energia_total:.2f} J ({energia_total/1000:.2f} kJ)\n'
            f'Potencia maxima: {maxima/1000:.2f} kW | Densidad evaluada a {altura_ref:g} m\n'
            'La resistencia extrae energia mecanica: su trabajo es negativo.')
