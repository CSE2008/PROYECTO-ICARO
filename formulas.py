"""PROYECTO ÍCARO | FÓRMULAS NUMÉRICAS COMUNES.

Cada bloque indica su apartado. Compartir una función no duplica su código.
Los modelos físicos están en los módulos de cada apartado, no en este archivo.
Apartados 4 y 5: derivación, rapidez e integración por trapecios.
"""
import numpy as np


# ============================================================================
# COMÚN | Validación numérica
# ============================================================================

def _array_numerico(datos, dimension):
    # Copia de trabajo: los datos originales no se modifican.
    """COMÚN — validación de arrays para los apartados disponibles.
    Entrada: datos reales y dimensión esperada (1: vector; 2: matriz).
    Salida: copia de NumPy en float, o None si los datos no son válidos."""
    try:
        entrada = np.array(datos)
        if entrada.dtype.kind not in 'iuf':
            print('ERROR: se necesitan datos reales, sin texto, booleanos ni complejos.')
            return None
        resultado = np.array(entrada, dtype=float, copy=True)
    except (ValueError, TypeError, OverflowError):
        print('ERROR: se necesitan datos numericos.')
        return None
    if resultado.ndim != dimension:
        print('ERROR: numero de dimensiones incorrecto.')
        return None
    for valor in resultado.flat:
        if not -float('inf') < valor < float('inf'):
            print('ERROR: los datos deben ser finitos.')
            return None
    return resultado


def _real_finito(x):
    """COMÚN — comprueba si x es un escalar real finito, excluyendo booleanos.
    Salida: True o False; no modifica el dato."""
    return (not isinstance(x, (bool, np.bool_))
            and isinstance(x, (int, float, np.integer, np.floating))
            and -float('inf') < x < float('inf'))


# ============================================================================
# COMPARTIDA | Apartados 1, 2 y 3
# ============================================================================

def my_dot_imperative(u, v):
    """COMPARTIDA — apartados 1 (Gauss y validación), 2 (ajuste) y 3 (densidad).
    Entradas: vectores u y v de igual longitud.
    Salida: suma de u[i]*v[i], o None si la entrada no es válida."""
    u = _array_numerico(u, 1)
    v = _array_numerico(v, 1)
    if u is None or v is None:
        return None
    if len(u) != len(v):
        print('ERROR: los vectores deben tener la misma longitud.')
        return None
    s = 0.0
    for i in range(len(u)):
        s += u[i] * v[i]
    return s


# APARTADO 2: nombre alternativo usado por el grupo; misma función.
my_dot = my_dot_imperative


# ============================================================================
# APARTADO 1 | Álgebra lineal
# ============================================================================

def my_matvec_imperative(A, v):
    """APARTADO 1 — producto matriz-vector para comprobar M*a = V.
    Entradas: matriz A de tamaño M por N y vector v de longitud N.
    Salida: vector de longitud M, o None si las dimensiones no encajan."""
    A = _array_numerico(A, 2)
    v = _array_numerico(v, 1)
    if A is None or v is None:
        return None
    M, N = A.shape
    if N != len(v):
        print('ERROR: dimensiones incompatibles.')
        return None
    b = np.zeros(M)
    for i in range(M):
        for j in range(N):
            b[i] += A[i, j] * v[j]
    return b


