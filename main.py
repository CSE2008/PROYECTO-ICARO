"""PROYECTO ÍCARO | Ejecución ordenada de los apartados 1 al 6.

calcular_resultados: realiza los cálculos, sin abrir ventanas.
main: presenta los resultados en el mismo orden y abre la interfaz.
"""
import matplotlib.pyplot as plt

# APARTADO 1 | Datos y función de calibración
from datos import M_calib, V_medido
from calibracion import calcular_aceleracion

# APARTADO 2 | Datos y funciones del ajuste aerodinámico
from datos import q_tunel, F_drag_tunel
from aerodinamica import ajustar_resistencia, comprobar_ajuste

# APARTADO 3 | Datos y función de interpolación atmosférica
from datos import altitudes_isa, densidades_isa, altura_apogeo
from atmosfera import interpolar_densidad

# APARTADO 4 | Datos y función de cinemática
from datos import t_tel, x_tel, y_tel
from cinematica import calcular_velocidades

# APARTADO 5 | Funciones de energía e interpretación
from energia import calcular_energia, interpretar_energia

# APARTADO 6 | Función de predicción del impacto
from impacto import calculate_impact

# COMÚN | Ventana de los seis apartados
from interfaz import mostrar_proyecto
from validaciones import validar_todo


def calcular_resultados():
    """Calcula del apartado 1 al 6 y devuelve sus resultados, o None si falla."""

    # ========================================================================
    # APARTADO 1 | Calibración
    # ========================================================================
    aceleracion = calcular_aceleracion(M_calib, V_medido)
    if aceleracion is None:
        print('ERROR en el apartado 1: no se pudo calcular la aceleracion.')
        return None

    # ========================================================================
    # APARTADO 2 | Coeficiente aerodinámico y comprobación del ajuste
    # ========================================================================
    k = ajustar_resistencia(q_tunel, F_drag_tunel)
    if k is None:
        print('ERROR en el apartado 2: no se pudo calcular el coeficiente.')
        return None
    ajuste = comprobar_ajuste(q_tunel, F_drag_tunel, k)
    if ajuste is None:
        print('ERROR en el apartado 2: no se pudo comprobar el ajuste.')
        return None

    # ========================================================================
    # APARTADO 3 | Densidad en el apogeo
    # ========================================================================
    rho = interpolar_densidad(altitudes_isa, densidades_isa, altura_apogeo)
    if rho is None:
        print('ERROR en el apartado 3: no se pudo calcular la densidad.')
        return None

    # ========================================================================
    # APARTADO 4 | Componentes y módulo de la velocidad
    # ========================================================================
    velocidades = calcular_velocidades(t_tel, x_tel, y_tel)
    if velocidades is None:
        print('ERROR en el apartado 4: no se pudieron calcular las velocidades.')
        return None

    # ========================================================================
    # APARTADO 5 | Energía: utiliza resultados de los apartados 2, 3 y 4
    # ========================================================================
    energia = calcular_energia(t_tel, velocidades[2], rho, k)
    if energia is None:
        print('ERROR en el apartado 5: no se pudo calcular la energia.')
        return None

    # ========================================================================
    # APARTADO 6 | Instante de impacto
    # ========================================================================
    impacto = calculate_impact()
    if impacto is None:
        print('ERROR en el apartado 6: no se pudo calcular el impacto.')
        return None

    # COMÚN | Reunir los resultados en el mismo orden para la interfaz.
    return {
        'aceleracion': aceleracion,  # Apartado 1
        'k': k,                     # Apartado 2
        'ajuste': ajuste,           # Apartado 2
        'rho': rho,                 # Apartado 3
        'velocidades': velocidades, # Apartado 4
        'energia': energia,         # Apartado 5
        'impacto': impacto          # Apartado 6
    }


def main():
    """Valida, muestra los resultados y abre las gráficas."""
    if not validar_todo():
        print("Hay errores en las validaciones. Revisadlos antes de continuar.")
        return

    resultados = calcular_resultados()
    resultados = calcular_resultados()
    if resultados is None:
        return

    print('PROYECTO ICARO')

    # APARTADO 1 | Resultados de calibración
    print('\nAPARTADO 1: CALIBRACION')
    for nombre, valor in zip(['x', 'y', 'z'], resultados['aceleracion']):
        print(f'Aceleracion {nombre}: {valor:.5f} m/s²')

    # APARTADO 2 | Resultados del ajuste
    print('\nAPARTADO 2: AERODINAMICA')
    print(f"K = C_D A: {resultados['k']:.8f} m²")
    print(f"Error cuadratico medio (raiz): {resultados['ajuste']['rmse']:.5f} N")

    # APARTADO 3 | Resultado de interpolación
    print('\nAPARTADO 3: ATMOSFERA')
    print(f"Densidad a {altura_apogeo:g} m: {resultados['rho']:.5f} kg/m³")

    # APARTADO 4 | Resultados de cinemática
    print('\nAPARTADO 4: CINEMATICA')
    print(f"Rapidez inicial: {resultados['velocidades'][2][0]:.5f} m/s")
    print(f"Rapidez final: {resultados['velocidades'][2][-1]:.5f} m/s")

    # APARTADO 5 | Resultado e interpretación de la energía
    print('\nAPARTADO 5: ENERGIA')
    print(interpretar_energia(
        resultados['energia'][1], resultados['energia'][0],
        altura_apogeo, (t_tel[0], t_tel[-1])
    ))

    # APARTADO 6 | Resultado de predicción del impacto
    print('\nAPARTADO 6: IMPACTO')
    print(f"Tiempo de impacto: {resultados['impacto']['impact_time']:.8f} s")

    # COMÚN | Abrir la interfaz después de presentar todos los resultados.
    figura = mostrar_proyecto(resultados)
    plt.show()
    return figura


if __name__ == '__main__':
    main()
