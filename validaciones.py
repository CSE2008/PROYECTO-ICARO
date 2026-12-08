"""PROYECTO ÍCARO | VALIDACIONES, ORDENADAS POR APARTADO.

Los casos de entrada inválida deben imprimir ERROR y devolver None.
Incluye los seis apartados y sus conexiones.
"""
import numpy as np
from formulas import (
    my_dot_imperative,
    my_matvec_imperative,
    gauss_elimination_scaled,
    scaled_partial_pivoting
)
from datos import M_calib, V_medido
from formulas import Lagrange_polynomials, my_exp, my_bisection
from atmosfera import interpolar_densidad
from datos import altitudes_isa, densidades_isa, q_tunel, F_drag_tunel
from aerodinamica import ajustar_resistencia, comprobar_ajuste
from impacto import calculate_impact, my_altura


# ============================================================================
# COMÚN | Comparación de vectores
# ============================================================================

def comprobar_vector(nombre, resultado, esperado):
    """COMÚN | Comparación de vectores.
    Devuelve True si la comprobación o el conjunto de pruebas pasa; False si falla."""
    if resultado is None:
        print(nombre, "ERROR: no se obtuvo resultado.")
        return False

    if len(resultado) != len(esperado):
        print(nombre, "ERROR: tamaño incorrecto.")
        return False

    for i in range(len(esperado)):
        if not abs(resultado[i] - esperado[i]) < 1e-10:
            print(nombre, "ERROR.")
            print("Obtenido:", resultado)
            print("Esperado:", esperado)
            return False

    print(nombre, "CORRECTO.")
    return True


# ============================================================================
# COMÚN | Resumen de pruebas
# ============================================================================

def mostrar_pruebas(pruebas):
    """COMÚN | Resumen de pruebas.
    Devuelve True si la comprobación o el conjunto de pruebas pasa; False si falla."""
    correctas = 0
    for nombre, correcto in pruebas:
        print(nombre + ': ' + ('CORRECTO' if correcto else 'ERROR'))
        if correcto:
            correctas += 1
    print(f'Pruebas superadas: {correctas} de {len(pruebas)}.')
    return correctas == len(pruebas)


# ============================================================================
# APARTADO 1 | Calibración
# ============================================================================

def validar_apartado1():
    """APARTADO 1 | Calibración.
    Devuelve True si la comprobación o el conjunto de pruebas pasa; False si falla."""
    correctas = 0

    # 1. Producto escalar: 1*3 + 2*4 = 11.
    u = np.array([1.0, 2.0])
    v = np.array([3.0, 4.0])

    resultado = my_dot_imperative(u, v)

    if resultado is not None and abs(resultado - 11.0) < 1e-10:
        print("Producto escalar: CORRECTO.")
        correctas += 1
    else:
        print("Producto escalar: ERROR.")

    # 2. Producto matriz-vector.
    A = np.array([
        [1.0, 2.0],
        [3.0, 4.0]
    ])
    v = np.array([2.0, 1.0])

    resultado = my_matvec_imperative(A, v)
    esperado = np.array([4.0, 10.0])

    if comprobar_vector("Matriz por vector:", resultado, esperado):
        correctas += 1

    # 3. Pivoteo: debe intercambiar las dos filas.
    A = np.array([
        [0.0, 2.0],
        [1.0, 3.0]
    ])
    b = np.array([4.0, 7.0])

    fila = scaled_partial_pivoting(A, b, 0)

    fila_0_correcta = comprobar_vector(
        "Pivoteo, primera fila:", A[0], np.array([1.0, 3.0])
    )
    fila_1_correcta = comprobar_vector(
        "Pivoteo, segunda fila:", A[1], np.array([0.0, 2.0])
    )
    b_correcto = comprobar_vector(
        "Pivoteo, vector b:", b, np.array([7.0, 4.0])
    )

    if fila == 1 and fila_0_correcta and fila_1_correcta and b_correcto:
        correctas += 1
    else:
        print("Pivoteo: ERROR.")

    # 4. Sistema con solucion conocida: x = 2, y = 1.
    A = np.array([
        [2.0, 1.0],
        [1.0, -1.0]
    ])
    b = np.array([5.0, 1.0])

    resultado = gauss_elimination_scaled(A, b)
    esperado = np.array([2.0, 1.0])

    if comprobar_vector("Gauss:", resultado, esperado):
        correctas += 1

    # 5. Sistema que obliga a cambiar de fila.
    A = np.array([
        [0.0, 2.0],
        [1.0, 3.0]
    ])
    b = np.array([4.0, 7.0])

    resultado = gauss_elimination_scaled(A, b)
    esperado = np.array([1.0, 2.0])

    if comprobar_vector("Gauss con intercambio:", resultado, esperado):
        correctas += 1

    # 6. Comprobacion con los datos del proyecto.
    aceleracion = gauss_elimination_scaled(M_calib, V_medido)

    if aceleracion is not None:
        voltajes = my_matvec_imperative(M_calib, aceleracion)

        if comprobar_vector(
            "Recuperacion de voltajes:", voltajes, V_medido
        ):
            correctas += 1
    else:
        print("Recuperacion de voltajes: ERROR.")

    print()
    print(f"Pruebas superadas: {correctas} de 6.")
    return correctas == 6


