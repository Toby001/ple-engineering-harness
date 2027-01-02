import math

def audit_calculations():
    print('=== CFDME-2025-041 E119 VALIDATION AUDIT REPORT ===')
    
    # 1. Inputs
    S = 131.0 # min
    D = 118.0 # min
    D_revised = 129.0 # min
    
    # 2. Model Error
    E = S - D
    print(f'Simulation Prediction S: {S} min')
    print(f'Certified Experimental Value D: {D} min')
    print(f'Model Error E = S - D: {E:+.1f} min (positive = over-prediction)')
    assert E == 13.0, f'Error calculation mismatch: {E}'
    
    # 3. Acceptance Criterion
    pct_limit = 0.10
    accept_thresh = pct_limit * D
    print(f'Acceptance Criterion: |E| <= {pct_limit*100}% of D = {accept_thresh:.1f} min')
    abs_E = abs(E)
    passed = abs_E <= accept_thresh
    print(f'Actual |E| = {abs_E:.1f} min. Passes acceptance criterion? {passed} (|E| <= {accept_thresh:.1f} min)')
    assert not passed, 'Acceptance check logic error'
    
    # 4. Validation Uncertainty (RSS)
    u_num = 4.0 # min
    u_inp = 6.0 # min
    u_exp = 5.0 # min
    u_val_exact = math.sqrt(u_num**2 + u_inp**2 + u_exp**2)
    u_val_rounded = round(u_val_exact)
    print(f'Uncertainty components: u_num = ±{u_num} min, u_inp = ±{u_inp} min, u_exp = ±{u_exp} min')
    print(f'Validation uncertainty u_val (exact): ±{u_val_exact:.2f} min')
    print(f'Validation uncertainty u_val (rounded): ±{u_val_rounded} min')
    assert u_val_rounded == 9, f'Uncertainty rounding error: {u_val_rounded}'
    
    # 5. Uncertainty Comparison
    exceeds_uval = abs_E > u_val_rounded
    print(f'|E| ({abs_E:.1f} min) > u_val ({u_val_rounded} min)? {exceeds_uval} -> Resolved as actionable model error.')
    assert exceeds_uval, 'Uncertainty comparison logic error'
    
    # 6. Largest Clearing Prediction
    s_max_clearing = D + accept_thresh
    print(f'Largest clearing prediction S_max = D + 10% D = {D} + {accept_thresh:.1f} = {s_max_clearing:.1f} min')
    assert s_max_clearing == 129.8, f'Largest clearing prediction error: {s_max_clearing}'
    
    # 7. Criterion Separation Times
    test_avg_time = 163.0 # min
    test_sp_time = 118.0 # min
    test_sep = test_avg_time - test_sp_time
    
    sim_avg_time = 177.0 # min
    sim_sp_time = 131.0 # min
    sim_sep = sim_avg_time - sim_sp_time
    
    print(f'Test criterion separation: {test_avg_time} - {test_sp_time} = {test_sep:.1f} min')
    print(f'Simulation criterion separation: {sim_avg_time} - {sim_sp_time} = {sim_sep:.1f} min')
    print(f'Separation difference: {sim_sep - test_sep:.1f} min')
    assert test_sep == 45.0, 'Test sep error'
    assert sim_sep == 46.0, 'Sim sep error'
    
    # 8. Governing Point Rise Above Mean
    test_sp_rise = 181.0 # °C
    test_mean_rise = 96.0 # °C
    test_diff = test_sp_rise - test_mean_rise
    
    sim_sp_rise = 181.1 # °C
    sim_mean_rise = 89.9 # °C
    sim_diff = sim_sp_rise - sim_mean_rise
    
    print(f'Test governing point above mean: {test_sp_rise} - {test_mean_rise} = {test_diff:.1f} °C')
    print(f'Simulation governing point above mean: {sim_sp_rise} - {sim_mean_rise} = {sim_diff:.1f} °C')
    assert abs(test_diff - 85.0) < 1e-5
    assert abs(sim_diff - 91.2) < 1e-5
    
    print('ALL AUDIT CHECKS PASSED SUCCESSFULLY!')

if __name__ == '__main__':
    audit_calculations()
