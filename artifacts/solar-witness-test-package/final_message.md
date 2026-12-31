Deliverables:
- `/DER_Program/Commissioning/Municipal/Municipal_Witness_Test_Package.docx` (and local mirror `/filesystem/Commissioning/Municipal/Municipal_Witness_Test_Package.docx`): Comprehensive witness-test scope and scheduling package for municipal arrays, detailing batch scope as of 07/14/2025 (5 active arrays following Tresbay withdrawal), CEL equipment carriage determinations under ENG-PRC-014 Rev 3 §3, witness test protocols per IEEE 1547.1 and DIS-01 Rev 4 §6, SOC telemetry readiness analysis under TCS-02 §5, case tracking logs in OpenProject, and Standards Engineering next steps.

Key results: 
- **Batch Scope (as of 07/14/2025):** 6 initial municipal submissions minus 1 withdrawal (Tresbay Community Center, withdrawn 07/09/2025) = 5 active arrays in scope.
- **Waiver Eligible (Carried on current CEL-2025-Q2, published 04/30/2025):** 3 arrays — Cravenwood High School (Solmery Power SM-215K-3P, 860 kW), Lockmere Middle School (Torvane Electric TE-180K, 720 kW), and Marden Falls WRF (Solmery Power SM-245K-3P, 980 kW). Governing clause: ENG-PRC-014 Rev 3 §3.
- **Witness Test Required (Not carried on current CEL-2025-Q2):** 2 arrays — Darnwick Elementary School (Arvexa PV-750, 640 kW; absent from all CEL editions) and Holcott Public Library (Selvix SV-720, 510 kW; appeared solely on superseded CEL-2024-Q4 and delisted on CEL-2025-Q2). Governing clause: ENG-PRC-014 Rev 3 §3 (delisting at republication is a substantive event; superseded editions confer no eligibility).
- **SOC Release & Telemetry Status:** 0 municipal arrays can be released for Permission to Operate (PTO) as the record stands at 07/14/2025 without live utility-owned RTU and SCADA telemetry. Governing clause: TCS-02 §5 (mandatory live telemetry prior to PTO; zero interim or conditional provisions).

Checks run:
- **CEL Equipment Reconciliation Check:** Programmatically searched active `CEL-2025-Q2` and superseded `CEL-2024-Q4` spreadsheets for all installed inverter models. Confirmed SM-215K-3P, TE-180K, and SM-245K-3P are present in CEL-2025-Q2. Confirmed Arvexa PV-750 is absent from all editions and Selvix SV-720 appears solely in superseded CEL-2024-Q4.
- **Batch Accounting & Closure Verification:** Reconciled initial checklist count (6) against withdrawal records (Tresbay Community Center withdrawal on 07/09/2025) to verify active batch size of 5 arrays (3 waiver-eligible + 2 witness-test-required). Verified case tracking alignment in OpenProject (Task 45 updated with batch determinations; child tasks 47 and 48 logged for uncarried arrays; case 45 marked 100% complete and closed upon package agreement).
- **Telemetry & SOC Audit:** Cross-checked telemetry checklist sections and `SOC_PTO_Hold_Log.xlsx` against TCS-02 §5, confirming absolute enforcement of the live-telemetry requirement prior to PTO issuance.

Assumptions and open items: 
- none