# ============================================================================
# APARTADO 2 | Ajuste
# ============================================================================

def validar_apartado2():
    """APARTADO 2 | Ajuste.
    Devuelve True si la comprobación o el conjunto de pruebas pasa; False si falla."""
    k = ajustar_resistencia(q_tunel, F_drag_tunel)
    ajuste = comprobar_ajuste(q_tunel, F_drag_tunel, k)
    print('Los mensajes ERROR de entradas invalidas son esperados.')
    return mostrar_pruebas([
        ('Pendiente conocida', abs(ajustar_resistencia([1, 2, 3], [2, 4, 6]) - 2) < 1e-12),
        ('Ortogonalidad del residuo', abs(ajuste['ortogonalidad']) < 1e-8),
        ('Datos nulos rechazados', ajustar_resistencia([0, 0], [1, 2]) is None),
        ('Dimensiones incompatibles', ajustar_resistencia([1, 2], [1]) is None),
        ('Datos no finitos', ajustar_resistencia([1, float('nan')], [1, 2]) is None),
        ('Error nulo del ajuste exacto', comprobar_ajuste([1, 2], [2, 4], 2)['rmse'] == 0)
    ])


# ============================================================================
# APARTADO 3 | Interpolación
# ============================================================================

def validar_apartado3():
    """APARTADO 3 | Interpolación.
    Devuelve True si la comprobación o el conjunto de pruebas pasa; False si falla."""
    resultados = []
    L = Lagrange_polynomials(405.0, [0.0, 500.0])
    resultados.append(('Pesos de Lagrange', L is not None and
                       abs(L[0, 0] - 0.19) < 1e-10 and abs(L[0, 1] - 0.81) < 1e-10))
    for h, esperado in [(250.0, 1.196), (405.0, 1.17802)]:
        valor = interpolar_densidad(altitudes_isa, densidades_isa, h)
        resultados.append((f'Altura {h} m', valor is not None and abs(valor - esperado) < 1e-10))
    for i in range(len(altitudes_isa)):
        valor = interpolar_densidad(altitudes_isa, densidades_isa, float(altitudes_isa[i]))
        resultados.append((f'Nodo {altitudes_isa[i]} m', valor is not None and abs(valor - densidades_isa[i]) < 1e-10))
    print('Los mensajes ERROR siguientes son esperados: probamos entradas invalidas.')
    for nombre, h, rho, altura in [
        ('Fuera por debajo', [0, 500], [1.225, 1.167], -10),
        ('Fuera por arriba', [0, 500], [1.225, 1.167], 501),
        ('Nodos repetidos', [0, 0], [1.225, 1.167], 0),
        ('Nodos desordenados', [500, 0], [1.167, 1.225], 250),
        ('Tamanos diferentes', [0, 500], [1.225], 250),
        ('Un solo punto', [0], [1.225], 0),
        ('Altura NaN', [0, 500], [1.225, 1.167], float('nan')),
        ('Densidad infinita', [0, 500], [1.225, float('inf')], 250)
    ]:
        resultados.append((nombre, interpolar_densidad(h, rho, altura) is None))
    correctas = 0
    for nombre, correcto in resultados:
        print(nombre + ': ' + ('CORRECTO' if correcto else 'ERROR'))
        if correcto:
            correctas += 1
    print(f'Pruebas superadas: {correctas} de {len(resultados)}.')
    return correctas == len(resultados)


