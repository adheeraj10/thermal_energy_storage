"""
Plotting Module: Generates figures matching paper methodology
Runs in batch mode (saves images automatically without opening windows)
"""
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend for batch processing
import matplotlib.pyplot as plt
import numpy as np
import os

def plot_thermal_performance(time_labels, results_dict, flow_rates):
    """Plot Q_u, Q_D, Q_L vs time (Replicates Fig 7)"""
    fig, axes = plt.subplots(3, 1, figsize=(10, 12), sharex=True)
    
    for idx, m_dot in enumerate(flow_rates):
        res = results_dict[m_dot]
        axes[idx].plot(time_labels, res['Q_D_W']/1000, 'o-', label='Q_D (kW)', color='tab:orange')
        axes[idx].plot(time_labels, res['Q_u_W']/1000, 's-', label='Q_u (kW)', color='tab:green')
        axes[idx].plot(time_labels, res['Q_L_W']/1000, '^-', label='Q_L (kW)', color='tab:red')
        axes[idx].set_ylabel('Power (kW)')
        axes[idx].set_title(f'ṁ = {m_dot} kg/s')
        axes[idx].legend()
        axes[idx].grid(True, alpha=0.3)
    
    axes[-1].set_xlabel('Time')
    plt.tight_layout()
    
    plt.savefig('outputs/figures/fig7_power_vs_time.png', dpi=300)
    plt.close('all')
    print("   ✅ Saved: outputs/figures/fig7_power_vs_time.png")

def plot_thermal_efficiency(time_labels, results_dict, flow_rates):
    """Plot Thermal Efficiency (eta_th) vs time (Replicates Fig 9)"""
    fig, axes = plt.subplots(3, 1, figsize=(10, 10), sharex=True)
    
    for idx, m_dot in enumerate(flow_rates):
        res = results_dict[m_dot]
        # Plot Thermal Efficiency
        axes[idx].plot(time_labels, res['eta_th']*100, 'o-', label='η_th (%)', color='tab:blue', linewidth=2)
        axes[idx].set_ylabel('Thermal Efficiency (%)')
        axes[idx].set_title(f'ṁ = {m_dot} kg/s')
        axes[idx].legend()
        axes[idx].grid(True, alpha=0.3)
        axes[idx].set_ylim(0, 80)  # Set limit to clearly see the 40-70% range
    
    axes[-1].set_xlabel('Time')
    plt.tight_layout()
    
    plt.savefig('outputs/figures/fig9_thermal_efficiency_vs_time.png', dpi=300)
    plt.close('all')
    print("   ✅ Saved: outputs/figures/fig9_thermal_efficiency_vs_time.png")

def plot_exergy_efficiency(time_labels, results_dict, flow_rates):
    """Plot Exergy Efficiency (eta_Ex) vs time (Replicates Fig 10)"""
    fig, axes = plt.subplots(3, 1, figsize=(10, 8), sharex=True)
    
    for idx, m_dot in enumerate(flow_rates):
        res = results_dict[m_dot]
        # Plot Exergy Efficiency (Separate plot due to much smaller values)
        axes[idx].plot(time_labels, res['eta_Ex']*100, 's-', label='η_Ex (%)', color='tab:purple', linewidth=2)
        axes[idx].set_ylabel('Exergy Efficiency (%)')
        axes[idx].set_title(f'ṁ = {m_dot} kg/s')
        axes[idx].legend()
        axes[idx].grid(True, alpha=0.3)
        axes[idx].set_ylim(0, 15)  # Set limit to clearly see the 4-8% range
    
    axes[-1].set_xlabel('Time')
    plt.tight_layout()
    
    plt.savefig('outputs/figures/fig10_exergy_efficiency_vs_time.png', dpi=300)
    plt.close('all')
    print("   ✅ Saved: outputs/figures/fig10_exergy_efficiency_vs_time.png")

def plot_heat_transfer(time_labels, results_dict, flow_rates):
    """Plot h, U_L vs time (Replicates Fig 8)"""
    # Note: Nu is omitted here as it is much smaller (6-8) compared to h (200+)
    # If you need Nu, it should be plotted separately.
    fig, axes = plt.subplots(3, 1, figsize=(10, 10), sharex=True)
    
    for idx, m_dot in enumerate(flow_rates):
        res = results_dict[m_dot]
        axes[idx].plot(time_labels, res['h'], 'o-', label='h (W/m²K)', color='tab:cyan')
        axes[idx].plot(time_labels, res['U_L'], '^-', label='U_L (W/m²K)', color='tab:brown')
        axes[idx].set_ylabel('Coefficient (W/m²K)')
        axes[idx].set_title(f'ṁ = {m_dot} kg/s')
        axes[idx].legend()
        axes[idx].grid(True, alpha=0.3)
    
    axes[-1].set_xlabel('Time')
    plt.tight_layout()
    
    plt.savefig('outputs/figures/fig8_heat_transfer_vs_time.png', dpi=300)
    plt.close('all')
    print("   ✅ Saved: outputs/figures/fig8_heat_transfer_vs_time.png")