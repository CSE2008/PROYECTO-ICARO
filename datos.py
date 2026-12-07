"""Datos del guion, compartidos por todos los apartados."""
import numpy as np

# ============================================================================
# APARTADO 1 | Calibración: matriz y voltajes medidos
# ============================================================================

M_calib = np.array([[1.05, 0.02, -0.01], [0.01, 0.98, 0.03], [-0.02, 0.01, 1.02]], dtype=float)

V_medido = np.array([15.2, -4.5, 98.1], dtype=float)

# ============================================================================
# APARTADO 2 | Túnel de viento: presión (Pa) y fuerza (N)
# ============================================================================

q_tunel = np.array([500, 1000, 1500, 2000, 2500, 3000], dtype=float)

F_drag_tunel = np.array([12.1, 25.3, 37.8, 51.0, 62.5, 76.2], dtype=float)

# ============================================================================
# APARTADO 3 | Atmósfera: altitudes (m) y densidades (kg/m³)
# ============================================================================

altitudes_isa = np.array([0, 500, 1000, 1500, 2000, 2500], dtype=float)

densidades_isa = np.array([1.225, 1.167, 1.112, 1.058, 1.007, 0.957], dtype=float)

altura_apogeo = 405.0  # m; consulta del apartado 3, usada después en el 5.

# ============================================================================
# APARTADOS 4 Y 5 | Telemetría: tiempos (s) y posiciones (m)
# ============================================================================

t_tel = np.array([0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0, 6.5, 7.0, 7.5, 8.0], dtype=float)

x_tel = np.array([0, 48, 93, 137, 178, 218, 256, 292, 326, 359, 390, 419, 448, 474, 500, 524, 547], dtype=float)

y_tel = np.array([0, 85, 160, 225, 280, 325, 360, 385, 400, 405, 400, 385, 360, 325, 280, 225, 160], dtype=float)

# ============================================================================
# APARTADO 6 | Modelo de descenso y búsqueda del impacto
# ============================================================================

ALTURA_INICIAL_MODELO = 400.0
COEFICIENTE_DESCENSO = 35.0
COEFICIENTE_EXPONENCIAL = 150.0
EXPONENTE_DESCENSO = -0.2
TIEMPO_INICIO_MODELO = 5.0
INTERVALO_IMPACTO = [15.0, 16.0]
TOLERANCIA_IMPACTO = 1e-8
MAX_ITER_IMPACTO = 100
