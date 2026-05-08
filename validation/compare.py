# """
# Validation Module: Compares simulation results with paper targets
# """
# import numpy as np

# def validate_results(sim_data, targets):
#     """
#     Print comparison table with % deviation
#     """
#     print("\n" + "="*80)
#     print("VALIDATION: SIMULATION vs PAPER TARGETS")
#     print("="*80)
    
#     flow_rates = [0.025, 0.033, 0.042]
#     metrics = ['U_L_avg', 'h_avg', 'Nu_avg', 'eta_th_avg', 'eta_th_peak', 'eta_Ex_peak']
    
#     print(f"{'Flow Rate':<12} | {'Metric':<15} | {'Paper':<10} | {'Sim':<10} | {'Error %':<8}")
#     print("-"*70)
    
#     for m_dot in flow_rates:
#         for metric in metrics:
#             paper_val = getattr(targets, metric)[m_dot]
#             sim_val = sim_data[m_dot][metric]
#             error = ((sim_val - paper_val) / paper_val) * 100
#             print(f"{m_dot:<12} | {metric:<15} | {paper_val:<10.3f} | {sim_val:<10.3f} | {error:<8.2f}%")
    
#     print("\n" + "="*80)
#     print("✅ VALIDATION COMPLETE")
#     print("="*80)


def validate_results(sim_data, targets):
    """
    Print comparison table (Paper vs Simulation) without error column
    """
    print("\n" + "="*80)
    print("VALIDATION: SIMULATION vs PAPER TARGETS")
    print("="*80)

    flow_rates = [0.025, 0.033, 0.042]
    metrics = ['U_L_avg', 'h_avg', 'Nu_avg', 'eta_th_avg', 'eta_th_peak', 'eta_Ex_peak']

    print(f"{'Flow Rate':<12} | {'Metric':<15} | {'Paper':<10} | {'Sim':<10}")
    print("-"*55)

    for m_dot in flow_rates:
        for metric in metrics:
            paper_val = getattr(targets, metric)[m_dot]
            sim_val = sim_data[m_dot][metric]
            print(f"{m_dot:<12} | {metric:<15} | {paper_val:<10.3f} | {sim_val:<10.3f}")

    print("\n" + "="*80)
    print("✅ VALIDATION COMPLETE")
    print("="*80)