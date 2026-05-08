"""
================================================================================
COMPLETE PARAMETER DICTIONARY, EQUATIONS, AND DELIVERABLES
Parabolic Dish Collector with Flat Surface Solar Receiver
Reference: Renewable Energy 216 (2023) 119048
================================================================================

This file contains all parameters, equations, time-series data, and validation
targets required to replicate the thermal simulation from the research paper.

================================================================================
"""

import dataclasses

import numpy as np
from dataclasses import dataclass, field
from typing import Dict, List

# ============================================================================
# SECTION 1: GEOMETRIC PARAMETERS
# ============================================================================

@dataclass
class Geometry:
    """Geometric parameters of the PDC system"""
    
    # Reflector parameters
    A_c: float = 16.0                    # Reflector aperture area (m²)
    reflector_frame: tuple = (5.3, 3.8)  # Elliptical frame dimensions (m)
    num_mirrors: int = 900               # Number of reflective mirrors
    mirror_size: tuple = (0.180, 0.100)  # Mirror size (m)
    mirror_reflectivity: float = 0.92    # Mirror reflectivity
    
    # Receiver parameters
    D_r: float = 0.400                   # Receiver diameter (m)
    H_r: float = 0.050                   # Receiver height (m)
    t_r: float = 0.005                   # Receiver thickness (m)
    A_r: float = 0.1257                  # Receiver aperture area (m²) = π*(0.2)²
    receiver_tilt: float = 13.0          # Receiver tilt angle (degrees)
    focal_distance: float = 2.7          # Focal distance (m)
    
    # Square tube fins
    N_fins: int = 23                     # Number of square tube fins
    w_fin: float = 0.025                 # Square tube fin outer size (m)
    L_fin: float = 0.060                 # Square tube fin length (m)
    t_fin: float = 0.002                 # Square tube wall thickness (m)
    D_h: float = 0.021                   # Hydraulic diameter (m) = 25-2*2 mm
    
    # Insulation
    t_ins_receiver: float = 0.050        # Insulation thickness on receiver (m)
    t_ins_pipes: float = 0.025           # Insulation thickness on pipes (m)
    k_ins: float = 0.04                  # Insulation thermal conductivity (W/m·K)


# ============================================================================
# SECTION 2: OPTICAL & SOLAR PARAMETERS
# ============================================================================

@dataclass
class OpticalParams:
    """Optical and solar parameters"""
    
    eta_opt: float = 0.515               # Optical efficiency (user confirmed)
    alpha: float = 0.85                  # Coating absorptivity
    T_s: float = 5800.0                  # Sun temperature (K) - user confirmed
    T_a_ref: float = 298.15              # Reference ambient temperature (K)


# ============================================================================
# SECTION 3: TIME-SERIES EXPERIMENTAL DATA
# ============================================================================

