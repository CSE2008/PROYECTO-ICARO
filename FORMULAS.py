import math


# ============================================================
# APARTADO 1: CALIBRACIÓN DE LA PLATAFORMA
# ============================================================

# Modelo del sistema:
#
# V = M_cal · a
#
# V: vector de voltajes medidos
# M_cal: matriz de calibración
# a: vector de aceleraciones reales
#
# La resolución del sistema se programará en calibracion.py.


# ============================================================
# APARTADO 2: CARACTERIZACIÓN AERODINÁMICA
# ============================================================

# Presión dinámica:
# q = 1/2 · rho · v²

def presion_dinamica(densidad, velocidad):

    q = 0.5 * densidad * velocidad**2

    return q


# Fuerza de resistencia:
# F_D = (C_D A) · q

def fuerza_resistencia(cd_area, densidad, velocidad):

    q = presion_dinamica(densidad, velocidad)

    fuerza = cd_area * q

    return fuerza


# ============================================================
# APARTADO 3: MODELO ATMOSFÉRICO
# ============================================================

# Interpolación lineal:
#
# rho(h) = rho0 + (rho1 - rho0) · (h - h0)/(h1 - h0)


def densidad_interpolada(h, h0, rho0, h1, rho1):

    densidad = rho0 + (rho1 - rho0) * (h - h0) / (h1 - h0)

    return densidad


# ============================================================
# APARTADO 4: CINEMÁTICA
# ============================================================

# Módulo de la velocidad:
#
# v = sqrt(vx² + vy²)


def modulo_velocidad(vx, vy):

    velocidad = math.sqrt(vx**2 + vy**2)

    return velocidad


# ============================================================
# APARTADO 5: ENERGÍA DISIPADA
# ============================================================

# Potencia de resistencia:
#
# P_D = F_D · v
#
# Sustituyendo la fórmula de la fuerza:
#
# P_D = 1/2 · (C_D A) · rho · v³


def potencia_resistencia(cd_area, densidad, velocidad):

    potencia = 0.5 * cd_area * densidad * velocidad**3

    return potencia


# ============================================================
# APARTADO 6: PREDICCIÓN DEL IMPACTO
# ============================================================

# Modelo de altura:
#
# y(t) = 400 - 35(t - 5) - 150e^(-0.2(t - 5))
#
# El impacto se produce cuando y(t) = 0.


def altura_sonda(t):

    altura = 400 - 35 * (t - 5) - 150 * math.exp(-0.2 * (t - 5))

    return altura