# ============================================================================
# APARTADO 4 | Derivadas, rapidez y errores de entrada
# ============================================================================

def validar_apartado4():
    """Comprueba casos analíticos y la telemetría; devuelve True o False."""
    from formulas import my_derivative, my_speed
    from cinematica import calcular_velocidades
    from datos import t_tel, x_tel, y_tel
    tiempos = [0, 1, 2, 3]
    lineal = my_derivative(tiempos, [1, 3, 5, 7])
    cuadratica = my_derivative(tiempos, [0, 1, 4, 9])
    vx, vy, rapidez = calcular_velocidades(t_tel, x_tel, y_tel)
    print('Los mensajes ERROR de entradas invalidas son esperados.')
    return mostrar_pruebas([
        ('Derivada lineal exacta', comprobar_vector('Recta', lineal, [2, 2, 2, 2])),
        ('Cuadratica: centrales y extremos de primer orden', comprobar_vector('Cuadratica', cuadratica, [1, 2, 4, 5])),
        ('Dos muestras', comprobar_vector('Dos puntos', my_derivative([0, 2], [1, 5]), [2, 2])),
        ('Rapidez 3-4-5', comprobar_vector('Modulo', my_speed([3, -3], [4, -4]), [5, 5])),
        ('Telemetria: velocidades iniciales', vx[0] == 96 and vy[0] == 170),
        ('Telemetria: velocidades finales', vx[-1] == 46 and vy[-1] == -130),
        ('Apogeo: componente vertical nula', vy[9] == 0 and rapidez[9] == 64),
        ('Tiempos repetidos', my_derivative([0, 0], [1, 2]) is None),
        ('Tiempos desordenados', my_derivative([1, 0], [1, 2]) is None),
        ('Malla no uniforme rechazada', my_derivative([0, 1, 3], [0, 1, 9]) is None),
        ('Longitudes incompatibles', calcular_velocidades([0, 1], [1], [0, 1]) is None),
        ('Valores no finitos', my_derivative([0, 1], [0, float('nan')]) is None),
        ('Componentes incompatibles', my_speed([1], [1, 2]) is None),
        ('Conservacion de datos', comprobar_vector('Tiempo original', t_tel, [i / 2 for i in range(17)]))
    ])


# ============================================================================
# APARTADO 5 | Integración y conexión con los apartados 2, 3 y 4
# ============================================================================

def validar_apartado5():
    """Comprueba integrales conocidas, casos inválidos y energía del proyecto."""
    from formulas import my_trapezoid
    from energia import calcular_energia, interpretar_energia
    from main import calcular_resultados
    r = calcular_resultados()
    if r is None:
        print('ERROR: fallo de integracion de los apartados.')
        return False
    constante = calcular_energia([0, 1, 3], [2, 2, 2], 1, 1)
    nulo = calcular_energia([0, 1], [2, 2], 0, 1)
    print('Los mensajes ERROR de entradas invalidas son esperados.')
    return mostrar_pruebas([
        ('Integral lineal exacta con malla irregular', my_trapezoid([0, 2, 6], [0, 1, 3]) == 9),
        ('Integral constante', my_trapezoid([4, 4, 4], [0, 1, 3]) == 12),
        ('Potencia constante: energia analitica', constante is not None and constante[1] == 12),
        ('Densidad nula: energia nula', nulo is not None and nulo[1] == 0),
        ('Energia conjunta de referencia', abs(r['energia'][1] - 224630.95312408166) < 0.001),
        ('Interpretacion fisica', 'negativo' in interpretar_energia(r['energia'][1], r['energia'][0])),
        ('Tiempo repetido', my_trapezoid([1, 2], [0, 0]) is None),
        ('Tiempo decreciente', my_trapezoid([1, 2], [1, 0]) is None),
        ('Una sola muestra', my_trapezoid([1], [0]) is None),
        ('Rapidez negativa', calcular_energia([0, 1], [1, -1], 1, 1) is None),
        ('Densidad negativa', calcular_energia([0, 1], [1, 1], -1, 1) is None),
        ('Coeficiente no finito', calcular_energia([0, 1], [1, 1], 1, float('inf')) is None),
        ('Longitudes incompatibles', calcular_energia([0, 1], [1], 1, 1) is None),
        ('Interpretacion vacia', interpretar_energia(1, []) is None),
        ('Intervalo de interpretacion invalido', interpretar_energia(1, [1], intervalo=[2, 1]) is None)
    ])