class TimeSeriesData:
    """Time-series experimental data for all three test cases"""
    
    # Time steps (09:00 to 13:30, 30-min intervals)
    time_steps: List[str] = [
        "09:00", "09:30", "10:00", "10:30", "11:00",
        "11:30", "12:00", "12:30", "13:00", "13:30"
    ]
    
    # Solar radiation (W/m²) - Common for all tests
    I_b: np.ndarray = np.array([
        405, 500, 565, 630, 660, 695, 685, 725, 665, 585
    ])
    
    # Test 1: m_dot = 0.025 kg/s
    test1 = {
        'm_dot': 0.025,
        'T_r': np.array([85, 105, 130, 160, 185, 200, 205, 210, 210, 200]),
        'T_a': np.array([32, 33, 33, 34, 34, 34, 35, 35, 34, 33]),
        'T_i': np.array([31, 33, 38, 42, 48, 55, 63, 72, 78, 82]),
        'T_o': np.array([35, 45, 55, 65, 78, 88, 95, 104, 102, 100])
    }
    
    # Test 2: m_dot = 0.033 kg/s
    test2 = {
        'm_dot': 0.033,
        'T_r': np.array([85, 95, 125, 155, 175, 185, 188, 190, 190, 185]),
        'T_a': np.array([32, 33, 33, 34, 34, 35, 35, 35, 35, 34]),
        'T_i': np.array([31, 33, 36, 40, 46, 52, 60, 75, 82, 86]),
        'T_o': np.array([35, 42, 52, 62, 72, 82, 90, 98, 98, 98])
    }
    
    # Test 3: m_dot = 0.042 kg/s
    test3 = {
        'm_dot': 0.042,
        'T_r': np.array([80, 95, 110, 135, 160, 170, 175, 180, 182, 175]),
        'T_a': np.array([32, 33, 34, 34, 35, 35, 35, 36, 35, 34]),
        'T_i': np.array([30, 31, 35, 39, 44, 50, 58, 72, 82, 89]),
        'T_o': np.array([35, 38, 50, 58, 68, 75, 85, 95, 100, 100])
    }
    
    # Stagnation test data
    stagnation = {
        'I_b_avg': 631,                  # Average solar radiation (W/m²)
        'I_b_max': 737,                  # Maximum solar radiation (W/m²)
        'T_a_avg': 35.7,                 # Average ambient temperature (°C)
        'wind_avg': 1.9,                 # Average wind speed (m/s)
        'T_r_max': 480,                  # Maximum receiver temperature (°C)
        'Q_D_avg': 5200,                 # Average dish power (W)
        'Q_D_max': 6096,                 # Maximum dish power (W)
        'U_L_initial': 460,              # Initial heat loss coefficient (W/m²K)
        'U_L_final': 107                 # Final heat loss coefficient (W/m²K)
    }


# ============================================================================
# SECTION 4: WATER PROPERTY CORRELATIONS
# ============================================================================

class WaterProperties:
    """
    Water thermophysical property correlations
    Properties evaluated at mean fluid temperature T_fm = (T_i + T_o)/2
    Temperature T in °C for correlations
    """
    
    @staticmethod
    def Cp(T: float) -> float:
        """
        Specific heat of water (J/kg·K)
        Polynomial correlation valid for 30-100°C
        """
        return 4217 - 3.72*T + 0.141*T**2 - 0.002*T**3
    
    @staticmethod
    def k(T: float) -> float:
        """
        Thermal conductivity of water (W/m·K)
        Linear correlation valid for 30-100°C
        """
        return 0.561 + 0.0018*T
    
    # Lookup table alternative (for validation)
    lookup_table = {
        30: {'Cp': 4179, 'k': 0.615},
        40: {'Cp': 4179, 'k': 0.631},
        50: {'Cp': 4181, 'k': 0.644},
        60: {'Cp': 4185, 'k': 0.654},
        70: {'Cp': 4190, 'k': 0.663},
        80: {'Cp': 4196, 'k': 0.670},
        90: {'Cp': 4203, 'k': 0.676},
        100: {'Cp': 4216, 'k': 0.682}
    }


# ============================================================================
# SECTION 5: GOVERNING EQUATIONS
# ============================================================================

