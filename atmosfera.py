"""PROYECTO ÍCARO | APARTADO 3 | ATMOSFERA.

Cálculo físico del apartado. Datos en datos.py; gráficas en interfaz.py.
"""
import numpy as np
from formulas import my_dot_imperative, Lagrange_polynomials


# ============================================================================
# APARTADO 3 | interpolar_densidad
# ============================================================================

def interpolar_densidad(altitudes, densidades, altura):
    """APARTADO 3.
    Entradas: altitudes crecientes (m), densidades (kg/m³) y altura (m).
    Salida: densidad interpolada localmente, o None.
    Usa dos bases de Lagrange y el producto escalar compartido."""
    if isinstance(altura, (bool, np.bool_)) or not isinstance(altura, (int, float, np.integer, np.floating)):
        print('ERROR: la altura debe ser un numero real.')
        return None
    if not -float('inf') < altura < float('inf'):
        print('ERROR: la altura debe ser finita.')
        return None
    h = np.array(altitudes, dtype=float, copy=True)
    if h.ndim != 1:
        print("ERROR: dimensiones incorrectas.")
        return None
    rho = np.array(densidades, dtype=float, copy=True)
    if rho.ndim != 1:
        print("ERROR: dimensiones incorrectas.")
        return None
    if len(h) != len(rho) or len(h) < 2:
        print('ERROR: se necesitan al menos dos parejas de datos.')
        return None
    for densidad in rho:
        if densidad <= 0:
            print('ERROR: las densidades deben ser positivas.')
            return None
    for i in range(len(h)):
        if not -float('inf') < h[i] < float('inf') or not -float('inf') < rho[i] < float('inf'):
            print('ERROR: los datos deben ser finitos.')
            return None
    for i in range(len(h) - 1):
        if h[i] >= h[i + 1]:
            print('ERROR: las altitudes deben ser crecientes y distintas.')
            return None
    if altura < h[0] or altura > h[-1]:
        print('ERROR: altura fuera de la tabla.')
        return None
    indice = 0
    while altura > h[indice + 1]:
        indice += 1
    L = Lagrange_polynomials(altura, h[indice:indice + 2])
    if L is None:
        return None
    return my_dot_imperative(L[0, :], rho[indice:indice + 2])
