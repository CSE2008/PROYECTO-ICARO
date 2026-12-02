
"""
FORMULAS.py - Operaciones matemáticas propias para el proyecto.
No se utiliza NumPy ni SciPy.
Las operaciones se implementan con bucles de Python y aritmética básica.
Los vectores son listas y las matrices son listas de filas.
Las dimensiones incompatibles generan errores.
"""

# -------------------- Comprobaciones y operaciones escalares --------------------

def my_validate_vector(v, name="vector"):
    if not isinstance(v, (list, tuple)) or not v:
        raise ValueError(name + " debe ser una lista o tupla no vacía.")
    for value in v:
        if not isinstance(value, (int, float)):
            raise TypeError(name + " debe contener números.")


def my_validate_matrix(A, name="matriz"):
    if not isinstance(A, (list, tuple)) or not A:
        raise ValueError(name + " debe contener al menos una fila.")
    if not isinstance(A[0], (list, tuple)) or not A[0]:
        raise ValueError(name + " debe contener filas no vacías.")
    columns = len(A[0])
    for row in A:
        if not isinstance(row, (list, tuple)) or len(row) != columns:
            raise ValueError(name + " debe ser rectangular.")
        for value in row:
            if not isinstance(value, (int, float)):
                raise TypeError(name + " debe contener números.")


def my_matrix_shape(A):
    my_validate_matrix(A)
    return len(A), len(A[0])


def my_scalar_add(a, b):
    return a + b


def my_scalar_subtract(a, b):
    return a - b


def my_scalar_multiply(a, b):
    return a * b


def my_scalar_divide(a, b):
    if b == 0:
        raise ZeroDivisionError("División entre cero.")
    return a / b


def my_power(a, n):
    if not isinstance(n, int):
        raise TypeError("El exponente debe ser un número entero.")
    if n < 0:
        if a == 0:
            raise ZeroDivisionError("Cero no puede tener un exponente negativo.")
        return 1 / my_power(a, -n)
    result = 1
    for _ in range(n):
        result *= a
    return result


def my_abs(x):
    return -x if x < 0 else x


def my_sqrt(x, tolerance=1e-12, max_iter=100):
    """Calcula la raíz cuadrada mediante el método de Newton."""
    if x < 0:
        raise ValueError("Un número negativo no tiene raíz cuadrada real.")
    if x == 0:
        return 0.0
    estimate = x if x >= 1 else 1.0
    for _ in range(max_iter):
        next_estimate = 0.5 * (estimate + x / estimate)
        if my_abs(next_estimate - estimate) < tolerance:
            return next_estimate
        estimate = next_estimate
    return estimate


# -------------------- Operaciones con vectores --------------------

def my_vector_add(u, v):
    my_validate_vector(u, "u")
    my_validate_vector(v, "v")
    if len(u) != len(v):
        raise ValueError("Los vectores deben tener la misma dimensión.")
    return [u[i] + v[i] for i in range(len(u))]


def my_vector_subtract(u, v):
    my_validate_vector(u, "u")
    my_validate_vector(v, "v")
    if len(u) != len(v):
        raise ValueError("Los vectores deben tener la misma dimensión.")
    return [u[i] - v[i] for i in range(len(u))]


def my_vector_scale(k, v):
    my_validate_vector(v)
    return [k * component for component in v]


def my_dot_product(u, v):
    """Calcula u·v = u1*v1 + ... + un*vn."""
    my_validate_vector(u, "u")
    my_validate_vector(v, "v")
    if len(u) != len(v):
        raise ValueError("El producto escalar requiere vectores de la misma dimensión.")
    total = 0
    for i in range(len(u)):
        total += u[i] * v[i]
    return total


def my_vector_norm(v):
    return my_sqrt(my_dot_product(v, v))


def my_cross_product_3d(u, v):
    """Producto vectorial definido aquí para dos vectores de 3 dimensiones."""
    my_validate_vector(u, "u")
    my_validate_vector(v, "v")
    if len(u) != 3 or len(v) != 3:
        raise ValueError("El producto vectorial requiere dos vectores de 3 dimensiones.")
    return [
        u[1]*v[2] - u[2]*v[1],
        u[2]*v[0] - u[0]*v[2],
        u[0]*v[1] - u[1]*v[0]
    ]


def my_normalize_vector(v):
    length = my_vector_norm(v)
    if length == 0:
        raise ValueError("No se puede normalizar el vector cero.")
    return my_vector_scale(1 / length, v)


# -------------------- Operaciones con matrices --------------------

def my_zero_matrix(rows, columns):
    if rows <= 0 or columns <= 0:
        raise ValueError("Las dimensiones de la matriz deben ser positivas.")
    return [[0.0 for _ in range(columns)] for _ in range(rows)]


