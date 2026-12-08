"""Punto de entrada: calcula los resultados y abre la interfaz comun."""
from datos import M_calib, V_medido, q_tunel, F_drag_tunel
from datos import altitudes_isa, densidades_isa, altura_apogeo
from calibracion import calcular_aceleracion
from aerodinamica import ajustar_resistencia, comprobar_ajuste
from atmosfera import interpolar_densidad
from impacto import calculate_impact
from cinematica import calcular_velocidades
from energia import calcular_energia, interpretar_energia
from datos import t_tel, x_tel, y_tel


def calcular_resultados():
    """COMÚN: reúne los resultados de los seis apartados; devuelve dict o None."""
    # APARTADO 1 | Calibración
    aceleracion = calcular_aceleracion(M_calib, V_medido)
    # APARTADO 2 | Ajuste aerodinámico
    k = ajustar_resistencia(q_tunel, F_drag_tunel)
    # APARTADO 3 | Densidad en el apogeo
    rho = interpolar_densidad(altitudes_isa, densidades_isa, altura_apogeo)
    # APARTADO 6 | Instante de impacto
    impacto = calculate_impact()
    if aceleracion is None or k is None or rho is None or impacto is None:
        print('ERROR: no se pueden mostrar todos los resultados.')
        return None
    # APARTADO 2 | Calidad del ajuste
    ajuste = comprobar_ajuste(q_tunel, F_drag_tunel, k)
    if ajuste is None:
        print('ERROR: no se pudo comprobar el ajuste.')
        return None
    # APARTADO 4 | Velocidades a partir de posiciones
    velocidades = calcular_velocidades(t_tel, x_tel, y_tel)
    if velocidades is None:
        return None
    # APARTADO 5 | Usa K del 2, rho del 3 y rapidez del 4
    energia = calcular_energia(t_tel, velocidades[2], rho, k)
    if energia is None:
        return None
    return {'velocidades': velocidades, 'energia': energia, 'aceleracion': aceleracion, 'k': k, 'rho': rho,
            'ajuste': ajuste, 'impacto': impacto}


def main():
    """COMÚN: imprime los resultados disponibles y abre una única ventana."""
    resultados = calcular_resultados()
    if resultados is None:
        return
    print('PROYECTO ICARO')
    for nombre, valor in zip(['x', 'y', 'z'], resultados['aceleracion']):
        print(f'Aceleracion {nombre}: {valor:.5f} m/s²')
    print(f"K = C_D A: {resultados['k']:.8f} m²")
    print(f"Densidad a 405 m: {resultados['rho']:.5f} kg/m³")
    print(f"Tiempo de impacto: {resultados['impacto']['impact_time']:.8f} s")
    print(f"Rapidez inicial: {resultados['velocidades'][2][0]:.5f} m/s")
    print(interpretar_energia(resultados['energia'][1], resultados['energia'][0],
                              altura_apogeo, (t_tel[0], t_tel[-1])))
    from interfaz import mostrar_proyecto
    import matplotlib.pyplot as plt
    figura = mostrar_proyecto(resultados)
    plt.show()
    return figura


if __name__ == '__main__':
    main()
