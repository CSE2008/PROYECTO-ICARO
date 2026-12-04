
# ============================================================
# PROYECTO ICARO
# DATOS GENERALES DE TODOS LOS APARTADOS
# ============================================================


# ------------------------------------------------------------
# APARTADO 1: CALIBRACION DE LA PLATAFORMA DE LANZAMIENTO
# Sistema lineal
# ------------------------------------------------------------

# Matriz de calibracion del acelerometro 3D
M_calib = [
    [1.05, 0.02, -0.01],
    [0.01, 0.98, 0.03],
    [-0.02, 0.01, 1.02]
]

# Voltajes medidos en milivoltios
V_medido = [15.2, -4.5, 98.1]


# ------------------------------------------------------------
# APARTADO 2: CARACTERIZACION AERODINAMICA
# Regresion lineal
# ------------------------------------------------------------

# Presion dinamica en el tunel de viento (Pa)
q_tunel = [
    500, 1000, 1500, 2000, 2500, 3000
]

# Fuerza de resistencia aerodinamica (N)
F_drag_tunel = [
    12.1, 25.3, 37.8, 51.0, 62.5, 76.2
]


# ------------------------------------------------------------
# APARTADO 3: MODELO ATMOSFERICO LOCAL
# Interpolacion 1D
# ------------------------------------------------------------

# Altitudes de referencia ISA (m)
altitudes_isa = [
    0, 500, 1000, 1500, 2000, 2500
]

# Densidades del aire correspondientes (kg/m^3)
densidades_isa = [
    1.225, 1.167, 1.112, 1.058, 1.007, 0.957
]


# ------------------------------------------------------------
# APARTADO 4: CINEMATICA A PARTIR DE TELEMETRIA
# Derivacion numerica
# ------------------------------------------------------------

# Tiempos de las mediciones del radar (s)
t_tel = [
    0.0, 0.5, 1.0, 1.5, 2.0,
    2.5, 3.0, 3.5, 4.0, 4.5,
    5.0, 5.5, 6.0, 6.5, 7.0,
    7.5, 8.0
]

# Posiciones horizontales medidas (m)
x_tel = [
    0, 48, 93, 137, 178, 218,
    256, 292, 326, 359, 390, 419,
    448, 474, 500, 524, 547
]

# Posiciones verticales medidas (m)
y_tel = [
    0, 85, 160, 225, 280, 325,
    360, 385, 400, 405, 400, 385,
    360, 325, 280, 225, 160
]


# ------------------------------------------------------------
# APARTADO 5: ENERGIA DISIPADA POR LA ATMOSFERA
# Integracion numerica
# ------------------------------------------------------------

# Este apartado utiliza datos calculados en los apartados
# anteriores:
#
# - Densidad del aire obtenida en el apartado 3.
# - Coeficiente aerodinamico obtenido en el apartado 2.
# - Velocidades obtenidas en el apartado 4.
#
# No existen nuevos arrays de datos iniciales
# proporcionados especificamente para este apartado.


# ------------------------------------------------------------
# APARTADO 6: PREDICCION DEL IMPACTO
# Busqueda de raices
# ------------------------------------------------------------

# Parametros del modelo de altura proporcionado
# y(t) = 400 - 35(t-5) - 150*exp(-0.2(t-5))

ALTURA_INICIAL_MODELO = 400.0

COEFICIENTE_DESCENSO = 35.0

COEFICIENTE_EXPONENCIAL = 150.0

EXPONENTE_DESCENSO = -0.2

TIEMPO_INICIO_MODELO = 5.0

# Intervalo inicial elegido para la busqueda de la raiz
INTERVALO_IMPACTO = [15.0, 16.0]


# ============================================================
# FIN DE LOS DATOS GENERALES DEL PROYECTO ICARO
# ============================================================

