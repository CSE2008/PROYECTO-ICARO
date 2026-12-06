import numpy as np

from formulas_Apartados_1_3 import (
    my_dot_imperative,
    my_matvec_imperative,
    gauss_elimination_scaled,
    scaled_partial_pivoting
)

from datos import M_calib, V_medido


def comprobar_vector(nombre, resultado, esperado):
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


def validar_apartado1():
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


if __name__ == "__main__":
    validar_apartado1()
