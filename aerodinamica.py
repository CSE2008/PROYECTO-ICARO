"""PROYECTO ÍCARO | APARTADO 2 | AERODINAMICA.

Cálculo físico del apartado. Datos en datos.py; gráficas en interfaz.py.
"""
import numpy as np
from formulas import my_dot


# ============================================================================
# APARTADO 2 | ajustar_resistencia
# ============================================================================

def ajustar_resistencia(q_tunel, F_drag_tunel):
    """APARTADO 2.
    Entradas: presiones q (Pa) y resistencias F (N).
    Salida: K = (q·F)/(q·q), en m², o None. Ajuste por el origen."""
    q = np.array(q_tunel, dtype=float, copy=True)
    if q.ndim != 1:
        print("ERROR: dimensiones incorrectas.")
        return None
    F = np.array(F_drag_tunel, dtype=float, copy=True)
    if F.ndim != 1:
        print("ERROR: dimensiones incorrectas.")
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
    if np.ndim(q) == 0:
        return k * q
    q = np.array(q, dtype=float, copy=True)
    if q.ndim != 1:
        print("ERROR: dimensiones incorrectas.")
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
    q = np.array(q_tunel, dtype=float, copy=True)
    if q.ndim != 1:
        print("ERROR: dimensiones incorrectas.")
        return None
    F = np.array(F_drag_tunel, dtype=float, copy=True)
    if F.ndim != 1:
        print("ERROR: dimensiones incorrectas.")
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
