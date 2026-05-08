"""
Exergy Analysis Solver
Implements Equations 10-13 from the paper
Note: Temperatures in logarithmic/ratio terms must be in Kelvin
"""
import numpy as np

def solve_exergy(Q_u_W, Q_D_W, m_dot, Cp, T_i, T_o, T_a_C, T_s=5800.0):
    """
    Calculate exergy parameters for all time steps.
    """
    # Convert to Kelvin for exergy calculations
    T_a_K = T_a_C + 273.15
    T_i_K = T_i + 273.15
    T_o_K = T_o + 273.15
    
    # Eq. 10-11: Useful exergy generation (W)
    # Paper typo fix: ln(To/Ti) not ln[To i]
    E_u = Q_u_W - m_dot * Cp * T_a_K * np.log(T_o_K / T_i_K)
    
    # Eq. 12-13: Dish exergy using Petela model (W)
    ratio = T_a_K / T_s
    E_D = Q_D_W * (1.0 + (1.0/3.0)*ratio**4 - (4.0/3.0)*ratio)
    
    # Exergy efficiency (fraction)
    eta_Ex = E_u / E_D
    
    return {
        'E_u_W': E_u, 'E_D_W': E_D, 'eta_Ex': eta_Ex
    }