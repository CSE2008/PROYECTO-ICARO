"""PROYECTO ÍCARO | APARTADO 2 | AERODINAMICA.

Cálculo físico del apartado. Datos en datos.py; gráficas en interfaz.py.
"""
import numpy as np
from formulas import my_dot, _array_numerico, _real_finito


# ============================================================================
# APARTADO 2 | ajustar_resistencia
# ============================================================================

def ajustar_resistencia(q_tunel, F_drag_tunel):
    """APARTADO 2.
    Entradas: presiones q (Pa) y resistencias F (N).
    Salida: K = (q·F)/(q·q), en m², o None. Ajuste por el origen."""
    q = _array_numerico(q_tunel, 1)
    F = _array_numerico(F_drag_tunel, 1)
    if q is None or F is None:
        return None
    if len(q) == 0 or len(q) != len(F):
        print('ERROR: vectores compatibles y no vacios requeridos.')
        return None
    numerador = my_dot(q, F)
    denominador = my_dot(q, q)
    if denominador == 0:
        print('ERROR: no se puede ajustar con todas las presiones nulas.')
        return None
    return numerador / denominador


# ============================================================================
# APARTADO 2 | evaluar_modelo_resistencia
# ============================================================================

def evaluar_modelo_resistencia(q, k):
    """APARTADO 2.
    Entradas: presión escalar o vector q, y coeficiente k.
    Salida: F = k*q, escalar o vector según la entrada, o None."""
    if not _real_finito(k):
        print('ERROR: coeficiente no valido.')
        return None
    if _real_finito(q):
        return k * q
    q = _array_numerico(q, 1)
    if q is None:
        return None
    fuerzas = np.zeros(len(q))
    for i in range(len(q)):
        fuerzas[i] = k * q[i]
    return fuerzas


# ============================================================================
# APARTADO 2 | comprobar_ajuste
# ============================================================================

def comprobar_ajuste(q_tunel, F_drag_tunel, k):
    """APARTADO 2.
    Entradas: datos q, F y coeficiente k.
    Salida: diccionario con predicción, residuos, ortogonalidad y RMSE; o None."""
    q = _array_numerico(q_tunel, 1)
    F = _array_numerico(F_drag_tunel, 1)
    if q is None or F is None:
        return None
    if len(q) == 0 or len(q) != len(F):
        print('ERROR: vectores compatibles y no vacios requeridos.')
        return None
    F_ajust = evaluar_modelo_resistencia(q, k)
    if F_ajust is None:
        return None
    residuos = np.zeros(len(q))
    for i in range(len(q)):
        residuos[i] = F[i] - F_ajust[i]
    return {'F_ajust': F_ajust, 'residuos': residuos,
            'ortogonalidad': my_dot(q, residuos),
            'rmse': (my_dot(residuos, residuos) / len(q)) ** 0.5}