def scaled_partial_pivoting(A, b, k):
    # Esta funcion modifica A y b; Gauss le pasa copias en coma flotante.
    """APARTADO 1 — selecciona e intercambia la fila de pivote.
    Entradas: arrays modificables A y b, e índice k.
    Salida: índice de la fila seleccionada, o None. Modifica A y b.
    Escala cada candidata con el máximo absoluto de su tramo restante."""
    if not isinstance(A, np.ndarray) or not isinstance(b, np.ndarray):
        print('ERROR: el pivoteo necesita arrays de NumPy.')
        return None
    if A.ndim != 2 or b.ndim != 1:
        print('ERROR: se necesita una matriz y un vector.')
        return None
    N = len(b)
    if A.shape != (N, N) or isinstance(k, bool) or not isinstance(k, int) or not 0 <= k < N:
        print('ERROR: dimensiones o indice de pivote incorrectos.')
        return None
    if _array_numerico(A, 2) is None or _array_numerico(b, 1) is None:
        return None
    if not A.flags.writeable or not b.flags.writeable:
        print('ERROR: el pivoteo necesita arrays modificables.')
        return None
    mejor = -1.0
    fila = k
    for i in range(k, N):
        escala = 0.0
        for j in range(k, N):
            if abs(A[i, j]) > escala:
                escala = abs(A[i, j])
        if escala == 0.0:
            print('ERROR: el sistema no tiene solucion unica.')
            return None
        cociente = abs(A[i, k]) / escala
        if cociente > mejor:
            mejor = cociente
            fila = i
    if A[fila, k] == 0.0:
        print('ERROR: no hay pivote valido.')
        return None
    if fila != k:
        temporal = A[k].copy()
        A[k] = A[fila]
        A[fila] = temporal
        b[k], b[fila] = b[fila], b[k]
    return fila


def gauss_elimination_scaled(A_in, b_in):
    """APARTADO 1 — resuelve A*x = b con eliminación y pivoteo escalado.
    Entradas: matriz cuadrada A_in y vector b_in.
    Salida: vector solución x, o None si se detecta un error.
    Trabaja sobre copias: conserva las entradas originales."""
    A = _array_numerico(A_in, 2)
    b = _array_numerico(b_in, 1)
    if A is None or b is None:
        return None
    N = len(b)
    if N == 0 or A.shape != (N, N):
        print('ERROR: el sistema debe ser cuadrado y no vacio.')
        return None
    x = np.zeros(N)
    for k in range(N):
        fila = scaled_partial_pivoting(A, b, k)
        if fila is None:
            return None
        for i in range(k + 1, N):
            factor = A[i, k] / A[k, k]
            for j in range(k, N):
                A[i, j] -= factor * A[k, j]
            b[i] -= factor * b[k]
    # Sustitucion regresiva.
    for i in range(N - 1, -1, -1):
        suma_conocidos = my_dot_imperative(A[i, i + 1:N], x[i + 1:N])
        if suma_conocidos is None:
            return None
        x[i] = (b[i] - suma_conocidos) / A[i, i]
    return x


# ============================================================================
# APARTADO 3 | Interpolación
# ============================================================================

def Lagrange_polynomials(x, xp):
    # Primero el punto de consulta; despues el vector de nodos.
    """APARTADO 3 — bases de Lagrange y sus primeras derivadas.
    Entradas: punto escalar x y vector de nodos distintos xp.
    Salida: matriz L; fila 0: valores, fila 1: derivadas; o None.
    Para la densidad se utilizan solo dos nodos consecutivos."""
    if isinstance(x, (bool, np.bool_)) or not isinstance(x, (int, float, np.integer, np.floating)):
        print('ERROR: el punto debe ser un numero real.')
        return None
    if not -float('inf') < x < float('inf'):
        print('ERROR: el punto debe ser finito.')
        return None
    nodos = _array_numerico(xp, 1)
    if nodos is None:
        return None
    n = len(nodos)
    if n < 2:
        print('ERROR: se necesitan al menos dos nodos.')
        return None
    for i in range(n):
        for j in range(i + 1, n):
            if nodos[i] == nodos[j]:
                print('ERROR: hay nodos repetidos.')
                return None
    L = np.zeros((2, n))
    for j in range(n):
        producto = 1.0
        for m in range(n):
            if m != j:
                producto *= (x - nodos[m]) / (nodos[j] - nodos[m])
        L[0, j] = producto
        suma = 0.0
        for k in range(n):
            if k != j:
                termino = 1.0 / (nodos[j] - nodos[k])
                for m in range(n):
                    if m != j and m != k:
                        termino *= (x - nodos[m]) / (nodos[j] - nodos[m])
                suma += termino
        L[1, j] = suma
    return L


# ============================================================================
# APARTADO 4 | Derivación numérica y módulo de la velocidad
# ============================================================================

