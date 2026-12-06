import numpy as np


def _array_numerico(datos, dimension):
    # Copia de trabajo: los datos originales no se modifican.
    try:
        resultado = np.array(datos, dtype=float, copy=True)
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


def my_dot_imperative(u, v):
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


def my_matvec_imperative(A, v):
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
    if not isinstance(A, np.ndarray) or not isinstance(b, np.ndarray):
        print('ERROR: el pivoteo necesita arrays de NumPy.')
        return None
    if A.ndim != 2 or b.ndim != 1:
        print('ERROR: se necesita una matriz y un vector.')
        return None
    N = len(b)
    if A.shape != (N, N) or not isinstance(k, int) or not 0 <= k < N:
        print('ERROR: dimensiones o indice de pivote incorrectos.')
        return None
    if _array_numerico(A, 2) is None or _array_numerico(b, 1) is None:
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
    # Sustitucion regresiva: esta asignacion a x[i] faltaba en tu archivo.
    for i in range(N - 1, -1, -1):
        suma_conocidos = my_dot_imperative(A[i, i + 1:N], x[i + 1:N])
        if suma_conocidos is None:
            return None
        x[i] = (b[i] - suma_conocidos) / A[i, i]
    return x


def Lagrange_polynomials(x, xp):
    # Primero el punto de consulta; despues el vector de nodos.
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
