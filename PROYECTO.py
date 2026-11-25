#PROYECTO ICARO.
# hay que separar parte grafica de parte fisica de la parte matemática
# debe haber al menos tres ficheros. uno para cada cosa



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