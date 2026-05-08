"""
Water Thermophysical Property Correlations
Evaluated at mean fluid temperature T_fm = (T_i + T_o)/2 [°C]
"""
import numpy as np

def get_Cp(T_C: np.ndarray) -> np.ndarray:
    """
    Specific heat of water (J/kg·K)
    Polynomial correlation valid for 30-100°C
    """
    return 4217 - 3.72*T_C + 0.141*T_C**2 - 0.002*T_C**3

def get_k(T_C: np.ndarray) -> np.ndarray:
    """
    Thermal conductivity of water (W/m·K)
    Linear correlation valid for 30-100°C
    """
    return 0.561 + 0.0018*T_C