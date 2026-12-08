import my_numpy as np

t_tel = np.linspace(0.0, 8.0, 17)
x_tel = np.array([0, 48, 93, 137, 178, 218, 256, 292, 326, 359, 390, 419, 448, 474, 500, 524, 547],
                 dtype=float)
y_tel = np.array([0, 85, 160, 225, 280, 325, 360, 385, 400, 405, 400, 385, 360, 325, 280, 225, 160],
                 dtype=float)
q_tunel = np.array([500, 1000, 1500, 2000, 2500, 3000], dtype=float)
F_drag_tunel = np.array([12.1, 25.3, 37.8, 51.0, 62.5, 76.2], dtype=float)
altitudes_isa = np.array([0, 500, 1000, 1500, 2000, 2500], dtype=float)
densidades_isa = np.array([1.225, 1.167, 1.112, 1.058, 1.007, 0.957], dtype=float)