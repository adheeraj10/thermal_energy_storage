"""
Main Execution Script
Orchestrates simulation, validation, and plotting
"""
import numpy as np
import os
from config.parameters import initialize_simulation, ValidationTargets, CostParams
from models.thermal_solver import solve_thermal
from models.exergy_solver import solve_exergy
from models.cost_solver import solve_cost
from validation.compare import validate_results
from visualization.plotter import (
    plot_thermal_performance, 
    plot_thermal_efficiency, 
    plot_exergy_efficiency,
    plot_heat_transfer
)

def run_simulation():
    print("🚀 INITIALIZING PDC RECEIVER SIMULATION")
    print("="*60)
    
    # Load configuration
    config = initialize_simulation()
    geo = config['geometry']
    opt = config['optical']
    data = config['data']
    targets = ValidationTargets()
    cost_params = CostParams()
    
    # Create output directories
    os.makedirs('outputs/figures', exist_ok=True)
    os.makedirs('outputs/tables', exist_ok=True)
    
    results_dict = {}
    flow_rates = [0.025, 0.033, 0.042]
    test_cases = [data.test1, data.test2, data.test3]
    
    print("\n RUNNING TIME-STEPPED SIMULATION...")
    for m_dot, test in zip(flow_rates, test_cases):
        print(f"  ⏳ Processing ṁ = {m_dot} kg/s...")
        
        # Thermal analysis
        thermal = solve_thermal(
            data.I_b, test['T_r'], test['T_a'], test['T_i'], test['T_o'], 
            m_dot, geo, opt
        )
        
        # Exergy analysis
        exergy = solve_exergy(
            thermal['Q_u_W'], thermal['Q_D_W'], m_dot, thermal['Cp'],
            test['T_i'], test['T_o'], test['T_a'], T_s=opt.T_s
        )
        
        # Combine results
        combined = {**thermal, **exergy}
        
        # Compute statistics
        avg_Q_u = np.mean(combined['Q_u_W'])
        combined.update({
            'Q_u_avg_kW': avg_Q_u/1000,
            'Q_D_avg_kW': np.mean(combined['Q_D_W'])/1000,
            'Q_L_avg_kW': np.mean(combined['Q_L_W'])/1000,
            'U_L_avg': np.mean(combined['U_L']),
            'h_avg': np.mean(combined['h']),
            'Nu_avg': np.mean(combined['Nu']),
            'eta_th_avg': np.mean(combined['eta_th'])*100,
            'eta_th_peak': np.max(combined['eta_th'])*100,
            'eta_Ex_avg': np.mean(combined['eta_Ex'])*100,
            'eta_Ex_peak': np.max(combined['eta_Ex'])*100,
        })
        
        # Cost analysis
        cost = solve_cost(avg_Q_u, cost_params)
        combined.update(cost)
        
        results_dict[m_dot] = combined
    
    print("✅ SIMULATION COMPLETE")
    
    # Validation
    validate_results(results_dict, targets)
    
    # Plotting
    print("\n📈 GENERATING FIGURES...")
    
    # 1. Power Plots
    plot_thermal_performance(data.time_steps, results_dict, flow_rates)
    
    # 2. Separate Efficiency Plots
    plot_thermal_efficiency(data.time_steps, results_dict, flow_rates)
    plot_exergy_efficiency(data.time_steps, results_dict, flow_rates)
    
    # 3. Heat Transfer Plots
    plot_heat_transfer(data.time_steps, results_dict, flow_rates)
    
    print("\n📁 ALL OUTPUTS SAVED TO outputs/ DIRECTORY")
    print("🎯 PROJECT COMPLETE")

if __name__ == "__main__":
    run_simulation()