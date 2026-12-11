# Validaciones
import sys
import numpy as np
from scipy.linalg import solve
from scipy.interpolate import lagrange
from scipy.integrate import trapezoid
from scipy.optimize import bisect

from datos import (
    M_calib, V_medido, q_tunel, F_drag_tunel,
    altitudes_isa, densidades_isa, altura_apogeo,
    t_tel, x_tel, y_tel, ALTURA_INICIAL_MODELO,
    COEFICIENTE_DESCENSO, COEFICIENTE_EXPONENCIAL,
    EXPONENTE_DESCENSO, TIEMPO_INICIO_MODELO,
    INTERVALO_IMPACTO, TOLERANCIA_IMPACTO
)
from formulas import my_dot_imperative, my_matvec_imperative, my_exp, Lagrange_polynomials
from calibracion import calcular_aceleracion
from aerodinamica import ajustar_resistencia
from atmosfera import interpolar_densidad
from cinematica import calcular_velocidades
from energia import calcular_energia
from impacto import calculate_impact


def comparar(nombre, propio, libreria, unidad='', atol=1e-10, rtol=1e-10):
    """Compara resultados con tolerancia y muestra solo el error máximo."""
    if propio is None:
        print(f'{nombre}: FALLO (sin resultado).')
        return False
    p = np.asarray(propio, dtype=float)
    r = np.asarray(libreria, dtype=float)
    if p.shape != r.shape or p.size == 0:
        print(f'{nombre}: FALLO (tamaños distintos o datos vacíos).')
        return False
    if not np.all(np.isfinite(p)) or not np.all(np.isfinite(r)):
        print(f'{nombre}: FALLO (valores no finitos).')
        return False
    correcto = np.allclose(p, r, atol=atol, rtol=rtol)
    error = np.max(np.abs(p - r))
    estado = 'OK' if correcto else 'FALLO'
    print(f'{nombre}: error = {error:.2e} {unidad} | {estado}')
    return bool(correcto)


def densidad_libreria(altura):
    """Lagrange de SciPy con los DOS nodos del tramo consultado.

    Usar toda la tabla daría un polinomio de grado 5, un modelo distinto
    de nuestra interpolación lineal por tramos.
    """
    i = int(np.searchsorted(altitudes_isa, altura, side='right') - 1)
    i = max(0, min(i, len(altitudes_isa) - 2))
    polinomio = lagrange(altitudes_isa[i:i+2], densidades_isa[i:i+2])
    return float(polinomio(altura))


def validar_apartado1():
    # solve resuelve el mismo sistema mediante rutinas LAPACK.
    # Comparamos la solución, no sus pasos internos con nuestro Gauss.
    propio = calcular_aceleracion(M_calib, V_medido)
    referencia = solve(M_calib, V_medido)
    return comparar('1. Gauss', propio, referencia, 'm/s²')


def validar_apartado2():
    propio = ajustar_resistencia(q_tunel, F_drag_tunel)
    # Una sola columna: ajuste F=K*q SIN término independiente.
    referencia = np.linalg.lstsq(q_tunel[:, None], F_drag_tunel, rcond=None)[0][0]
    return comparar('2. Ajuste', propio, referencia, 'm²')


def validar_apartado3():
    propio = interpolar_densidad(altitudes_isa, densidades_isa, altura_apogeo)
    referencia = densidad_libreria(altura_apogeo)
    return comparar('3. Densidad',
                    propio, referencia, 'kg/m³')


def validar_apartado4():
    resultado = calcular_velocidades(t_tel, x_tel, y_tel)
    if resultado is None:
        print('4. ERROR: la función propia no devolvió velocidades.')
        return False
    vx, vy, rapidez = resultado
    # edge_order=1 reproduce nuestras diferencias de primer orden en extremos.
    vx_ref = np.gradient(x_tel, t_tel, edge_order=1)
    vy_ref = np.gradient(y_tel, t_tel, edge_order=1)
    rapidez_ref = np.hypot(vx_ref, vy_ref)
    pruebas = [
        comparar('4. Velocidad x', vx, vx_ref, 'm/s'),
        comparar('4. Velocidad y', vy, vy_ref, 'm/s'),
        comparar('4. Rapidez', rapidez, rapidez_ref, 'm/s')
    ]
    return all(pruebas)


