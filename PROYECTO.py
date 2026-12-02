#PROYECTO ICARO.
# hay que separar parte grafica de parte fisica de la parte matemática
# debe haber al menos tres ficheros. uno para cada cosa








######################################################
#APARTADO 2:
######################################################
# -*- coding: utf-8 -*-
"""
Misión ÍCARO · Apartado 2: Caracterización aerodinámica (Regresión lineal)

Bibliotecas indispensables utilizadas:
- numpy: única biblioteca para estructuras de arrays y cálculo vectorial
  (justificado en 'Advanced programming.pdf', Cap. 3, y en los datos de partida
  de 'Propuestas de presentaciones orales (4).pdf').
- matplotlib.pyplot: utilizada exclusivamente en la función de visualización
  separada del cálculo, para integrarse en la ventana única de 'interfaz.py'.
"""

import numpy as np
import matplotlib.pyplot as plt


# -----------------------------------------------------------------------------
# Funciones auxiliares definidas explícitamente (estilo 'my_matmul' del curso)
# -----------------------------------------------------------------------------

def my_dot(u, v):
    """
    Calcula el producto escalar entre dos vectores 1D de igual longitud
    mediante operaciones vectorizadas de NumPy (estilo declarativo).

    Parámetros
    ----------
    u : np.ndarray
        Primer vector 1D de dimensión (N,).
    v : np.ndarray
        Segundo vector 1D de dimensión (N,).

    Devuelve
    --------
    float
        Producto escalar sum(u_i * v_i).
    """
    u_arr = np.asarray(u, dtype=float)
    v_arr = np.asarray(v, dtype=float)

    if u_arr.ndim != 1 or v_arr.ndim != 1:
        raise ValueError("my_dot requiere dos arrays unidimensionales (1D).")
    if u_arr.shape[0] != v_arr.shape[0]:
        raise ValueError("Los vectores deben tener la misma longitud.")

    # Producto elemento a elemento (Hadamard) y reducción mediante suma
    return float(np.sum(u_arr * v_arr))


# -----------------------------------------------------------------------------
# Funciones principales del Apartado 2 (cálculo puro, separado de la interfaz)
# -----------------------------------------------------------------------------

def ajustar_resistencia(q_tunel, F_drag_tunel):
    """
    Estima el parámetro geométrico-aerodinámico k = C_D * A mediante ajuste
    por mínimos cuadrados del modelo proporcional que pasa por el origen:
        F_D = (C_D * A) * q = k * q

    A partir de las ecuaciones normales de este modelo:
        d/dk [ sum((F_i - k * q_i)^2) ] = 0  =>  k = sum(q_i * F_i) / sum(q_i^2)

    Parámetros
    ----------
    q_tunel : np.ndarray
        Presiones dinámicas medidas en el túnel de viento [Pa], forma (N,).
    F_drag_tunel : np.ndarray
        Fuerzas de resistencia aerodinámica medidas [N], forma (N,).

    Devuelve
    --------
    float
        Parámetro estimado k = C_D * A en m^2 (con precisión completa IEEE 754).
    """
    q = np.asarray(q_tunel, dtype=float)
    F = np.asarray(F_drag_tunel, dtype=float)

    numerador = my_dot(q, F)      # sum(q_i * F_i)  [Pa * N]
    denominador = my_dot(q, q)    # sum(q_i^2)      [Pa^2]

    if denominador == 0.0:
        raise ValueError("La suma de cuadrados de q_tunel es cero; no se puede ajustar.")

    k = numerador / denominador   # [N / Pa] = [N / (N / m^2)] = [m^2]
    return k


def evaluar_modelo_resistencia(q, k):
    """
    Evalúa la fuerza de resistencia aerodinámica ajustada F_D(q) = k * q.

    Parámetros
    ----------
    q : np.ndarray o float
        Presión dinámica [Pa].
    k : float
        Parámetro aerodinámico C_D * A [m^2].

    Devuelve
    --------
    np.ndarray o float
        Fuerza de resistencia estimada [N].
    """
    return k * np.asarray(q, dtype=float)


