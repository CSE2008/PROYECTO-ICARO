"""Graficas y controles de todos los apartados en una unica ventana."""
import matplotlib.pyplot as plt
from matplotlib.widgets import RadioButtons, Slider
from datos import (q_tunel, F_drag_tunel, altitudes_isa, densidades_isa,
                   altura_apogeo, COEFICIENTE_DESCENSO, t_tel)
from energia import interpretar_energia
from atmosfera import interpolar_densidad
from impacto import calculate_impact, generate_trajectory_data


def mostrar_proyecto(resultados):
    """COMÚN: recibe el diccionario de main y devuelve una figura con controles.

    Vistas activas: los seis apartados del proyecto.
    """
    figura = plt.figure(figsize=(12, 7))
    eje = figura.add_axes([0.34, 0.30, 0.62, 0.61])
    eje_menu = figura.add_axes([0.02, 0.42, 0.21, 0.40])
    etiquetas = ['1. Calibracion', '2. Aerodinamica', '3. Atmosfera',
                 '4. Cinematica', '5. Energia', '6. Impacto']
    menu = RadioButtons(eje_menu, etiquetas)
    eje_menu.set_title('PROYECTO ICARO', fontsize=12)
    eje_texto = figura.add_axes([0.29, 0.14, 0.67, 0.09])
    eje_texto.set_axis_off()
    texto = eje_texto.text(0, 1, '', fontsize=10, va='top', transform=eje_texto.transAxes)
    # APARTADO 3 | Control de altitud
    eje_altura = figura.add_axes([0.41, 0.07, 0.49, 0.035])
    # APARTADO 6 | Control del coeficiente de descenso
    eje_descenso = figura.add_axes([0.41, 0.07, 0.49, 0.035])
    deslizador_altura = Slider(eje_altura, 'Altitud (m)', float(altitudes_isa[0]), float(altitudes_isa[-1]),
                              valinit=altura_apogeo, valfmt='%.1f')
    deslizador_impacto = Slider(eje_descenso, 'Coef. descenso (m/s)', 25, 45,
                               valinit=COEFICIENTE_DESCENSO, valfmt='%.1f')
    estado = {'apartado': 1}

    def dibujar(_=None):
        apartado = estado['apartado']
        eje.clear()
        eje_altura.set_visible(apartado == 3)
        eje_descenso.set_visible(apartado == 6)
        deslizador_altura.set_active(apartado == 3)
        deslizador_impacto.set_active(apartado == 6)
        eje.set_title(etiquetas[apartado - 1])
        eje.grid(True, alpha=0.3)
        eje.set_axisbelow(True)
        # APARTADO 1 | Barras de aceleración
        if apartado == 1:
            valores = resultados['aceleracion']
            eje.bar(['x', 'y', 'z'], valores, color=['steelblue', 'orange', 'seagreen'])
            eje.axhline(0, color='black', linewidth=1)
            eje.set_ylabel('Aceleracion (m/s²)')
            eje.set_xlabel('Eje del sensor')
            texto.set_text(f'ax = {valores[0]:.5f} | ay = {valores[1]:.5f} | az = {valores[2]:.5f} m/s²\n'
                           'Mayor magnitud en z; y negativa. La orientacion del sensor no esta especificada.')
        # APARTADO 2 | Datos y recta del ajuste
        elif apartado == 2:
            k = resultados['k']
            eje.plot(q_tunel, F_drag_tunel, 'ko', label='Datos del tunel')
            eje.plot([0, q_tunel[-1]], [0, k * q_tunel[-1]], label='Ajuste F = K q')
            eje.set_xlabel('Presion dinamica q (Pa)')
            eje.set_ylabel('Resistencia F (N)')
            eje.legend()
            texto.set_text(f"K = C_D A = {k:.8f} m² | RMSE = {resultados['ajuste']['rmse']:.5f} N\n"
                           'Ajuste proporcional por minimos cuadrados: la recta pasa por el origen.')
        # APARTADO 3 | Curva y marcador de densidad
        elif apartado == 3:
            altura = float(deslizador_altura.val)
            rho = interpolar_densidad(altitudes_isa, densidades_isa, altura)
            eje.plot(altitudes_isa, densidades_isa, '-o', label='Tabla e interpolacion lineal')
            eje.plot([altura], [rho], 'ro', label='Altura seleccionada')
            eje.set_xlabel('Altitud (m)')
            eje.set_ylabel('Densidad (kg/m³)')
            eje.legend()
            texto.set_text(f'Altitud: {altura:.1f} m | Densidad: {rho:.5f} kg/m³\n'
                           f"Resultado del guion: rho(405) = {resultados['rho']:.5f} kg/m³")
        # APARTADO 4 | Componentes y módulo de la velocidad
        elif apartado == 4:
            vx, vy, rapidez = resultados['velocidades']
            eje.plot(t_tel, vx, '-o', label='vx')
            eje.plot(t_tel, vy, '-o', label='vy')
            eje.plot(t_tel, rapidez, '--', label='Rapidez')
            eje.axhline(0, color='black', linewidth=1)
            eje.set_xlabel('Tiempo (s)')
            eje.set_ylabel('Velocidad (m/s)')
            eje.legend()
            texto.set_text(f'Rapidez inicial: {rapidez[0]:.3f} m/s | Final: {rapidez[-1]:.3f} m/s\n'
                           'La componente vertical cambia de signo al pasar del ascenso al descenso.')
        # APARTADO 5 | Potencia y área de integración
        elif apartado == 5:
            potencia, energia_total = resultados['energia']
            potencia_kw = [float(valor) / 1000 for valor in potencia]
            eje.plot(t_tel, potencia_kw, '-o', color='steelblue', label='Potencia disipada')
            eje.fill_between(t_tel, potencia_kw, 0, alpha=0.25, color='steelblue', label='Energia: area bajo la curva')
            eje.set_xlabel('Tiempo (s)')
            eje.set_ylabel('Potencia disipada (kW)')
            eje.legend()
            texto.set_text(interpretar_energia(energia_total, potencia, altura_apogeo,
                                               (t_tel[0], t_tel[-1])))
        # APARTADO 6 | Altura e impacto
        elif apartado == 6:
            coeficiente = float(deslizador_impacto.val)
            if coeficiente == COEFICIENTE_DESCENSO:
                impacto = resultados['impacto']
            else:
                impacto = calculate_impact(5.01, 30, coeficiente_descenso=coeficiente)
            trayectoria = generate_trajectory_data(coeficiente_descenso=coeficiente)
            if impacto is None or trayectoria is None:
                texto.set_text('No se pudo calcular el impacto para estos parametros.')
            else:
                eje.plot(*trayectoria, label='Modelo de altura (t > 5 s)')
                eje.axhline(0, color='black', linewidth=1)
                eje.plot([impacto['impact_time']], [0], 'ro', label='Impacto')
                eje.set_xlabel('Tiempo (s)')
                eje.set_ylabel('Altura (m)')
                eje.legend()
                texto.set_text(f"Impacto: {impacto['impact_time']:.8f} s | Residuo: {impacto['residual']:.2e} m\n"
                               f"Coeficiente: {coeficiente:.1f} m/s | Guion (35 m/s): {resultados['impacto']['impact_time']:.8f} s\n"
                               'La prolongacion bajo el suelo es solo matematica; el descenso termina en el impacto.')
        figura.canvas.draw_idle()

    def seleccionar(etiqueta):
        estado['apartado'] = etiquetas.index(etiqueta) + 1
        dibujar()

    menu.on_clicked(seleccionar)
    deslizador_altura.on_changed(dibujar)
    deslizador_impacto.on_changed(dibujar)
    # Mantener referencias evita que los controles dejen de responder.
    figura.menu = menu
    figura.deslizador_altura = deslizador_altura
    figura.deslizador_impacto = deslizador_impacto
    figura.eje_resultados = eje
    figura.texto_resultados = texto
    dibujar()
    return figura