def validar_apartado5():
    # Camino propio: todos los datos intermedios vienen de nuestras funciones.
    k = ajustar_resistencia(q_tunel, F_drag_tunel)
    rho = interpolar_densidad(altitudes_isa, densidades_isa, altura_apogeo)
    velocidades = calcular_velocidades(t_tel, x_tel, y_tel)
    if k is None or rho is None or velocidades is None:
        print('5. ERROR: falló un cálculo previo propio.')
        return False
    propio = calcular_energia(t_tel, velocidades[2], rho, k)
    if propio is None:
        print('5. ERROR: la función propia no devolvió energía.')
        return False
    # Camino de referencia: todos los datos intermedios vienen de librerías.
    k_ref = np.linalg.lstsq(q_tunel[:, None], F_drag_tunel, rcond=None)[0][0]
    rho_ref = densidad_libreria(altura_apogeo)
    vx_ref = np.gradient(x_tel, t_tel, edge_order=1)
    vy_ref = np.gradient(y_tel, t_tel, edge_order=1)
    rapidez_ref = np.hypot(vx_ref, vy_ref)
    potencia_ref = 0.5 * k_ref * rho_ref * np.power(rapidez_ref, 3)
    energia_ref = trapezoid(potencia_ref, x=t_tel)
    pruebas = [
        comparar('5. Potencia', propio[0], potencia_ref, 'W', atol=1e-8),
        comparar('5. Energía', propio[1], energia_ref, 'J', atol=1e-8)
    ]
    return all(pruebas)


def validar_apartado6():
    propio = calculate_impact()
    if propio is None:
        print('6. ERROR: la función propia no devolvió el impacto.')
        return False

    def altura_numpy(t):
        # Referencia independiente: NO se llama a my_altura ni a my_exp.
        dt = t - TIEMPO_INICIO_MODELO
        return (ALTURA_INICIAL_MODELO - COEFICIENTE_DESCENSO * dt
                - COEFICIENTE_EXPONENCIAL * np.exp(EXPONENTE_DESCENSO * dt))

    referencia = bisect(altura_numpy, INTERVALO_IMPACTO[0], INTERVALO_IMPACTO[1],
                        xtol=1e-12, rtol=1e-14)
    # La solución propia se busca con tolerancia temporal de 1e-8 s.
    return comparar('6. Impacto',
                    propio['impact_time'], referencia, 's',
                    atol=2*TOLERANCIA_IMPACTO, rtol=0)


def validar_funciones_compartidas():
    """Compara directamente los auxiliares numéricos con las librerías."""
    u = np.array([1., -2., 3.])
    v = np.array([4., 5., -6.])
    x = -2.2
    nodos = np.array([0., 500.])
    # SciPy interpola los vectores [1,0] y [0,1] para obtener las bases.
    L0 = lagrange(nodos, [1., 0.])
    L1 = lagrange(nodos, [0., 1.])
    bases_ref = np.array([[L0(altura_apogeo), L1(altura_apogeo)],
                         [np.polyder(L0)(altura_apogeo), np.polyder(L1)(altura_apogeo)]])
    pruebas = [
        comparar('Producto escalar', my_dot_imperative(u, v), np.dot(u, v)),
        comparar('Matriz-vector', my_matvec_imperative(M_calib, v), np.matmul(M_calib, v)),
        comparar('Bases de Lagrange y derivadas',
                 Lagrange_polynomials(altura_apogeo, nodos), bases_ref),
        comparar('Exponencial', my_exp(x), np.exp(x), atol=1e-12, rtol=1e-11)
    ]
    return all(pruebas)


def validar_todo():
    """Ejecuta todas las comparaciones, informa de fallos y devuelve True/False."""
    resultados = []
    for funcion in [validar_apartado1, validar_apartado2, validar_apartado3,
                    validar_apartado4, validar_apartado5, validar_apartado6,
                    validar_funciones_compartidas]:
        try:
            resultados.append(funcion())
        except Exception as error:
            print('ERROR en', funcion.__name__, ':', error)
            resultados.append(False)
    correcto = all(resultados)
    print('\nVALIDACIÓN CORRECTA'
          if correcto else '\nVALIDACIÓN FALLIDA')
    return correcto


if __name__ == '__main__':
    sys.exit(0 if validar_todo() else 1)
