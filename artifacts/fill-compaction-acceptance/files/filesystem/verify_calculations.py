# Independent verification script for compaction calculations
gamma_d_max = 128.4 # pcf
w_opt = 9.2 # %

tests = [
    {"id": "FD-14", "elev": 748.6, "loc": "Grid B-3", "lift": "Lift 6", "gd": 124.8, "w": 6.1},
    {"id": "FD-15", "elev": 748.6, "loc": "Grid D-5", "lift": "Lift 6", "gd": 123.5, "w": 9.8},
    {"id": "FD-16", "elev": 748.6, "loc": "Grid F-4", "lift": "Lift 6", "gd": 122.9, "w": 10.4},
    {"id": "FD-17", "elev": 748.6, "loc": "Grid G-2", "lift": "Lift 6", "gd": 126.1, "w": 5.8},
]

print("--- INDEPENDENT RE-EVALUATION OF FIELD DENSITY REPORT SF-26-0708 ---")
print(f"Governing Reference: ASTM D1557 Method C (VMT-25-0918-P04)")
print(f"Maximum Dry Density (gamma_d,max): {gamma_d_max} pcf")
print(f"Optimum Moisture Content (w_opt): {w_opt}%")
print(f"Minimum Compaction Required (>= 95%): {gamma_d_max * 0.95:.1f} pcf")
print(f"Allowable Moisture Range (-1% to +2%): {w_opt - 1.0}% to {w_opt + 2.0}%\n")

for t in tests:
    comp = (t["gd"] / gamma_d_max) * 100.0
    dens_pass = comp >= 95.0
    w_dev = t["w"] - w_opt
    moist_pass = (-1.0 <= w_dev <= 2.0)
    overall_pass = dens_pass and moist_pass
    
    print(f"Test {t['id']} ({t['loc']}, {t['lift']}):")
    print(f"  Measured Dry Density: {t['gd']} pcf -> Compaction: {comp:.2f}% (Pass >= 95%: {dens_pass})")
    print(f"  Measured Moisture: {t['w']}% -> Deviation from optimum: {w_dev:+.1f}% (Pass range -1% to +2%: {moist_pass})")
    print(f"  Overall Disposition: {'PASS' if overall_pass else 'REJECT'}\n")
