"""PROYECTO ÍCARO | APARTADO 6 | IMPACTO.

Cálculo físico del apartado. Datos en datos.py; gráficas en interfaz.py.
"""
from datos import (ALTURA_INICIAL_MODELO, COEFICIENTE_DESCENSO,
                   COEFICIENTE_EXPONENCIAL, EXPONENTE_DESCENSO,
                   TIEMPO_INICIO_MODELO, INTERVALO_IMPACTO,
                   TOLERANCIA_IMPACTO, MAX_ITER_IMPACTO)
from formulas import my_exp, my_bisection, _real_finito


# ============================================================================
# APARTADO 6 | my_altura
# ============================================================================

def my_altura(t, coeficiente_descenso=COEFICIENTE_DESCENSO):
    """APARTADO 6.
    Entradas: tiempo t > 5 s y coeficiente de descenso (m/s).
    Salida: altura del modelo (m), o None. Usa la exponencial propia."""
    if not _real_finito(t) or t <= TIEMPO_INICIO_MODELO:
        print('ERROR: el modelo de altura es valido para t > 5 s.')
        return None
    if not _real_finito(coeficiente_descenso) or coeficiente_descenso <= 0:
        print('ERROR: coeficiente de descenso positivo requerido.')
        return None
    tiempo = t - TIEMPO_INICIO_MODELO
    exponencial = my_exp(EXPONENTE_DESCENSO * tiempo)
    if exponencial is None:
        return None
    return ALTURA_INICIAL_MODELO - coeficiente_descenso * tiempo - COEFICIENTE_EXPONENCIAL * exponencial


# ============================================================================
# APARTADO 6 | calculate_impact
# ============================================================================

def calculate_impact(a=INTERVALO_IMPACTO[0], b=INTERVALO_IMPACTO[1],
                     tolerance=TOLERANCIA_IMPACTO, max_iter=MAX_ITER_IMPACTO,
                     coeficiente_descenso=COEFICIENTE_DESCENSO):
    """APARTADO 6.
    Entradas: intervalo temporal, tolerancia, máximo de iteraciones
    y coeficiente de descenso. Salida: diccionario de impacto, o None.
    Delega la raíz en my_bisection; conserva unidades y datos de diagnóstico."""
    def altura(t):
        return my_altura(t, coeficiente_descenso)
    resultado = my_bisection(altura, a, b, tolerance, max_iter)
    if resultado is None:
        return None
    tiempo, iteraciones, residuo = resultado
    return {'initial_interval': (a, b), 'initial_height_a': altura(a),
            'initial_height_b': altura(b), 'impact_time': tiempo,
            'iterations': iteraciones, 'residual': residuo,
            'final_height': altura(tiempo), 'tolerance': tolerance}


# ============================================================================
# APARTADO 6 | generate_trajectory_data
# ============================================================================

def generate_trajectory_data(start=5.01, end=30.0, points=200,
                             coeficiente_descenso=COEFICIENTE_DESCENSO):
    """APARTADO 6.
    Entradas: inicio y fin temporal, número de puntos y coeficiente.
    Salida: pareja de listas (tiempos, alturas), o None.
    Prepara datos; no abre una gráfica."""
    if not _real_finito(start) or not _real_finito(end) or start <= 5 or end <= start:
        print('ERROR: intervalo grafico invalido; debe estar en t > 5 s.')
        return None
    if not isinstance(points, int) or isinstance(points, bool) or points < 2:
        print('ERROR: se necesitan al menos dos puntos.')
        return None
    tiempos, alturas = [], []
    paso = (end - start) / (points - 1)
    for i in range(points):
        t = start + i * paso
        h = my_altura(t, coeficiente_descenso)
        if h is None:
            return None
        tiempos.append(t)
        alturas.append(h)
    return tiempos, alturas
