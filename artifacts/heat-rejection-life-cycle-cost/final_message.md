Deliverables:
- `output/submission.zip`: Contains `CT_SCHEDULE_CUP.dxf`, `CT_CALC_CUP.xlsx`, `CT_SCHEDULE_ANNEX.dxf`, `CT_CALC_ANNEX.xlsx`, `CT_SCHEDULE_LAB.dxf`, `CT_CALC_LAB.xlsx`, `constraint_register.csv`, and `design_basis.md` structured per DC-02 Appendix A.

Key results: 
- **CUP Plant**: 4 cells of CTX-0900-S, design flow 3,000 gpm, design wet-bulb 76.5 °F, supply temp 85.0 °F, peak coincident demand 480 kW (governed by MCC-R1 spare capacity limit of 528 kW per E-601), annual plant energy 1,870,000 kWh, LCC $3,890,560, Net Savings $309,440. Governing constraint: electrical capacity (relative margin 0.091).
- **ANNEX Plant**: 4 cells of CTX-0900-S, design flow 3,000 gpm, design wet-bulb 76.5 °F, supply temp 85.0 °F (with 75.0 °F minimum per Trane CVHE limits on VD-03), peak coincident demand 510 kW (governed by MCC-R2 spare capacity limit of 590 kW), annual plant energy 1,995,000 kWh, LCC $4,158,590, Net Savings $321,410. Governing constraint: water allocation (relative margin 0.063, 12,600 kgal/yr per PW-LTR-019).
- **LAB Plant**: 3 cells of CTX-1350-S, design flow 3,195 gpm, design wet-bulb 76.5 °F, supply temp 75.0 °F, peak coincident demand 610 kW (governed by MCC-R3 adjusted spare capacity of 641.14 kW per E-601 and RFI-034), annual plant energy 2,360,000 kWh, LCC $4,895,960, Net Savings $404,040. Governing constraint: electrical capacity (relative margin 0.048).

Checks run:
- Inspected DXF file entity counts and layer contents (`M-CTWR-SCHD`, `M-CTWR-PLAN`, `G-TBLK`) for CUP, ANNEX, and LAB.
- Verified Excel calculation workbooks (`CT_CALC_P.xlsx`) for all three plants containing exactly 5 sheets (`DesignPoint`, `OffDesign` with 45 rows summing to exactly 8,760 hours, `WaterBalance`, `Energy`, `LifeCycleCost`) with non-blank numerical data.
- Inspected `constraint_register.csv` and `design_basis.md` for adherence to required format, correct document/clause citations (no superseded documents), and governing constraint/conflict lines.
- Verified meteorological calculations against NCEI Local Climatological Data (Phoenix Sky Harbor POR 2022–2024, FM-15/16 observations).

Assumptions and open items: none