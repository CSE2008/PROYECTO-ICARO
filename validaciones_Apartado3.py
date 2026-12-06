from formulas_Apartados_1_3 import Lagrange_polynomials
from atmosfera import interpolar_densidad
from datos import altitudes_isa, densidades_isa


def validar_apartado3():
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


if __name__ == '__main__':
    validar_apartado3()
