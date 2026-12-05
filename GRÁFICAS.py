# ==================================
# 6. GRAFICA PREDICCION DE IMPACTO
# ==================================


import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, Button

from formulas import (
    my_add,
    my_subtract,
    my_multiply,
    my_divide,
    my_abs,
    my_exp
)


# ==========================================
# 1. MODELO MATEMATICO DE ALTURA
# ==========================================

def calcular_altura(t, coeficiente_descenso):

    tiempo = my_subtract(t, 5)

    termino_lineal = my_multiply(
        coeficiente_descenso, tiempo
    )

    exponente = my_multiply(-0.2, tiempo)
    exponencial = my_exp(exponente)

    termino_exponencial = my_multiply(
        150, exponencial
    )

    altura = my_subtract(
        my_subtract(400, termino_lineal),
        termino_exponencial
    )

    return altura


# ==========================================
# 2. METODO DE BISECCION
# ==========================================

def buscar_impacto(a, b, coeficiente_descenso):

    fa = calcular_altura(a, coeficiente_descenso)
    fb = calcular_altura(b, coeficiente_descenso)

    if fa * fb > 0:
        raise ValueError("El intervalo no contiene la raiz")

    tolerancia = 1e-8
    max_iteraciones = 100

    iteraciones = 0

    while iteraciones < max_iteraciones:

        medio = my_divide(my_add(a, b), 2)

        fm = calcular_altura(
            medio, coeficiente_descenso
        )

        iteraciones = iteraciones + 1

        if my_abs(fm) < tolerancia:
            return medio, iteraciones

        if my_abs(my_subtract(b, a)) < tolerancia:
            return medio, iteraciones

        if fa * fm < 0:
            b = medio
            fb = fm
        else:
            a = medio
            fa = fm

    return medio, iteraciones


# ==========================================
# 3. GENERACION DE DATOS PARA LA GRAFICA
# ==========================================

def generar_datos(coeficiente_descenso):

    tiempos = []
    alturas = []

    inicio = 5
    final = 30
    numero_puntos = 200

    paso = my_divide(
        my_subtract(final, inicio),
        numero_puntos - 1
    )

    for i in range(numero_puntos):

        tiempo = my_add(
            inicio,
            my_multiply(i, paso)
        )

        altura = calcular_altura(
            tiempo, coeficiente_descenso
        )

        tiempos.append(tiempo)
        alturas.append(altura)

    return tiempos, alturas


# ==========================================
# 4. CONFIGURACION DE LA INTERFAZ
# ==========================================

def mostrar_interfaz():

    # Valor inicial del coeficiente
    coeficiente_inicial = 35.0

    # Calculo inicial del impacto
    tiempo_impacto, iteraciones = buscar_impacto(
        5, 30, coeficiente_inicial
    )

    altura_impacto = calcular_altura(
        tiempo_impacto, coeficiente_inicial
    )

    # Datos iniciales de la trayectoria
    tiempos, alturas = generar_datos(
        coeficiente_inicial
    )

    # Creamos la ventana
    fig, ax = plt.subplots(figsize=(11, 7))

    plt.subplots_adjust(
        bottom=0.25,
        right=0.78
    )

    # Titulo y etiquetas
    ax.set_title(
        "APARTADO 6: PREDICCION DEL IMPACTO",
        fontsize=14
    )

    ax.set_xlabel("Tiempo (s)")
    ax.set_ylabel("Altura (m)")

    ax.grid(True)

    # Dibujamos la trayectoria
    linea, = ax.plot(
        tiempos,
        alturas,
        label="Trayectoria de la sonda"
    )

    # Linea del suelo
    ax.axhline(
        y=0,
        color="black",
        linestyle="--",
        label="Suelo"
    )

    # Punto de impacto
    punto, = ax.plot(
        [tiempo_impacto],
        [altura_impacto],
        "ro",
        label="Punto de impacto"
    )

    # Linea vertical del impacto
    linea_impacto = ax.axvline(
        x=tiempo_impacto,
        color="red",
        linestyle=":"
    )

    ax.legend(loc="upper left")

    # Cuadro de resultados
    texto_resultados = ax.text(
        1.03,
        0.85,
        "",
        transform=ax.transAxes,
        verticalalignment="top",
        fontsize=10,
        bbox=dict(
            facecolor="white",
            edgecolor="gray",
            alpha=0.9
        )
    )

    # ======================================
    # 5. SLIDER PARA MODIFICAR EL COEFICIENTE
    # ======================================

    eje_slider = plt.axes([0.20, 0.12, 0.55, 0.04])

    slider = Slider(
        ax=eje_slider,
        label="Coeficiente de descenso",
        valmin=25,
        valmax=45,
        valinit=coeficiente_inicial,
        valstep=0.5
    )

    # ======================================
    # 6. ACTUALIZACION DE LA INTERFAZ
    # ======================================

    def actualizar(valor):

        coeficiente = slider.val

        # Recalculamos la trayectoria
        nuevos_tiempos, nuevas_alturas = generar_datos(
            coeficiente
        )

        linea.set_data(
            nuevos_tiempos,
            nuevas_alturas
        )

        # Recalculamos el instante de impacto
        nuevo_impacto, nuevas_iteraciones = buscar_impacto(
            5, 30, coeficiente
        )

        nueva_altura = calcular_altura(
            nuevo_impacto, coeficiente
        )

        # Actualizamos el punto y la linea de impacto
        punto.set_data(
            [nuevo_impacto],
            [nueva_altura]
        )

        linea_impacto.set_xdata(
            [nuevo_impacto, nuevo_impacto]
        )

        # Actualizamos el cuadro de resultados
        texto_resultados.set_text(
            "RESULTADOS\n\n"
            f"Coeficiente: {coeficiente:.2f}\n\n"
            f"Impacto: {nuevo_impacto:.6f} s\n\n"
            f"Altura final: {nueva_altura:.8f} m\n\n"
            f"Iteraciones: {nuevas_iteraciones}\n\n"
            "La sonda alcanza el suelo\n"
            "cuando su altura es cero."
        )

        # Ajustamos los limites de la grafica
        ax.set_xlim(5, 30)

        ax.set_ylim(
            min(nuevas_alturas) - 30,
            max(nuevas_alturas) + 30
        )

        fig.canvas.draw_idle()

    # Conectamos el slider con la funcion
    slider.on_changed(actualizar)

    # Mostramos los resultados iniciales
    actualizar(coeficiente_inicial)

    plt.show()


# ==========================================
# 7. EJECUCION
# ==========================================

if __name__ == "__main__":
    mostrar_interfaz()