def my_identity_matrix(n):
    if n <= 0:
        raise ValueError("El tamaño de la matriz debe ser positivo.")
    I = my_zero_matrix(n, n)
    for i in range(n):
        I[i][i] = 1.0
    return I


def my_matrix_add(A, B):
    rA, cA = my_matrix_shape(A)
    rB, cB = my_matrix_shape(B)
    if rA != rB or cA != cB:
        raise ValueError("Las matrices deben tener las mismas dimensiones.")
    C = my_zero_matrix(rA, cA)
    for i in range(rA):
        for j in range(cA):
            C[i][j] = A[i][j] + B[i][j]
    return C


def my_matrix_subtract(A, B):
    rA, cA = my_matrix_shape(A)
    rB, cB = my_matrix_shape(B)
    if rA != rB or cA != cB:
        raise ValueError("Las matrices deben tener las mismas dimensiones.")
    C = my_zero_matrix(rA, cA)
    for i in range(rA):
        for j in range(cA):
            C[i][j] = A[i][j] - B[i][j]
    return C


def my_matrix_scale(k, A):
    rows, cols = my_matrix_shape(A)
    C = my_zero_matrix(rows, cols)
    for i in range(rows):
        for j in range(cols):
            C[i][j] = k * A[i][j]
    return C


def my_transpose(A):
    rows, cols = my_matrix_shape(A)
    T = my_zero_matrix(cols, rows)
    for i in range(rows):
        for j in range(cols):
            T[j][i] = A[i][j]
    return T


def my_matrix_vector_product(A, v):
    """Multiplica A (m x n) por v (n) y devuelve un vector de m componentes."""
    rows, cols = my_matrix_shape(A)
    my_validate_vector(v, "v")
    if cols != len(v):
        raise ValueError("Las columnas de la matriz deben coincidir con la longitud del vector.")
    result = []
    for i in range(rows):
        total = 0
        for j in range(cols):
            total += A[i][j] * v[j]
        result.append(total)
    return result


def my_matrix_product(A, B):
    """Multiplica A (m x n) por B (n x p) y devuelve C (m x p)."""
    rA, cA = my_matrix_shape(A)
    rB, cB = my_matrix_shape(B)
    if cA != rB:
        raise ValueError("Las columnas de A deben coincidir con las filas de B.")
    C = my_zero_matrix(rA, cB)
    for i in range(rA):
        for j in range(cB):
            total = 0
            for k in range(cA):
                total += A[i][k] * B[k][j]
            C[i][j] = total
    return C


def my_determinant(A, tolerance=1e-12):
    """Calcula el determinante mediante eliminación de Gauss con pivoteo parcial."""
    rows, cols = my_matrix_shape(A)
    if rows != cols:
        raise ValueError("El determinante requiere una matriz cuadrada.")
    M = [list(row) for row in A]
    det = 1.0
    for col in range(rows):
        pivot = col
        for r in range(col + 1, rows):
            if my_abs(M[r][col]) > my_abs(M[pivot][col]):
                pivot = r
        if my_abs(M[pivot][col]) < tolerance:
            return 0.0
        if pivot != col:
            M[col], M[pivot] = M[pivot], M[col]
            det *= -1
        pivot_value = M[col][col]
        det *= pivot_value
        for r in range(col + 1, rows):
            factor = M[r][col] / pivot_value
            for c in range(col + 1, rows):
                M[r][c] -= factor * M[col][c]
    return det


def my_solve_linear_system(A, b, tolerance=1e-12):
    """Resuelve A*x=b mediante eliminación de Gauss-Jordan."""
    rows, cols = my_matrix_shape(A)
    my_validate_vector(b, "b")
    if rows != cols:
        raise ValueError("La matriz de coeficientes debe ser cuadrada.")
    if len(b) != rows:
        raise ValueError("b debe tener un elemento por cada fila de la matriz.")
    M = [list(A[i]) + [b[i]] for i in range(rows)]
    for col in range(rows):
        pivot = col
        for r in range(col + 1, rows):
            if my_abs(M[r][col]) > my_abs(M[pivot][col]):
                pivot = r
        if my_abs(M[pivot][col]) < tolerance:
            raise ValueError("El sistema es singular o no tiene una solución única.")
        M[col], M[pivot] = M[pivot], M[col]
        divisor = M[col][col]
        for j in range(col, rows + 1):
            M[col][j] /= divisor
        for r in range(rows):
            if r != col:
                factor = M[r][col]
                for j in range(col, rows + 1):
                    M[r][j] -= factor * M[col][j]
    return [M[i][rows] for i in range(rows)]


# -------------------- Apartado 1: calibración --------------------

