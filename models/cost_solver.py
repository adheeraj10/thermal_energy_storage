"""
Cost Analysis Solver
Implements Equations 21-28 from the paper
"""
def solve_cost(avg_Q_u_W, cost_params):
    """
    Calculate annual cost metrics based on average useful power.
    """
    # Annual useful energy (kWh)
    AE = (avg_Q_u_W / 1000.0) * cost_params.annual_hours
    
    # Eq. 21: Capital Recovery Factor
    crf = cost_params.i * (1 + cost_params.i)**cost_params.n / ((1 + cost_params.i)**cost_params.n - 1)
    
    # Eq. 22: Fixed Annual Cost
    fac = cost_params.F * crf
    
    # Eq. 23: Annual Maintenance Cost
    amc = 0.10 * fac
    
    # Eq. 24-25: Sinking Fund Factor & Annual Salvage Value
    sff = 1.0 / ((1 + cost_params.i)**cost_params.n - 1)
    asv = (0.20 * cost_params.F) * sff
    
    # Eq. 26: Total Annual Cost
    tac = fac + amc - asv
    
    # Eq. 27: Cost per kWh
    cost_per_kwh = tac / AE
    
    # Eq. 28: Payback Time (years)
    aec = AE * cost_params.electricity_cost
    pbt = tac / aec
    
    return {
        'AE_kWh': AE, 'FAC_$': fac, 'AMC_$': amc, 'ASV_$': asv,
        'TAC_$': tac, 'cost_per_kwh_$': cost_per_kwh, 'AEC_$': aec, 'PBT_years': pbt
    }