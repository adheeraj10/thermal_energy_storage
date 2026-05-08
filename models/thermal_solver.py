"""
Thermal Energy Analysis Solver
Implements Equations 1-9 from the paper
"""
import numpy as np
from models.water_properties import get_Cp, get_k

def solve_thermal(I_b, T_r, T_a, T_i, T_o, m_dot, geo, opt):
    """
    Calculate thermal performance parameters for all time steps.
    Returns dictionary of numpy arrays.
    """
    # Eq. 5: Mean fluid temperature [°C]
    T_fm = (T_i + T_o) / 2.0
    
    # Water properties at T_fm
    Cp = get_Cp(T_fm)
    k = get_k(T_fm)
    
    # Eq. 1: Useful receiver power (W)
    Q_u = m_dot * Cp * (T_o - T_i)
    
    # Eq. 2-3: Solar input & Dish power (W)
    Q_s = I_b * geo.A_c
    Q_D = opt.eta_opt * Q_s
    
    # Eq. 4: Overall heat loss (W)
    Q_L = Q_D - Q_u
    
    # Eq. 6: Overall heat loss coefficient (W/m²K)
    U_L = Q_L / (geo.A_r * (T_r - T_a))
    
    # Eq. 7: Convective heat transfer coefficient (W/m²K)
    h = Q_u / (geo.A_r * (T_r - T_fm))
    
    # Eq. 8: Nusselt number (dimensionless)
    Nu = h * geo.D_h / k
    
    # Eq. 9: Thermal efficiency (fraction)
    eta_th = Q_u / Q_D
    
    return {
        'T_fm': T_fm, 'Cp': Cp, 'k': k,
        'Q_u_W': Q_u, 'Q_D_W': Q_D, 'Q_L_W': Q_L,
        'U_L': U_L, 'h': h, 'Nu': Nu,
        'eta_th': eta_th
    }