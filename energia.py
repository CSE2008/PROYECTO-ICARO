"""PROYECTO ÍCARO | APARTADO 5 | ENERGÍA DISIPADA POR LA ATMÓSFERA."""
import numpy as np
from formulas import _array_numerico, _real_finito, my_trapezoid


# ============================================================================
# APARTADO 5 | Potencia y energía mediante trapecios
# ============================================================================

def calcular_energia(t_tel, rapidez, densidad, coeficiente_area):
    """Recibe t (s), rapidez (m/s), rho (kg/m³) y K=C_D*A (m²).

    Devuelve (potencia en W, energía disipada en J), o None.
    Integra sobre el intervalo de telemetría recibido, 0 a 8 s en el guion.
    La energía disipada es positiva; el trabajo del rozamiento es su opuesto.
    """
    t = _array_numerico(t_tel, 1)
    v = _array_numerico(rapidez, 1)
    if t is None or v is None:
        return None
    if len(t) < 2 or len(t) != len(v):
        print('ERROR: se requieren al menos dos tiempos y rapideces compatibles.')
        return None
    if not _real_finito(densidad) or not _real_finito(coeficiente_area):
        print('ERROR: densidad y coeficiente deben ser reales finitos.')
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
        if not _real_finito(potencia[i]):
            print('ERROR: desbordamiento al calcular la potencia.')
            return None
    energia_total = my_trapezoid(potencia, t)
    if energia_total is None:
        return None
    return potencia, energia_total


def interpretar_energia(energia_total, potencia, altura_ref=405.0, intervalo=None):
    """APARTADO 5: devuelve una interpretación con unidades, o None.

    Entradas: energía (J), vector de potencias (W), altura (m) e intervalo (s).
    """
    p = _array_numerico(potencia, 1)
    if p is None or len(p) == 0:
        print('ERROR: se necesita un vector de potencias no vacio.')
        return None
    if not _real_finito(energia_total) or energia_total < 0 or not _real_finito(altura_ref):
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
        extremos = _array_numerico(intervalo, 1)
        if extremos is None or len(extremos) != 2 or extremos[0] < 0 or extremos[1] <= extremos[0]:
            print('ERROR: intervalo de interpretacion incorrecto.')
            return None
        tramo = f'{extremos[0]:g}–{extremos[1]:g} s'
    return (f'Energia disipada ({tramo}): {energia_total:.2f} J ({energia_total/1000:.2f} kJ)\n'
            f'Potencia maxima: {maxima/1000:.2f} kW | Densidad evaluada a {altura_ref:g} m\n'
            'La resistencia extrae energia mecanica: su trabajo es negativo.')