class Equations:
    """
    Complete list of governing equations from the paper
    All equations numbered as in the research paper
    """
    
    @staticmethod
    def eq1_useful_power(m_dot: float, Cp: float, T_o: float, T_i: float) -> float:
        """
        Equation 1: Useful Receiver Power (Heat Gain)
        Q_u = m_dot * Cp * (T_o - T_i)
        Units: W
        """
        return m_dot * Cp * (T_o - T_i)
    
    @staticmethod
    def eq2_3_dish_power(eta_opt: float, I_b: float, A_c: float) -> float:
        """
        Equation 2-3: Dish Power (Optical Power)
        Q_D = eta_opt * Q_s = eta_opt * I_b * A_c
        Units: W
        """
        return eta_opt * I_b * A_c
    
    @staticmethod
    def eq4_heat_loss(Q_D: float, Q_u: float) -> float:
        """
        Equation 4: Overall Heat Loss
        Q_L = Q_D - Q_u
        Units: W
        """
        return Q_D - Q_u
    
    @staticmethod
    def eq5_mean_temp(T_i: float, T_o: float) -> float:
        """
        Equation 5: Mean Fluid Temperature
        T_fm = (T_i + T_o) / 2
        Units: °C or K
        """
        return (T_i + T_o) / 2
    
    @staticmethod
    def eq6_overall_loss_coeff(Q_D: float, Q_u: float, A_r: float, 
                                T_r: float, T_a: float) -> float:
        """
        Equation 6: Overall Heat Loss Coefficient
        U_L = (Q_D - Q_u) / (A_r * (T_r - T_a))
        Units: W/m²·K
        """
        return (Q_D - Q_u) / (A_r * (T_r - T_a))
    
    @staticmethod
    def eq7_convective_coeff(Q_u: float, A_r: float, T_r: float, 
                             T_fm: float) -> float:
        """
        Equation 7: Convective Heat Transfer Coefficient
        h = Q_u / (A_r * (T_r - T_fm))
        Units: W/m²·K
        """
        return Q_u / (A_r * (T_r - T_fm))
    
    @staticmethod
    def eq8_nusselt(h: float, D_h: float, k: float) -> float:
        """
        Equation 8: Nusselt Number
        Nu = (h * D_h) / k
        Dimensionless
        """
        return (h * D_h) / k
    
    @staticmethod
    def eq9_thermal_efficiency(Q_u: float, Q_D: float) -> float:
        """
        Equation 9: Thermal Efficiency
        eta_th = Q_u / Q_D
        Dimensionless (express as %)
        """
        return Q_u / Q_D
    
    @staticmethod
    def eq10_13_exergy_efficiency(Q_u: float, m_dot: float, Cp: float,
                                   T_a: float, T_o: float, T_i: float,
                                   Q_D: float, T_s: float) -> float:
        """
        Equations 10-13: Exergy Efficiency
        E_u = Q_u - m_dot * Cp * T_a * ln(T_o/T_i)
        E_D = Q_D * [1 + (1/3)*(T_a/T_s)^4 - (4/3)*(T_a/T_s)]
        eta_Ex = E_u / E_D
        Note: Temperatures in ln() and ratios must be in Kelvin
        Units: Dimensionless (express as %)
        """
        # Useful exergy
        E_u = Q_u - m_dot * Cp * T_a * np.log(T_o / T_i)
        
        # Dish exergy (Petela model)
        T_a_K = T_a  # Already in Kelvin
        T_s_K = T_s
        E_D = Q_D * (1 + (1/3)*(T_a_K/T_s_K)**4 - (4/3)*(T_a_K/T_s_K))
        
        # Exergy efficiency
        return E_u / E_D
    
    @staticmethod
    def cost_crf(i: float, n: int) -> float:
        """
        Equation 21: Capital Recovery Factor
        CRF = i*(1+i)^n / ((1+i)^n - 1)
        Dimensionless
        """
        return i * (1+i)**n / ((1+i)**n - 1)
    
    @staticmethod
    def cost_fac(F: float, CRF: float) -> float:
        """
        Equation 22: Fixed Annual Cost
        FAC = F * CRF
        Units: $/year
        """
        return F * CRF
    
    @staticmethod
    def cost_amc(FAC: float) -> float:
        """
        Equation 23: Annual Maintenance Cost
        AMC = 0.10 * FAC
        Units: $/year
        """
        return 0.10 * FAC
    
    @staticmethod
    def cost_sff(i: float, n: int) -> float:
        """
        Equation 25: Sinking Fund Factor
        SFF = 1 / ((1+i)^n - 1)
        Dimensionless
        """
        return 1 / ((1+i)**n - 1)
    
    @staticmethod
    def cost_asv(S: float, SFF: float) -> float:
        """
        Equation 24: Annual Salvage Value
        ASV = S * SFF
        Units: $/year
        """
        return S * SFF
    
    @staticmethod
    def cost_tac(FAC: float, AMC: float, ASV: float) -> float:
        """
        Equation 26: Total Annual Cost
        TAC = FAC + AMC - ASV
        Units: $/year
        """
        return FAC + AMC - ASV
    
    @staticmethod
    def cost_per_kwh(TAC: float, AE: float) -> float:
        """
        Equation 27: Cost per kWh
        C/kWh = TAC / AE
        Units: $/kWh
        """
        return TAC / AE
    
    @staticmethod
    def cost_pbt(TAC: float, AEC: float) -> float:
        """
        Equation 28: Payback Time
        PBT = TAC / AEC
        Units: years
        """
        return TAC / AEC


