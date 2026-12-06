import numpy as np
from formulas_Apartados_1_3 import my_dot_imperative, Lagrange_polynomials


def interpolar_densidad(altitudes, densidades, altura):
    if isinstance(altura, (bool, np.bool_)) or not isinstance(altura, (int, float, np.integer, np.floating)):
        print('ERROR: la altura debe ser un numero real.')
        return None
    if not -float('inf') < altura < float('inf'):
        print('ERROR: la altura debe ser finita.')
        return None
    try:
        h = np.array(altitudes, dtype=float)
        rho = np.array(densidades, dtype=float)
    except (ValueError, TypeError, OverflowError):
        print('ERROR: los datos deben ser numericos.')
        return None
    if h.ndim != 1 or rho.ndim != 1:
        print('ERROR: se necesitan dos vectores.')
        return None
    if len(h) != len(rho) or len(h) < 2:
        print('ERROR: se necesitan al menos dos parejas de datos.')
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
