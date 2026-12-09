"""PROYECTO ÍCARO | APARTADO 4 | CINEMÁTICA A PARTIR DE TELEMETRÍA."""
from formulas import my_derivative, my_speed

# ============================================================================
# APARTADO 4 | Componentes y módulo de la velocidad
# ============================================================================

def calcular_velocidades(t_tel, x_tel, y_tel):
    """
    Recibe tiempos (s) y posiciones (m); devuelve (vx, vy, rapidez) en m/s.
    Emplea diferencias centrales para valores interiores y diferencias progresivas y regresivas en los extremos.
    Los datos deben tener igual tamaño y tiempos equiespaciados. Error: None.
    """
    vx = my_derivative(t_tel, x_tel)
    vy = my_derivative(t_tel, y_tel)
    if vx is None or vy is None:
        return None
    rapidez = my_speed(vx, vy) #con esto calculamos el módulo de la velocidad
    if rapidez is None:
        return None
    return vx, vy, rapidez