# ============================================================================
# SECTION 6: VALIDATION TARGETS
# ============================================================================

@dataclass
class ValidationTargets:
    """
    Target values from the paper for simulation validation
    Results should match within ±5% for averages, ±3% for peaks
    """
    
    # Average Overall Heat Loss (kW)
    Q_L_avg: Dict[float, float] = field(default_factory=lambda: {
        0.025: 2.9,
        0.033: 2.7,
        0.042: 2.5
    })
    
    # Average Heat Loss Coefficient (W/m²K)
    U_L_avg: Dict[float, float] = field(default_factory=lambda: {
        0.025: 227,
        0.033: 211,
        0.042: 205
    })
    
    # Average Convective Heat Transfer Coefficient (W/m²K)
    h_avg: Dict[float, float] = field(default_factory=lambda: {
        0.025: 182,
        0.033: 213,
        0.042: 242
    })
    
    # Average Nusselt Number
    Nu_avg: Dict[float, float] = field(default_factory=lambda: {
        0.025: 6.1,
        0.033: 7.1,
        0.042: 8.2
    })
    
    # Peak Thermal Efficiency (%)
    eta_th_peak: Dict[float, float] = field(default_factory=lambda: {
        0.025: 59.8,
        0.033: 67.9,
        0.042: 71.0
    })
    
    # Average Thermal Efficiency (%)
    eta_th_avg: Dict[float, float] = field(default_factory=lambda: {
        0.025: 42.0,
        0.033: 44.4,
        0.042: 47.7
    })
    
    # Peak Exergy Efficiency (%)
    eta_Ex_peak: Dict[float, float] = field(default_factory=lambda: {
        0.025: 8.11,
        0.033: 7.9,
        0.042: 7.6
    })
    
    # Average Exergy Efficiency (%)
    eta_Ex_avg: Dict[float, float] = field(default_factory=lambda: {
        0.025: 4.9,
        0.033: 4.5,
        0.042: 4.2
    })
    
    # Average Dish Power (kW)
    Q_D_avg: Dict[float, float] = field(default_factory=lambda: {
        0.025: 5.1,
        0.033: 5.08,
        0.042: 5.06
    })
    
    # Average Receiver Power (kW)
    Q_u_avg: Dict[float, float] = field(default_factory=lambda: {
        0.025: 2.3,
        0.033: 2.6,
        0.042: 2.7
    })
    
    # Peak Receiver Power (kW)
    Q_u_peak: Dict[float, float] = field(default_factory=lambda: {
        0.025: 3.4,
        0.033: 3.9,
        0.042: 4.1
    })
    
    # Average Receiver Temperature (°C)
    T_r_avg: Dict[float, float] = field(default_factory=lambda: {
        0.025: 158,
        0.033: 146,
        0.042: 139
    })
    
    # Peak Receiver Temperature (°C)
    T_r_peak: Dict[float, float] = field(default_factory=lambda: {
        0.025: 210,
        0.033: 190,
        0.042: 182
    })

# ============================================================================
# SECTION 7: COST ANALYSIS PARAMETERS
# ============================================================================

