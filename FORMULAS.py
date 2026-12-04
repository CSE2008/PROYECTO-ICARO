
# ============================================================
# APARTADO 6: PREDICCION DEL IMPACTO
# Busqueda de raices mediante el metodo de biseccion
# ============================================================


# ------------------------------------------------------------
# 1. OPERACIONES MATEMATICAS BASICAS
# ------------------------------------------------------------

def my_add(a, b):
    return a + b


def my_subtract(a, b):
    return a - b


def my_multiply(a, b):
    return a * b


def my_divide(a, b):

    if b == 0:
        raise ValueError("No se puede dividir entre cero")

    return a / b


def my_abs(x):

    if x < 0:
        return -x

    return x


# ------------------------------------------------------------
# 2. FUNCION EXPONENCIAL
# Desarrollo mediante la serie de Taylor
# ------------------------------------------------------------

def my_exp(x, tolerancia=1e-12, max_iter=200):

    suma = 1.0
    termino = 1.0
    n = 1

    while n <= max_iter:

        termino = my_multiply(
            termino,
            my_divide(x, n)
        )

        suma = my_add(suma, termino)

        if my_abs(termino) < tolerancia:
            break

        n = n + 1

    return suma


# ------------------------------------------------------------
# 3. MODELO MATEMATICO DE LA ALTURA
# y(t) = 400 - 35(t-5) - 150*exp(-0.2(t-5))
# ------------------------------------------------------------

def my_altura(t):

    # Tiempo transcurrido desde t = 5
    tiempo = my_subtract(t, 5)

    # Termino lineal
    termino_lineal = my_multiply(35, tiempo)

    # Exponente de la funcion exponencial
    exponente = my_multiply(-0.2, tiempo)

    # Calculo de la exponencial
    exponencial = my_exp(exponente)

    # Termino exponencial
    termino_exponencial = my_multiply(
        150,
        exponencial
    )

    # Altura final
    altura = my_subtract(
        my_subtract(400, termino_lineal),
        termino_exponencial
    )

    return altura


# ------------------------------------------------------------
# 4. METODO DE BISECCION
# Busqueda numerica del instante de impacto
# ------------------------------------------------------------

def my_bisection(a, b, tolerancia=1e-8, max_iter=100):

    # Evaluamos la funcion en los extremos
    fa = my_altura(a)
    fb = my_altura(b)

    # Comprobamos si algun extremo es directamente una raiz
    if fa == 0:
        return a, 0, fa

    if fb == 0:
        return b, 0, fb

    # Comprobamos que existe un cambio de signo
    if not ((fa > 0 and fb < 0) or (fa < 0 and fb > 0)):
        raise ValueError(
            "El intervalo no contiene un cambio de signo"
        )

    iteraciones = 0

    # Repetimos mientras no alcancemos la precision deseada
    while iteraciones < max_iter:

        # Calculamos el punto medio del intervalo
        medio = my_divide(
            my_add(a, b),
            2
        )

        # Evaluamos la altura en el punto medio
        fm = my_altura(medio)

        iteraciones = iteraciones + 1

        # Comprobamos si hemos encontrado la raiz
        if fm == 0:
            return medio, iteraciones, fm

        # Comprobamos la anchura del intervalo
        if my_abs(my_subtract(b, a)) < tolerancia:

            return medio, iteraciones, fm

        # Seleccionamos la mitad que contiene la raiz
        if (fa > 0 and fm < 0) or (fa < 0 and fm > 0):

            b = medio
            fb = fm

        else:

            a = medio
            fa = fm

    # Si se alcanza el maximo de iteraciones sin converger
    raise RuntimeError(
        "El metodo de biseccion no ha alcanzado la tolerancia"
    )


# ============================================================
# FIN DEL APARTADO 6: FORMULAS Y OPERACIONES MATEMATICAS
# ============================================================
