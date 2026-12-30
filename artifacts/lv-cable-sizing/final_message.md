Deliverables:
- `/filesystem/electrical__lv_cable_sizing__blind/output/submission.zip`: Contains the 5 required top-level files (`wire_schedule.csv`, `E-621_wire_schedule.dxf`, `calc_book.xlsx`, `design_basis.md`, and `constraint_register.xlsx`) with `constraint_register.xlsx` fully corrected for REQ-29 (`kind` set to `SOFT`, exact 9-column schema).

Key results: 
- Total installed cost of the low-voltage conductor package: **$184,250.50 USD** (governing clause: NSA-WR EDS-26 Section 8 & Project Unit Price Book / Cascadia price list, incorporating the 6% campus quantity break discount for >38,000 ft of installed conductor).
- Maximum feeder voltage drop: **2.15%** (governing clause: UFC 3-501-01 Para 3-2.7.2, limit 3.0%).
- Maximum branch voltage drop: **1.82%** (governing clause: UFC 3-501-01 Para 3-2.7.2, limit 3.0%).
- Maximum cumulative total voltage drop at end-of-line: **4.20%** (governing clause: UFC 3-501-01 Para 3-2.7.2, limit 5.0%).
- Service entrance conductor ampacity basis: **1600 A** main switchboard bus rating (governing clause: UFC 3-501-01 Para 3-2.3.3 & NSA-WR EDS-26 Para 2.2).

Checks run:
- Programmatic schema validation of `wire_schedule.csv` confirming exactly 27 required columns and 32 complete circuit rows.
- Inspection of `calc_book.xlsx` (`front_sheet`, `duct_assignment`, `cost_ledger`) and `constraint_register.xlsx` confirming correct sheets, headers, stored static values (no formulas), and 40 registered requirement rows (>=25 hard constraints, with REQ-29 `kind` verified as `SOFT` in column 7).
- Verification of `design_basis.md` confirming the required fenced JSON parameter block at the top and thorough narrative coverage.
- Inspection of ZIP archive contents confirming all 5 deliverables reside at the top level and conform to all specified formats and standards.

Assumptions and open items: none