@dataclass
class CostParams:
    """Cost analysis parameters from Section 4.2.8"""
    
    # System costs
    F: float = 5509                    # Total fixed cost ($)
    cost_dish: float = 4897            # Parabolic dish with tracking ($)
    cost_tank_pump: float = 245        # Water tank and pump ($)
    cost_piping: float = 122           # Piping, flow control, insulation ($)
    cost_receiver: float = 184         # Solar receiver ($)
    cost_contingency: float = 61       # Contingencies ($)
    
    # Financial parameters
    i: float = 0.12                    # Interest rate (12%)
    n: int = 15                        # System lifetime (years)
    salvage_fraction: float = 0.20     # Salvage value fraction (20%)
    maintenance_fraction: float = 0.10 # Maintenance cost fraction (10%)
    
    # Operating parameters
    electricity_cost: float = 0.13     # Electricity cost ($/kWh)
    sunny_days: int = 280              # Sunny days per year
    operating_hours: float = 6.5       # Daily operating hours
    annual_hours: float = 1820         # Annual operating hours (6.5 * 280)
    
    # Expected results (for validation)
    FAC_expected: float = 809          # Fixed annual cost ($)
    AMC_expected: float = 81           # Annual maintenance cost ($)
    ASV_expected: float = 523          # Annual salvage value ($)
    TAC_expected: float = 367          # Total annual cost ($)


# ============================================================================
# SECTION 8: UNCERTAINTY ANALYSIS
# ============================================================================

@dataclass
class UncertaintyParams:
    """Uncertainty values from Table 3 and Section 4.2.7"""
    
    # Instrument uncertainties
    pyranometer: float = 20            # ±20 W/m²
    anemometer: float = 0.01           # ±0.01 m/s
    thermocouple: float = 0.5          # ±0.5 °C
    flow_meter: float = 0.0011         # ±0.0011 kg/s
    
    # Calculated uncertainties (%)
    m_dot: float = 3.3                 # Mass flow rate uncertainty (%)
    Q_u: float = 3.4                   # Useful heat uncertainty (%)
    h: float = 3.9                     # Heat transfer coefficient uncertainty (%)
    Nu: float = 4.0                    # Nusselt number uncertainty (%)
    Q_D: float = 4.52                  # Dish power uncertainty (%)
    eta_th: float = 5.7                # Thermal efficiency uncertainty (%)
    eta_Ex: float = 4.9                # Exergy efficiency uncertainty (%)


# ============================================================================
# SECTION 9: ASSUMPTIONS
# ============================================================================

ASSUMPTIONS = """
================================================================================
ASSUMPTIONS FOR THERMAL ANALYSIS
================================================================================

Experimental Assumptions (Section 3):
1. Steady state of measuring instruments is achieved during pre-data phase
   (first 30 minutes from 08:30 to 09:00)
2. Inlet water temperature and storage tank temperature are identical
3. Heat loss through circumferential and rear surfaces is neglected due to
   50mm glass wool insulation
4. Heat loss through piping connections is neglected (25mm insulation)
5. Constant absorptivity (α = 0.85) maintained by periodic re-coating

Modeling Assumptions:
6. Lumped parameter model: receiver treated as uniform temperature
7. Water properties (Cp, k) evaluated at mean fluid temperature T_fm
8. Constant optical efficiency η_opt = 0.515 throughout test period
9. Weather data averaged every 30 minutes for analysis
10. Quasi-steady state: each 30-min time step treated as steady-state
11. Hydraulic diameter D_h = 0.021 m for all Nu calculations
12. Receiver aperture area A_r = 0.1257 m² for all calculations
13. No phase change: calculations stop before steam generation
14. Sun temperature T_s = 5800 K for exergy calculations
15. Ambient temperature used as reference for exergy

Numerical Assumptions:
16. Temperature differences can use °C or K interchangeably
17. Linear interpolation for water property lookup
18. Simple time-averaging for daily averages (10 time steps)
19. Peak values identified as maximum across all time steps
20. Cost analysis based on 1820 hours/year operation

Wind Effects:
21. Wind effects are NOT calculated separately
22. Wind-induced convection is captured in experimental U_L
23. U_L inherently includes radiation, conduction, and convection
"""


# ============================================================================
# SECTION 10: DELIVERABLES CHECKLIST
# ============================================================================