def comprobar_ajuste(q_tunel, F_drag_tunel, k):
    """
    Verifica matemáticamente el ajuste por mínimos cuadrados calculando:
    - Fuerzas ajustadas F_ajust = k * q_tunel
    - Residuos r = F_drag_tunel - F_ajust
    - Condición de ortogonalidad: sum(q_i * r_i) ~ 0
    - Error cuadrático medio (RMSE) en Newtons

    Parámetros
    ----------
    q_tunel : np.ndarray
        Presiones dinámicas [Pa].
    F_drag_tunel : np.ndarray
        Fuerzas medidas [N].
    k : float
        Parámetro estimado C_D * A [m^2].

    Devuelve
    --------
    dict
        Diccionario con 'F_ajust', 'residuos', 'ortogonalidad' y 'rmse'.
    """
    q = np.asarray(q_tunel, dtype=float)
    F = np.asarray(F_drag_tunel, dtype=float)

    F_ajust = evaluar_modelo_resistencia(q, k)
    residuos = F - F_ajust
    ortogonalidad = my_dot(q, residuos)
    rmse = float(np.sqrt(np.mean(residuos ** 2)))

    return {
        "F_ajust": F_ajust,
        "residuos": residuos,
        "ortogonalidad": ortogonalidad,
        "rmse": rmse,
    }


# -----------------------------------------------------------------------------
# Propuesta de visualización (compatible con la ventana única de interfaz.py)
# -----------------------------------------------------------------------------

def dibujar_apartado_2(ax, q_tunel, F_drag_tunel, k):
    """
    Dibuja en el eje 'ax' los puntos experimentales del túnel de viento y la
    recta ajustada pasando por el origen, junto con el texto del resultado.

    Parámetros
    ----------
    ax : matplotlib.axes.Axes
        Eje principal de la ventana única del dashboard.
    q_tunel : np.ndarray
        Presiones dinámicas medidas [Pa].
    F_drag_tunel : np.ndarray
        Fuerzas de resistencia medidas [N].
    k : float
        Parámetro estimado C_D * A [m^2].
    """
    ax.clear()

    # Generamos una malla desde q = 0 Pa para visualizar el paso por el origen
    q_recta = np.linspace(0.0, float(np.max(q_tunel)) * 1.05, 100)
    F_recta = evaluar_modelo_resistencia(q_recta, k)

    ax.scatter(
        q_tunel,
        F_drag_tunel,
        color="tab:blue",
        s=55,
        zorder=3,
        label="Datos experimentales (túnel de viento)",
    )
    ax.plot(
        q_recta,
        F_recta,
        color="tab:red",
        linewidth=2.0,
        zorder=2,
        label=f"Ajuste lineal por el origen: $F_D = {k:.5f}\\,q$",
    )

    ax.set_title("Apartado 2 · Caracterización aerodinámica ($F_D = C_D A \\cdot q$)")
    ax.set_xlabel("Presión dinámica $q$ [Pa]")
    ax.set_ylabel("Fuerza de resistencia $F_D$ [N]")
    ax.set_xlim(left=0.0)
    ax.set_ylim(bottom=0.0)
    ax.grid(True, linestyle="--", alpha=0.6)
    ax.legend(loc="upper left")

    # Texto con el resultado numérico e interpretación física breve
    texto_resultado = (
        f"$C_D A = {k:.5f}\\;\\mathrm{{m^2}}$\n"
        f"(Aprox. ${k:.4f}\\;\\mathrm{{m^2}}$)\n"
        "A $q = 0\\;\\mathrm{Pa} \\Rightarrow F_D = 0\\;\\mathrm{N}$"
    )
    ax.text(
        0.58,
        0.12,
        texto_resultado,
        transform=ax.transAxes,
        fontsize=10,
        bbox=dict(boxstyle="round", facecolor="white", alpha=0.85, edgecolor="gray"),
    )


# -----------------------------------------------------------------------------
# Bloque de prueba independiente (permite verificar el archivo en VS Code)
# -----------------------------------------------------------------------------

