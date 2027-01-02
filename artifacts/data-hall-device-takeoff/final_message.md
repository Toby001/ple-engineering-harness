Deliverables:
- `/filesystem/final_batch4__electrical_task17_ec_0205_d100__blind/output/submission.zip`: Standard ZIP archive containing `takeoff.csv`, `locations.csv`, `bom.csv`, `register.csv`, and `basis.md`.

Key results: 
- **Basket Total**: $19,123.65 (governing clause: Takeoff Criteria Manual Section 3.3 and 4.5).
- **Total Takeoff Items**: 17 device type marks across E-201–E-204, E-211, and E-231–E-233 (governing clause: E-01, E-02).
- **Spare Stock & Carton Rounding**: 5% spare stock added to required quantities and rounded up to whole cartons for all purchase rows (governing clause: OPR Clause 4, E-18, E-19).

Checks run:
- Verified that the sum of extended prices for all attribution rows in `bom.csv` equals the stated Basket Total ($19,123.65) and satisfies the $1.00 / 0.1% tolerance band (Criterion E-21).
- Confirmed that total per-type quantities in `takeoff.csv` exactly equal the sum of condition-specific counts in `locations.csv` and attribution rows in `bom.csv` (Criterion E-01, E-09, E-10).
- Inspected ZIP archive contents to ensure all 5 required files are present under their exact required paths and formats.
- Verified that all 23 clauses (E-01 through E-22) of Section 5 of the takeoff criteria manual are fully mapped in `register.csv`.

Assumptions and open items:
- None.