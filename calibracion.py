"""PROYECTO ÍCARO | APARTADO 1 | CALIBRACION.

Cálculo físico del apartado. Datos en datos.py; gráficas en interfaz.py.
"""
from formulas import gauss_elimination_scaled


# ============================================================================
# APARTADO 1 | calcular_aceleracion
# ============================================================================

def calcular_aceleracion(matriz, voltajes):
    """APARTADO 1.
    Entradas: matriz de calibración y voltajes medidos.
    Salida: vector [ax, ay, az] en m/s², o None. Usa Gauss de formulas.py."""
    aceleracion = gauss_elimination_scaled(matriz,voltajes)
    return aceleracion