def my_calibrate_acceleration(M, voltage):
    """Resuelve el sistema M*a=voltage."""
    return my_solve_linear_system(M, voltage)


# -------------------- Apartado 2: regresión lineal --------------------

def my_linear_regression(x, y):
    """Ajusta y=m*x+b por mínimos cuadrados y devuelve pendiente e intercepto."""
    my_validate_vector(x, "x")
    my_validate_vector(y, "y")
    if len(x) != len(y) or len(x) < 2:
        raise ValueError("x e y deben tener la misma longitud y al menos 2 datos.")
    n = len(x)
    sx = sy = sx2 = sxy = 0.0
    for i in range(n):
        sx += x[i]
        sy += y[i]
        sx2 += x[i] * x[i]
        sxy += x[i] * y[i]
    denominator = n * sx2 - sx * sx
    if my_abs(denominator) < 1e-12:
        raise ValueError("No se puede calcular la regresión si todos los valores de x son iguales.")
    slope = (n * sxy - sx * sy) / denominator
    intercept = (sy - slope * sx) / n
    return slope, intercept


# -------------------- Apartado 3: interpolación lineal --------------------

def my_linear_interpolation(x0, x1, y0, y1, x):
    if x1 == x0:
        raise ValueError("x0 y x1 deben ser distintos.")
    return y0 + (y1 - y0) * (x - x0) / (x1 - x0)


def my_interpolate_table(x_data, y_data, x):
    my_validate_vector(x_data, "x_data")
    my_validate_vector(y_data, "y_data")
    if len(x_data) != len(y_data) or len(x_data) < 2:
        raise ValueError("x_data e y_data deben tener la misma longitud, de al menos 2.")
    if x < x_data[0] or x > x_data[-1]:
        raise ValueError("El valor solicitado está fuera del intervalo de la tabla.")
    for i in range(len(x_data) - 1):
        if x_data[i] <= x <= x_data[i + 1]:
            return my_linear_interpolation(
                x_data[i], x_data[i + 1], y_data[i], y_data[i + 1], x
            )
    return y_data[-1]


# -------------------- Apartado 4: derivación numérica --------------------

def my_numerical_derivative(t, y):
    """Diferencias hacia delante, centradas y hacia atrás según el punto."""
    my_validate_vector(t, "t")
    my_validate_vector(y, "y")
    if len(t) != len(y) or len(t) < 2:
        raise ValueError("t e y deben tener la misma longitud, de al menos 2.")
    n = len(t)
    d = [0.0] * n
    if t[1] == t[0]:
        raise ValueError("Los valores de tiempo deben ser distintos.")
    d[0] = (y[1] - y[0]) / (t[1] - t[0])
    for i in range(1, n - 1):
        if t[i + 1] == t[i - 1]:
            raise ValueError("Los valores de tiempo deben ser distintos.")
        d[i] = (y[i + 1] - y[i - 1]) / (t[i + 1] - t[i - 1])
    if t[-1] == t[-2]:
        raise ValueError("Los valores de tiempo deben ser distintos.")
    d[-1] = (y[-1] - y[-2]) / (t[-1] - t[-2])
    return d


def my_speed_magnitude(vx, vy):
    my_validate_vector(vx, "vx")
    my_validate_vector(vy, "vy")
    if len(vx) != len(vy):
        raise ValueError("vx y vy deben tener la misma longitud.")
    return [my_sqrt(vx[i]**2 + vy[i]**2) for i in range(len(vx))]


# -------------------- Apartado 5: integración numérica --------------------

def my_trapezoidal_integral(t, f):
    """Integra mediante trapecios; permite intervalos de tiempo no uniformes."""
    my_validate_vector(t, "t")
    my_validate_vector(f, "f")
    if len(t) != len(f) or len(t) < 2:
        raise ValueError("t y f deben tener la misma longitud, de al menos 2.")
    integral = 0.0
    for i in range(len(t) - 1):
        dt = t[i + 1] - t[i]
        if dt <= 0:
            raise ValueError("Los valores de tiempo deben ser estrictamente crecientes.")
        integral += 0.5 * (f[i] + f[i + 1]) * dt
    return integral