def my_derivative(t, valores):
    """APARTADO 4: diferencias centrales y unilaterales en los extremos.

    Entradas: tiempos uniformemente espaciados y valores del mismo tamaño.
    Salida: vector de derivadas, o None. Se requieren al menos dos muestras.
    """
    t = _array_numerico(t, 1)
    valores = _array_numerico(valores, 1)
    if t is None or valores is None:
        return None
    n = len(t)
    if n < 2 or n != len(valores):
        print('ERROR: se necesitan al menos dos parejas tiempo-valor.')
        return None
    paso = t[1] - t[0]
    if paso <= 0:
        print('ERROR: los tiempos deben ser estrictamente crecientes.')
        return None
    for i in range(1, n):
        dt = t[i] - t[i - 1]
        if dt <= 0 or abs(dt - paso) > 1e-10 * paso:
            print('ERROR: la derivacion requiere tiempos crecientes y equiespaciados.')
            return None
    derivada = np.zeros(n)
    derivada[0] = (valores[1] - valores[0]) / paso
    for i in range(1, n - 1):
        derivada[i] = (valores[i + 1] - valores[i - 1]) / (t[i + 1] - t[i - 1])
    derivada[-1] = (valores[-1] - valores[-2]) / paso
    return _array_numerico(derivada, 1)


def my_speed(vx, vy):
    """APARTADO 4: calcula sqrt(vx[i]² + vy[i]²) mediante un bucle.

    Entradas: dos vectores reales compatibles. Salida: rapideces o None.
    La raíz se expresa con la potencia elemental **0.5.
    """
    vx = _array_numerico(vx, 1)
    vy = _array_numerico(vy, 1)
    if vx is None or vy is None:
        return None
    if len(vx) == 0 or len(vx) != len(vy):
        print('ERROR: las componentes deben tener igual longitud y no estar vacias.')
        return None
    rapidez = np.zeros(len(vx))
    for i in range(len(vx)):
        rapidez[i] = (vx[i] ** 2 + vy[i] ** 2) ** 0.5
    return _array_numerico(rapidez, 1)


# ============================================================================
# APARTADO 5 | Integración numérica
# ============================================================================

def my_trapezoid(valores, t):
    """APARTADO 5: regla compuesta de los trapecios, implementada con bucle.

    Entradas: valores del integrando y tiempos crecientes, de igual longitud.
    Salida: integral escalar, o None. Admite intervalos no uniformes.
    """
    valores = _array_numerico(valores, 1)
    t = _array_numerico(t, 1)
    if valores is None or t is None:
        return None
    if len(t) < 2 or len(t) != len(valores):
        print('ERROR: la integral requiere al menos dos parejas tiempo-valor.')
        return None
    integral = 0.0
    for i in range(len(t) - 1):
        dt = t[i + 1] - t[i]
        if dt <= 0:
            print('ERROR: los tiempos de integracion deben ser crecientes.')
            return None
        integral += 0.5 * (valores[i] + valores[i + 1]) * dt
    if not _real_finito(integral):
        print('ERROR: integral fuera del rango numerico representable.')
        return None
    return float(integral)


# ============================================================================
# APARTADO 6 | Auxiliares escalares y búsqueda de raíces
# ============================================================================

def my_add(a, b):
    """AUXILIAR HEREDADA DEL APARTADO 6 — suma dos escalares reales.
    Salida: a + b, o None si las entradas no son válidas.
    Conservada del grupo; el flujo actual no necesita llamarla."""
    if not _real_finito(a) or not _real_finito(b):
        print('ERROR: se necesitan dos numeros reales finitos.')
        return None
    return a + b


def my_subtract(a, b):
    """AUXILIAR HEREDADA DEL APARTADO 6 — resta dos escalares reales.
    Salida: a - b, o None. Conservada; no se llama en el flujo actual."""
    if not _real_finito(a) or not _real_finito(b):
        print('ERROR: se necesitan dos numeros reales finitos.')
        return None
    return a - b


def my_multiply(a, b):
    """AUXILIAR HEREDADA DEL APARTADO 6 — multiplica dos escalares.
    Salida: a*b, o None. No es una multiplicación de matrices.
    Conservada del grupo; no se llama en el flujo actual."""
    if not _real_finito(a) or not _real_finito(b):
        print('ERROR: se necesitan dos numeros reales finitos.')
        return None
    return a * b


