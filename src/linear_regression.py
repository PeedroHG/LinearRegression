import numpy as np
from typing import Tuple, Dict

def least_squares_fit(x: np.ndarray, y: np.ndarray) -> Dict:
    n = len(x)
    
    # Cálculos para a regressão linear y = ax + b
    # Fórmulas baseadas no método dos mínimos quadrados
    sum_x = np.sum(x)
    sum_y = np.sum(y)
    sum_xy = np.sum(x * y)
    sum_x2 = np.sum(x**2)
    
    # Coeficiente angular (a) e linear (b)
    a = (n * sum_xy - sum_x * sum_y) / (n * sum_x2 - sum_x**2)
    b = (sum_y - a * sum_x) / n
    
    # Valores preditos
    y_pred = a * x + b
    
    # Cálculo do R² [cite: 32, 33]
    y_mean = np.mean(y)
    ss_res = np.sum((y - y_pred)**2)
    ss_tot = np.sum((y - y_mean)**2)
    r_squared = 1 - (ss_res / ss_tot)
    
    return {
        "a": a,
        "b": b,
        "y_pred": y_pred,
        "r_squared": r_squared,
        "equation": f"L(T) = {a:.4f}T + {b:.4f}"
    }