def my_simpson_integral_uniform(t, f):
    """Regla compuesta de Simpson para pasos uniformes; puede terminar con trapecios."""
    my_validate_vector(t, "t")
    my_validate_vector(f, "f")
    if len(t) != len(f) or len(t) < 2:
        raise ValueError("t y f deben tener la misma longitud, de al menos 2.")
    h = t[1] - t[0]
    if h <= 0:
        raise ValueError("Los valores de tiempo deben ser crecientes.")
    for i in range(1, len(t) - 1):
        if my_abs((t[i + 1] - t[i]) - h) > 1e-9:
            raise ValueError("La regla de Simpson requiere pasos de tiempo uniformes.")
    intervals = len(t) - 1
    if intervals == 1:
        return my_trapezoidal_integral(t, f)
    n_simpson = intervals if intervals % 2 == 0 else intervals - 1
    result = 0.0
    if n_simpson >= 2:
        total = f[0] + f[n_simpson]
        for i in range(1, n_simpson):
            total += (4 if i % 2 == 1 else 2) * f[i]
        result = h * total / 3
    if n_simpson < intervals:
        result += 0.5 * (f[-2] + f[-1]) * (t[-1] - t[-2])
    return result


def my_drag_work(t, density, cda, speed):
    """Calcula el trabajo del rozamiento: integral(0.5*rho*CdA*v^3 dt)."""
    my_validate_vector(t, "t")
    my_validate_vector(speed, "speed")
    if len(t) != len(speed):
        raise ValueError("t y speed deben tener la misma longitud.")
    if isinstance(density, (int, float)):
        rho = [density] * len(t)
    else:
        my_validate_vector(density, "density")
        if len(density) != len(t):
            raise ValueError("La densidad debe ser constante o tener un valor para cada instante.")
        rho = density
    power = [0.5 * rho[i] * cda * speed[i]**3 for i in range(len(t))]
    return my_trapezoidal_integral(t, power)


# -------------------- Apartado 6: cálculo del impacto --------------------

def my_exponential(x, tolerance=1e-14, max_iter=200):
    """Calcula e^x mediante Taylor y reducción del argumento."""
    k = 0
    reduced = x
    while my_abs(reduced) > 0.5:
        reduced /= 2
        k += 1
    term = total = 1.0
    for n in range(1, max_iter + 1):
        term *= reduced / n
        total += term
        if my_abs(term) < tolerance:
            break
    for _ in range(k):
        total *= total
    return total


def my_probe_height(t):
    """Modelo de altura: y=400-35(t-5)-150e^(-0.2(t-5))."""
    exponent = -0.2 * (t - 5)
    return 400 - 35 * (t - 5) - 150 * my_exponential(exponent)


def my_bisection(function, a, b, tolerance=1e-8, max_iter=200):
    """Encuentra una raíz si la función cambia de signo entre a y b."""
    fa = function(a)
    fb = function(b)
    if fa == 0:
        return a
    if fb == 0:
        return b
    if fa * fb > 0:
        raise ValueError("La bisección requiere un cambio de signo en [a,b].")
    for _ in range(max_iter):
        midpoint = (a + b) / 2
        fm = function(midpoint)
        if my_abs(fm) < tolerance or (b - a) / 2 < tolerance:
            return midpoint
        if fa * fm < 0:
            b = midpoint
            fb = fm
        else:
            a = midpoint
            fa = fm
    return (a + b) / 2


def my_function_derivative(function, x, h=1e-5):
    """Derivada centrada: f'(x) ~= [f(x+h)-f(x-h)]/(2h)."""
    if h <= 0:
        raise ValueError("h debe ser positivo.")
    return (function(x + h) - function(x - h)) / (2 * h)


def my_newton_raphson(function, x0, tolerance=1e-8, max_iter=100):
    """Encuentra una raíz mediante Newton-Raphson y derivada numérica."""
    x = x0
    for _ in range(max_iter):
        fx = function(x)
        if my_abs(fx) < tolerance:
            return x
        dfx = my_function_derivative(function, x)
        if my_abs(dfx) < 1e-14:
            raise ValueError("La derivada es demasiado cercana a cero.")
        next_x = x - fx / dfx
        if my_abs(next_x - x) < tolerance:
            return next_x
        x = next_x
    raise ValueError("El método de Newton-Raphson no ha convergido.")


# -------------------- Formato de resultados y pruebas rápidas --------------------

def my_format_vector(v, decimals=6):
    my_validate_vector(v)
    return "[" + ", ".join(format(x, "." + str(decimals) + "f") for x in v) + "]"


def my_format_matrix(A, decimals=6):
    my_validate_matrix(A)
    return "\n".join(
        "[ " + "  ".join(format(x, "." + str(decimals) + "f") for x in row) + " ]"
        for row in A
    )


if __name__ == "__main__":
    print("Producto escalar =", my_dot_product([1, 2], [3, 4]))
    print("Producto matriz-vector =", my_matrix_vector_product([[1, 2], [3, 4]], [5, 6]))
    print("Solución del sistema =", my_solve_linear_system([[2, 1], [1, 3]], [5, 6]))
    print("Tiempo de impacto =", my_bisection(my_probe_height, 5, 20))