def my_divide(a, b):
    """AUXILIAR HEREDADA DEL APARTADO 6 — divide dos escalares.
    Salida: a/b, o None para entradas inválidas o divisor cero.
    Conservada del grupo; no se llama en el flujo actual."""
    if not _real_finito(a) or not _real_finito(b):
        print('ERROR: se necesitan dos numeros reales finitos.')
        return None
    if b == 0:
        print('ERROR: no se puede dividir entre cero.')
        return None
    return a / b


def my_abs(x):
    """APARTADO 6 — valor absoluto real utilizado por my_exp.
    Entrada: escalar real finito. Salida: valor absoluto, o None."""
    if not _real_finito(x):
        print('ERROR: se necesita un numero real finito.')
        return None
    return -x if x < 0 else x


def my_exp(x, tolerancia=1e-12, max_iter=200):
    # Serie de Taylor del apartado 6, con reduccion de argumento.
    # Evita cancelacion al evaluar exponentes negativos.
    """APARTADO 6 — aproxima exp(x) con una serie de Taylor propia.
    Entradas: exponente x, tolerancia del término y máximo de términos.
    Salida: aproximación escalar, o None al detectar un error.
    La tolerancia del término no es una cota global del error final."""
    if not _real_finito(x) or not _real_finito(tolerancia) or tolerancia <= 0:
        print('ERROR: exponente y tolerancia deben ser finitos; tolerancia positiva.')
        return None
    if not isinstance(max_iter, int) or isinstance(max_iter, bool) or max_iter < 1:
        print('ERROR: max_iter debe ser un entero positivo.')
        return None
    reducido = my_abs(float(x))
    reducciones = 0
    while reducido > 0.5:
        reducido /= 2.0
        reducciones += 1
    suma = 1.0
    termino = 1.0
    for n in range(1, max_iter + 1):
        termino *= reducido / n
        suma += termino
        if termino < tolerancia:
            valor = 1.0 / suma if x < 0 else suma
            for i in range(reducciones):
                valor *= valor
                if not _real_finito(valor):
                    print('ERROR: exponencial fuera del rango representable.')
                    return None
            return valor
    print('ERROR: la serie exponencial no ha convergido.')
    return None


def my_bisection(f, a, b, tolerancia=1e-8, max_iter=100):
    # Ahora recibe f: el algoritmo no depende del modelo fisico de altura.
    """APARTADO 6 — algoritmo genérico para buscar una raíz de f.
    Entradas: función continua f, intervalo [a,b], tolerancia y max_iter.
    Salida: (raíz, iteraciones, residuo), o None si falla la comprobación.
    La tolerancia limita el semiancho del intervalo; f debe cambiar de
    signo o anularse en un extremo. La continuidad es responsabilidad
    de quien elige el modelo."""
    if not callable(f) or not _real_finito(a) or not _real_finito(b) or a >= b:
        print('ERROR: funcion o intervalo de biseccion incorrectos.')
        return None
    if not _real_finito(tolerancia) or tolerancia <= 0:
        print('ERROR: tolerancia positiva y finita requerida.')
        return None
    if not isinstance(max_iter, int) or isinstance(max_iter, bool) or max_iter < 1:
        print('ERROR: max_iter debe ser un entero positivo.')
        return None
    fa, fb = f(a), f(b)
    if not _real_finito(fa) or not _real_finito(fb):
        print('ERROR: funcion no finita en los extremos.')
        return None
    if fa == 0:
        return a, 0, fa
    if fb == 0:
        return b, 0, fb
    if (fa > 0) == (fb > 0):
        print('ERROR: no hay cambio de signo en el intervalo.')
        return None
    for iteraciones in range(1, max_iter + 1):
        medio = a + (b - a) / 2.0
        fm = f(medio)
        if not _real_finito(fm):
            print('ERROR: funcion no finita dentro del intervalo.')
            return None
        if fm == 0 or (b - a) / 2.0 <= tolerancia:
            return medio, iteraciones, fm
        if (fa > 0) != (fm > 0):
            b = medio
        else:
            a, fa = medio, fm
    print('ERROR: la biseccion no ha alcanzado la tolerancia.')
    return None



