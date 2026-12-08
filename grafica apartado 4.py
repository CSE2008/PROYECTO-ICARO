#GRAFICAS DEL APARTADO 4 (EVOLUCIÓN DE LAS VELOCIDADES Y TRAYECTORIA)
# 1. GRAFICA DE LAS COMPONENTES DE VELOCIDAD
from apartado4 import t_tel, vx, vy, x_tel, y_tel

import matplotlib.pyplot as plt

plt.figure(figsize=(10, 5)) #indica las dimensiones, (largo y alto)
plt.plot(t_tel, vx, label="Velocidad horizontal") #funcion de vx
plt.plot(t_tel, vy, label="Velocidad vertical") #funcion de vy

plt.xlabel("Tiempo (s)") #leyenda del eje x
plt.ylabel("Velocidad (m/s)") #leyenda del eje y
plt.title("Componentes de la velocidad respecto al tiempo")

plt.grid(True) #esto hace que se ponga cuadricula
plt.legend() #muestra la leyenda

plt.show() #hace que aparezca la grafica

# 2. GRAFICA DE LA TRAYECTORIA

plt.figure(figsize=(10, 5))

plt.plot(x_tel, y_tel, label="Trayectoria", marker="o")

plt.xlabel("Posicion horizontal (m)")
plt.ylabel("Posicion vertical (m)")
plt.title("Trayectoria de la sonda")

plt.grid(True)
plt.legend()

plt.show()
