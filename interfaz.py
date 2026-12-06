import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, RadioButtons
from atmosfera import interpolar_densidad


def mostrar_proyecto(aceleracion, altitudes, densidades, altura_inicial):
    # Una sola ventana: el menu permite cambiar entre apartados.
    figura, eje = plt.subplots(figsize=(11, 7))
    figura.subplots_adjust(left=0.30, right=0.95, bottom=0.32, top=0.90)
    eje_menu = figura.add_axes([0.025, 0.63, 0.22, 0.17])
    menu = RadioButtons(eje_menu, ['1. Calibracion', '3. Atmosfera'])
    eje_deslizador = figura.add_axes([0.40, 0.10, 0.48, 0.04])
    deslizador = Slider(eje_deslizador, 'Altitud (m)', float(altitudes[0]),
                       float(altitudes[-1]), valinit=float(altura_inicial), valfmt='%.1f')
    texto = figura.text(0.30, 0.20, '', fontsize=10)
    punto = None

    def actualizar(altura):
        if menu.value_selected != '3. Atmosfera' or punto is None:
            return
        densidad = interpolar_densidad(altitudes, densidades, float(altura))
        if densidad is None:
            return
        punto.set_data([altura], [densidad])
        texto.set_text(f'Altitud seleccionada: {altura:.1f} m\n'
                       f'Densidad interpolada: {densidad:.5f} kg/m³')
        figura.canvas.draw_idle()

    def cambiar_vista(opcion):
        nonlocal punto
        eje.clear()
        punto = None
        es_atmosfera = opcion == '3. Atmosfera'
        eje_deslizador.set_visible(es_atmosfera)
        deslizador.set_active(es_atmosfera)
        if not es_atmosfera:
            eje.bar(['x', 'y', 'z'], aceleracion,
                    color=['steelblue', 'orange', 'seagreen'])
            eje.axhline(0, color='black', linewidth=1)
            eje.set_title('Apartado 1. Aceleracion del sensor')
            eje.set_xlabel('Eje del sensor')
            eje.set_ylabel('Aceleracion (m/s²)')
            for i in range(3):
                eje.annotate(f'{aceleracion[i]:.2f}', (i, aceleracion[i]),
                             xytext=(0, 5 if aceleracion[i] >= 0 else -15),
                             textcoords='offset points', ha='center')
            eje.margins(y=0.20)
            texto.set_text('Para los datos del guion: mayor magnitud en z; componente y negativa.\n'
                           'Los ejes son los del sensor; z no implica necesariamente vertical.')
        else:
            eje.plot(altitudes, densidades, 'o-', color='steelblue',
                     label='Datos ISA e interpolacion lineal')
            punto, = eje.plot([], [], 'o', color='red', markersize=9,
                             label='Altura seleccionada')
            eje.set_title('Apartado 3. Modelo atmosferico local')
            eje.set_xlabel('Altitud (m)')
            eje.set_ylabel('Densidad (kg/m³)')
            eje.legend()
            actualizar(deslizador.val)
        eje.grid(alpha=0.3)
        eje.set_axisbelow(True)
        figura.canvas.draw_idle()

    menu.on_clicked(cambiar_vista)
    deslizador.on_changed(actualizar)
    cambiar_vista('1. Calibracion')
    # Mantener referencias evita perder la interactividad.
    figura.menu = menu
    figura.deslizador = deslizador
    return figura
