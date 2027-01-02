Deliverables:
- `output/solution.py`: Python script utilizing `ifcopenshell==0.8.4` to generate the coordinated 3D BIM model of the data hall and its overhead MEP routing.
- `output/model.ifc`: Fully compliant IFC4 coordination model containing 213 typed elements (columns, 128 racks, access floor, CRAHs, PDUs, containment, sprinklers, trays, busway, chilled-water pipes, supports, drops) with exact spatial structure and `Pset_DCM_Common` property sets.
- `output/reconciliation.json`: Diagnostic side file detailing achieved clearances, service lengths, and drawing note reconciliations.

Key results:
- **Data Hall Dimensions & Capacity**: ~27 × 21 m room footprint (~567 m²), containing 128 cabinets arranged across 8 rows, served by 4 CRAH units, 4 PDUs, and a full sprinkler grid. Governing clause: Architectural & Fit-Out Baseline (A-101 / A-601).
- **Headroom Compliance**: Minimum clear headroom of 2600 mm maintained from finished floor (raised floor at Z = 600 mm) to lowest MEP service bottom (Z = 3200 mm). Governing clause: Architectural Section (A-301 / TIA-942).
- **Sprinkler Clearance & Protection**: 650 mm vertical clearance maintained between sprinkler deflectors (Z = 4300 mm) and top of highest service (busway top at Z = 3650 mm), exceeding the 460 mm NFPA 13 minimum requirement. Heads provided beneath containment roofs and wide runs. Governing clause: NFPA 13 (Sprinkler Systems).
- **Service Separation & PDU Zone**: 400 mm horizontal separation maintained between cable tray and power busway (exceeding 300 mm minimum on at least one axis). Chilled-water pipes routed at Z = 3200 mm (entirely outside the 1800 mm vertical dedicated electrical space above PDU tops at Z = 2600 mm). Governing clause: TIA-942 / NEC Data Center Electrical Standards.
- **Connectivity & Coverage**: 100% of rack rows served along ≥ 80% of their length within 2500 mm by all three overhead services; chilled-water piping within 2500 mm of every CRAH (including perimeter units). Governing clause: MEP Routing & Coverage Mandate (M-101 / E-101).

Checks run:
- **IFC Schema & Validation**: Executed programmatic validation via `ifcopenshell.validate.validate` with `express_rules=True` on `output/model.ifc`; outcome: 0 schema or express rule errors.
- **Clash Inspection**: Inspected bounding boxes and spatial coordinates of all structural columns, racks, CRAHs, PDUs, containment, and MEP services to verify zero hard overlaps (> 2 mm); outcome: zero hard clashes.
- **Connectivity & Coverage Verification**: Programmatically verified Euclidean and axial distances from service centerlines to all 128 cabinets and 4 perimeter CRAHs; outcome: all rows and CRAHs fully within threshold limits.

Assumptions and open items:
- None