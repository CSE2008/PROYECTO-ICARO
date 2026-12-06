from formulas_Apartados_1_3 import gauss_elimination_scaled

def calcular_aceleracion(matriz, voltajes):
    aceleracion = gauss_elimination_scaled(matriz,voltajes)
    return aceleracion