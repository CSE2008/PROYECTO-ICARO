import matplotlib.pyplot as plt
from datos import M_calib, V_medido, altitudes_isa, densidades_isa, altura_apogeo
from calibracion import calcular_aceleracion
from atmosfera import interpolar_densidad
from interfaz import mostrar_proyecto


def main():
    aceleracion = calcular_aceleracion(M_calib, V_medido)
    densidad_apogeo = interpolar_densidad(altitudes_isa, densidades_isa, altura_apogeo)
    if aceleracion is None or densidad_apogeo is None:
        print('No se puede mostrar la interfaz: revisa los datos de entrada.')
        return
    ax, ay, az = aceleracion
    print('APARTADO 1: CALIBRACION')
    print(f'Aceleracion en x: {ax:.2f} m/s²')
    print(f'Aceleracion en y: {ay:.2f} m/s²')
    print(f'Aceleracion en z: {az:.2f} m/s²')
    print('Para estos datos: mayor magnitud en z; componente y negativa.')
    print('\nAPARTADO 3: MODELO ATMOSFERICO')
    print(f'Altitud del apogeo: {altura_apogeo:.0f} m')
    print(f'Densidad interpolada: {densidad_apogeo:.5f} kg/m³')
    print('La densidad esta entre los valores tabulados a 0 y 500 m.')
    figura = mostrar_proyecto(aceleracion, altitudes_isa, densidades_isa, altura_apogeo)
    plt.show()


if __name__ == '__main__':
    main()
