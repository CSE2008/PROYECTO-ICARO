#PROYECTO ICARO.
# APARTADO 4: CINEMATICA A PARTIR DE TELEMETRIA
# VERSION DECLARATIVA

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

# Primer punto con diferencias progresivas (porque no hay punto anterior para hacer diferencias centrales)

vx[0] = (x_tel[1] - x_tel[0]) / (t_tel[1] - t_tel[0])
vy[0] = (y_tel[1] - y_tel[0]) / (t_tel[1] - t_tel[0])

# Puntos interiores con diferencias centrales

vx[1:-1] = (x_tel[2:] - x_tel[:-2]) / (t_tel[2:] - t_tel[:-2])

vy[1:-1] = (y_tel[2:] - y_tel[:-2]) / (t_tel[2:] - t_tel[:-2])

# Ultimo punto con diferencias regresivas (porque no hay punto posterior para hacer las diferencias centrales)

vx[-1] = (x_tel[-1] - x_tel[-2]) / (t_tel[-1] - t_tel[-2]) #utilizamos los indices negativos porque el vector es muy largo y evita error de indice.
vy[-1] = (y_tel[-1] - y_tel[-2]) / (t_tel[-1] - t_tel[-2])

# 4. MODULO DE LA VELOCIDAD

v_module = np.sqrt(vx**2 + vy**2) 

# 5. RESULTADOS

if __name__ == "__main__":
    print("Tiempo (s):", t_tel)
    print("Velocidad horizontal (m/s):", vx)
    print("Velocidad vertical (m/s):", vy)
    print("Modulo de la velocidad (m/s):", v_module)

    import matplotlib.pyplot as plt

    # 7. GRAFICA DE LAS COMPONENTES DE VELOCIDAD
    plt.figure(figsize=(10, 5))
    plt.plot(t_tel, vx, label="Velocidad horizontal")
    plt.plot(t_tel, vy, label="Velocidad vertical")

    plt.xlabel("Tiempo (s)")
    plt.ylabel("Velocidad (m/s)")
    plt.title("Componentes de la velocidad respecto al tiempo")

    plt.grid(True)
    plt.legend()
    plt.show()
