import numpy as np

# Apartado 1: CALIBRACIÓN

#Matriz que relaciona las aceleraciones con los voltajes.
M_calib = np.array([
    [1.05, 0.02, -0.01],
    [0.01, 0.98, 0.03],
    [-0.02, 0.01, 1.02]
], dtype=float) #dtype=float indica que el array debe almacenar números con decimales.

# Voltajes registrados por el sensor, en mV.
V_medido = np.array([
    15.2, -4.5, 98.1
], dtype=float)



# APARTADO 3: Atmósfera

#Altitudes de la tabla ISA, en metros.
altitudes_isa= np.array([
    0, 500, 1000, 1500, 2000, 2500
], dtype=float)

#Densidades correspondientes , en kg/m**3.
densidades_isa= np.array ([
    1.225, 1.167, 1.112, 1.058, 1.007, 0.957
], dtype=float)

#Altitud a la que queremos calcular la densidad, en metros.
altura_apogeo = 405.0