if __name__ == "__main__":
    # Datos oficiales del enunciado (Propuesta 1 · Misión ÍCARO)
    q_tunel = np.array([500, 1000, 1500, 2000, 2500, 3000], dtype=float)
    F_drag_tunel = np.array([12.1, 25.3, 37.8, 51.0, 62.5, 76.2], dtype=float)

    # 1. Cálculo del parámetro k = C_D * A
    k_estimado = ajustar_resistencia(q_tunel, F_drag_tunel)

    # 2. Comprobación matemática
    comp = comprobar_ajuste(q_tunel, F_drag_tunel, k_estimado)

    # 3. Salida formateada por consola (estilo tabla de week1.txt)
    print("=" * 65)
    print("MISIÓN ÍCARO · APARTADO 2: CARACTERIZACIÓN AERODINÁMICA")
    print("=" * 65)
    print(f"Parámetro estimado k = C_D * A = {k_estimado:.6f} m^2")
    print(f"Comprobación de ortogonalidad sum(q_i * r_i) = {comp['ortogonalidad']:.3e} Pa*N")
    print(f"Error cuadrático medio (RMSE)                = {comp['rmse']:.4f} N")
    print("-" * 65)
    print(f"{'q [Pa]':>12s}{'F_med [N]':>15s}{'F_ajust [N]':>15s}{'Residuo [N]':>15s}")
    print("-" * 65)
    for qi, fi, faj, ri in zip(q_tunel, F_drag_tunel, comp["F_ajust"], comp["residuos"]):
        print(f"{qi:>12.1f}{fi:>15.2f}{faj:>15.4f}{ri:>15.4f}")
    print("-" * 65)
    print(
        f"Interpretación física: el área de resistencia equivalente de la sonda "
        f"es C_D*A = {k_estimado:.4f} m^2 (orden de magnitud de ~2.5 dm^2, "
        f"coherente con una sonda atmosférica compacta con freno aerodinámico)."
    )

    # 4. Vista previa de la gráfica propuesta
    fig, ax = plt.subplots(figsize=(8, 5))
    dibujar_apartado_2(ax, q_tunel, F_drag_tunel, k_estimado)
    plt.tight_layout()
    plt.show()













# --------------------------------------------------
# APARTADO 4: CINEMATICA A PARTIR DE TELEMETRIA
# VERSION DECLARATIVA CON NUMPY
# --------------------------------------------------

import numpy as np

# 1. DATOS DE LA TELEMETRÍA

t_tel = np.linspace(0, 8, 17)

x_tel = np.array([
    0, 48, 93, 137, 178, 218, 256, 292, 326,
    359, 390, 419, 448, 474, 500, 524, 547
])

y_tel = np.array([
    0, 85, 160, 225, 280, 325, 360, 385, 400,
    405, 400, 385, 360, 325, 280, 225, 160
])

vx = np.zeros(len(t_tel))
vy = np.zeros(len(t_tel))

# 3. DERIVACION NUMERICA

# Primer punto: diferencias progresivas

vx[0] = (x_tel[1] - x_tel[0]) / (t_tel[1] - t_tel[0])
vy[0] = (y_tel[1] - y_tel[0]) / (t_tel[1] - t_tel[0])

# Puntos interiores: diferencias centrales

vx[1:-1] = (x_tel[2:] - x_tel[:-2]) / (t_tel[2:] - t_tel[:-2])

vy[1:-1] = (y_tel[2:] - y_tel[:-2]) / (t_tel[2:] - t_tel[:-2])

# Ultimo punto: diferencias regresivas

vx[-1] = (x_tel[-1] - x_tel[-2]) / (t_tel[-1] - t_tel[-2])
vy[-1] = (y_tel[-1] - y_tel[-2]) / (t_tel[-1] - t_tel[-2])

# 4. MODULO DE LA VELOCIDAD

v = np.sqrt(vx**2 + vy**2)

# 5. RESULTADOS

print("Tiempo (s):", t_tel)
print("Velocidad horizontal (m/s):", vx)
print("Velocidad vertical (m/s):", vy)
print("Modulo de la velocidad (m/s):", v)

import matplotlib.pyplot as plt 

# 7. GRAFICA DE LAS COMPONENTES DE VELOCIDAD

plt.figure(figsize=(10, 5)) #indica las dimensiones, (largo y alto)
plt.plot(t_tel, vx, label="Velocidad horizontal") #funcion de vx
plt.plot(t_tel, vy, label="Velocidad vertical") #funcion de vy

plt.xlabel("Tiempo (s)") #leyenda del eje x
plt.ylabel("Velocidad (m/s)") #leyenda del eje y
plt.title("Componentes de la velocidad respecto al tiempo")

plt.grid(True) #esto hace que se ponga cuadricula
plt.legend() #muestra la leyenda

plt.show() #hace que aparezca la grafica
