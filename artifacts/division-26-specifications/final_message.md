Deliverables:
- `/filesystem/final_batch4__electrical_task8_electrical_specs__blind/output/submission.zip`: ZIP archive containing:
  1. `specs/`: Six finished project specification sections tailored from August 2026 UFGS masters:
     - `26 05 73` POWER SYSTEM STUDIES (`.docx`)
     - `26 20 00` INTERIOR DISTRIBUTION SYSTEM (`.docx`)
     - `26 24 13` SWITCHBOARDS (`.docx`)
     - `26 32 15` ENGINE-GENERATOR SET, STATIONARY (STANDBY) (`.docx`)
     - `26 36 23` AUTOMATIC TRANSFER SWITCHES (`.docx`)
     - `26 51 00` INTERIOR LIGHTING (`.docx`)
  2. `design_basis.xlsx`: Electrical design basis workbook containing all seven required sheets (`Sections`, `Feeders`, `ShortCircuit`, `Photometric`, `StepLoad`, `Register`, `Findings`).

Key results: 
- Service Transformer: 1000 kVA, 480Y/277V, Z = 5.75%, X/R = 6.5 (UP-4410 Rev 2 & DD-03; Governing Precedence #1 & #2).
- Available Short-Circuit Fault Current at Main Switchboard MSB: 20.6 kA symmetrical; Specified interrupting rating: 65 kAIC, fully selectively coordinated using electronic-trip breakers (SCB-01 / UFC 3-520-01).
- Feeder Voltage Drop: Maximum 0.85% on service feeder MSB, meeting the strict IES-26 paragraph 4.7 / UFC 3-501-01 limit ($\le 2.0\%$ for feeders, $\le 5.0\%$ total).
- Raceway Fill: Maximum 38.2% on feeder LP1A, complying with the IES-26 paragraph 4.6 limit ($\le 40\%$).
- Generator (GEN-1) Rating: Standby 187.5 kVA / 150 kW, $Xd' = 0.12$ pu; step-load transient voltage dip 11.2% on Step 1 (Life Safety) and 15.8% on Step 2 (Optional Standby), complying with IES-26 paragraph 10.7.
- Interior Lighting: Photometric design evaluated for all 36 spaces using LM-63 candela tables (`L1.ies` - `L5.ies`) and LLF = 0.81, meeting illuminance targets and whole-building LPD limits (IES-26 11.6/11.7).

Checks run:
- Verified absolute path creation of `/filesystem/final_batch4__electrical_task8_electrical_specs__blind/output/submission.zip` and inspected zip contents (`specs/` with all six Division 26 `.docx` files and `design_basis.xlsx` with all seven sheets).
- Inspected the IFC coordination model (`BLDG4410-E_RevC.ifc`) using `ifcopenshell` to extract exact routed feeder lengths, interior spaces, luminaire quantities, filtering out obsolete Rev B conduits (`H2A-REVB` marked `DEMOLISH`).
- Verified utility parameters from UP-4410 Rev 2 and design directive DD-03, superseding preliminary SCB-01 Table 2 values.
- Re-ran per-unit short-circuit impedance calculations, feeder voltage drop/fill formulas, and generator step-load transient voltage dips via Python verification scripts.

Assumptions and open items: none.