# ============================================================================
# APARTADO 6 | Impacto
# ============================================================================

def validar_apartado6():
    """APARTADO 6 | Impacto.
    Devuelve True si la comprobación o el conjunto de pruebas pasa; False si falla."""
    from formulas import my_add, my_subtract, my_multiply, my_divide, my_abs
    impacto = calculate_impact()
    pruebas = [
        ('Suma propia', my_add(2, 3) == 5),
        ('Resta propia', my_subtract(2, 3) == -1),
        ('Multiplicacion propia', my_multiply(2, 3) == 6),
        ('Division propia', my_divide(6, 3) == 2),
        ('Valor absoluto propio', my_abs(-3) == 3),
        ('Exponencial en cero', my_exp(0) == 1),
        ('Exponencial negativa', abs(my_exp(-1) - 0.36787944117144233) < 1e-12),
        ('Exponencial positiva', abs(my_exp(5) - 148.4131591025766) < 1e-9),
        ('Tiempo de impacto', abs(impacto['impact_time'] - 15.948814481553836) < 1e-8),
        ('Residuo de altura', abs(impacto['residual']) < 1e-6),
        ('Cambio de signo', impacto['initial_height_a'] > 0 and impacto['initial_height_b'] < 0),
        ('Raiz en extremo', my_bisection(lambda x: x - 1, 1, 2)[0] == 1)
    ]
    for coeficiente in [25, 45]:
        r = calculate_impact(5.01, 30, coeficiente_descenso=coeficiente)
        pruebas.append((f'Extremo del deslizador {coeficiente}', r is not None and abs(r['residual']) < 1e-6))
    print('Los mensajes ERROR de entradas invalidas son esperados.')
    pruebas += [
        ('Sin cambio de signo', my_bisection(lambda x: x*x + 1, 1, 2) is None),
        ('Limite de iteraciones', my_bisection(lambda x: x*x - 2, 1, 2, max_iter=1) is None),
        ('Dominio del modelo', my_altura(5) is None)
    ]
    return mostrar_pruebas(pruebas)


# ============================================================================
# COMPARTIDA | Casos que cubren las correcciones
# ============================================================================

def validar_regresiones():
    """COMPARTIDA | Casos que cubren las correcciones.
    Devuelve True si la comprobación o el conjunto de pruebas pasa; False si falla."""
    print('Los mensajes ERROR de entradas invalidas son esperados.')
    matriz = np.array([[0., 1.], [1., 0.]])
    matriz.flags.writeable = False
    return mostrar_pruebas([
        ('Sistema singular', gauss_elimination_scaled([[1, 2], [2, 4]], [1, 2]) is None),
        ('Producto incompatible', my_dot_imperative([1, 2], [1]) is None),
        ('Complejos rechazados', my_dot_imperative(np.array([1 + 2j]), [1]) is None),
        ('Texto rechazado', my_dot_imperative(['1'], [1]) is None),
        ('Vector booleano rechazado', my_dot_imperative([True], [1]) is None),
        ('Densidad negativa rechazada', interpolar_densidad([0, 500], [1, -1], 250) is None),
        ('Pivoteo de solo lectura rechazado', scaled_partial_pivoting(matriz, np.array([1., 2.]), 0) is None)
    ])


# ============================================================================
# COMÚN | Ejecución de todas las validaciones disponibles
# ============================================================================

def validar_todo():
    """COMÚN | Ejecución de todas las validaciones disponibles.
    Devuelve True si la comprobación o el conjunto de pruebas pasa; False si falla."""
    resultados = []
    for numero, funcion in [(1, validar_apartado1), (2, validar_apartado2),
                            (3, validar_apartado3), (4, validar_apartado4),
                            (5, validar_apartado5), (6, validar_apartado6)]:
        print(f'\nVALIDACION DEL APARTADO {numero}')
        resultados.append(funcion())
    print('\nREGRESIONES DE LA REVISION')
    resultados.append(validar_regresiones())

    return all(resultados)


if __name__ == '__main__':
    if validar_todo():
        print('Todas las pruebas de los apartados disponibles son correctas.')
    else:
        print('Hay pruebas fallidas: revisar antes de entregar.')