DELIVERABLES = """
================================================================================
PROJECT DELIVERABLES
================================================================================

Phase 1: Parameter Setup & Model Definition ✓
- [x] Complete parameter dictionary
- [x] All governing equations documented
- [x] Time-series data extracted
- [x] Validation targets defined
- [x] Assumptions documented

Phase 2: Core Solver Framework
- [ ] Water property functions (Cp, k)
- [ ] Energy analysis functions (Q_u, Q_D, Q_L, U_L, h, Nu, η_th)
- [ ] Exergy analysis functions (E_u, E_D, η_Ex)
- [ ] Cost analysis functions (CRF, FAC, AMC, ASV, TAC, PBT)
- [ ] Time-stepped simulation loop

Phase 3: Boundary Conditions & Calibration
- [ ] Integrate time-series data
- [ ] Implement optical efficiency
- [ ] Calibrate to match reported Q_D and T_r
- [ ] Validate against stagnation test

Phase 4: Simulation Execution & Validation
- [ ] Run simulation for all 3 flow rates
- [ ] Generate time-series results
- [ ] Calculate average and peak values
- [ ] Compare with validation targets
- [ ] Error analysis (% deviation)
- [ ] Generate plots matching Figures 6-11

Phase 5: Refinement & Documentation
- [ ] Tune discrepancies to <5%
- [ ] Add uncertainty propagation
- [ ] Create comparison tables
- [ ] Package code with README
- [ ] Final validation report

Expected Outputs:
1. Time-series plots: Q_u, Q_D, Q_L vs time
2. Efficiency plots: η_th, η_Ex vs time
3. Heat transfer plots: h, Nu, U_L vs time
4. Temperature plots: T_r, T_i, T_o vs time
5. Validation table: Simulation vs Paper values
6. Cost analysis results
7. Uncertainty analysis
"""


# ============================================================================
# SECTION 11: INITIALIZATION FUNCTIONS
# ============================================================================

def initialize_simulation():
    """
    Initialize all parameters and return configuration dictionary
    """
    config = {
        'geometry': Geometry(),
        'optical': OpticalParams(),
        'data': TimeSeriesData(),
        'water': WaterProperties(),
        'equations': Equations(),
        'targets': ValidationTargets(),
        'cost': CostParams(),
        'uncertainty': UncertaintyParams(),
        'assumptions': ASSUMPTIONS,
        'deliverables': DELIVERABLES
    }
    return config


def print_configuration_summary(config):
    """
    Print summary of configuration parameters
    """
    print("="*80)
    print("SIMULATION CONFIGURATION SUMMARY")
    print("="*80)
    
    geo = config['geometry']
    print(f"\nGEOMETRY:")
    print(f"  Reflector Area: {geo.A_c} m²")
    print(f"  Receiver Diameter: {geo.D_r*1000} mm")
    print(f"  Receiver Aperture Area: {geo.A_r} m²")
    print(f"  Hydraulic Diameter: {geo.D_h*1000} mm")
    print(f"  Number of Fins: {geo.N_fins}")
    
    opt = config['optical']
    print(f"\nOPTICAL PARAMETERS:")
    print(f"  Optical Efficiency: {opt.eta_opt}")
    print(f"  Coating Absorptivity: {opt.alpha}")
    print(f"  Sun Temperature: {opt.T_s} K")
    
    print(f"\nTEST CONDITIONS:")
    print(f"  Mass Flow Rates: 0.025, 0.033, 0.042 kg/s")
    print(f"  Time Steps: 10 (09:00 to 13:30)")
    print(f"  Solar Radiation Range: {config['data'].I_b.min()}-{config['data'].I_b.max()} W/m²")
    
    print(f"\nVALIDATION TARGETS:")
    print(f"  Peak η_th: 59.8%, 67.9%, 71.0%")
    print(f"  Avg η_th: 42.0%, 44.4%, 47.7%")
    print(f"  Avg U_L: 227, 211, 205 W/m²K")
    print(f"  Avg h: 182, 213, 242 W/m²K")
    
    print("\n" + "="*80)


# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    # Initialize configuration
    config = initialize_simulation()
    
    # Print summary
    print_configuration_summary(config)
    
    # Print assumptions
    print(config['assumptions'])
    
    # Print deliverables
    print(config['deliverables'])
    
    print("\n" + "="*80)
    print("PARAMETER FILE LOADED SUCCESSFULLY")
    print("="*80)