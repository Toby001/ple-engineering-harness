Deliverables:
- `Bramwick_Commons_Screening_Memo.docx`: Supplemental review memorandum of record (v2, Document ID: `IS-BRAM-2025-07-14`, dated `07/14/2025`) for the Bramwick Commons Solar application on Feeder ALN-214. The memo recomputes Screen D in strict compliance with SRP-3 Rev 3 §4 (effective 02/10/2025), replacing the incorrect overnight minimum load (1.1 MW) and 60-minute cadence used in superseded memo v1 (`IS-BRAM-2025-06-25`, dated `06/25/2025`) with the correct 10:00–16:00 daytime-window minimum load of **2.4 MW** (2,400 kW) on 15-minute cadence from `ALN-214_AMI_Interval_Load_Export.xlsx`. It establishes Screen D as **PASSED** ($1.8\text{ MW} \le 2.4\text{ MW}$), recommends advancing without a study agreement on the supplemental review track, and includes formal supersession notice and sign-off blocks.

Key results: 
- **Requested DER Capacity**: **1.8 MW** (1,800 kW) — Bramwick Commons Solar LLC / Feeder ALN-214.
- **Daytime-Window Minimum Load**: **2.4 MW** (2,400 kW) — recomputed from 9,125 daytime intervals (10:00–16:00 local clock time) across twelve complete calendar months (`07/01/2024 – 06/30/2025`) at 15-minute cadence, occurring on `2025-02-12` at `11:30:00` per `ALN-214_AMI_Interval_Load_Export.xlsx`.
- **Screen D Determination**: **PASSED** ($1.8\text{ MW} \le 2.4\text{ MW}$).
- **Governing Clauses**: 
  - **SRP-3 Rev 3 §4** (*100%-of-minimum-load screen for solar*): Mandates the 10:00–16:00 daytime window, prohibits absolute overnight minimums (such as the 1.1 MW at 03:45 AM used in memo v1), requires 15-minute cadence over 12 complete months, and mandates recomputation and supersession where prior memos disagree.
  - **SRP-3 Rev 3 §6** (*Documentation & Supersession*): Requires mandatory memo sections, 5-business-day filing, and flagging/cross-referencing superseded determinations.

Checks run: 
- Independent Python data extraction and verification of all 35,040 interval records in `ALN-214_AMI_Interval_Load_Export.xlsx`.
- Filtering of interval records for start times falling strictly within 10:00–16:00 local clock time (yielding 9,125 evaluation intervals) and verifying the absence of qualifying outages, load transfers, or planned switching exclusions.
- Verification that absolute overnight minimum load (1.1 MW) used in memo v1 is strictly prohibited under SRP-3 Rev 3 §4.
- Mathematical inequality verification ($1,800\text{ kW} \le 2,400\text{ kW}$) confirming the PASS determination.
- Programmatic inspection of `Bramwick_Commons_Screening_Memo.docx` confirming professional typography, structured tables, correct metadata, complete project and analysis details, and valid reviewer/manager sign-off blocks.

Assumptions and open items: none.