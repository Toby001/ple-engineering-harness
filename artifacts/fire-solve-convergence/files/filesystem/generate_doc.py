import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def create_document():
    doc = docx.Document()

    # Set page margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    # Style definitions
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Calibri'
    normal_style.font.size = Pt(11)
    normal_style.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
    normal_style.paragraph_format.line_spacing = 1.15
    normal_style.paragraph_format.space_after = Pt(4)

    # Header / Letterhead block
    p_header = doc.add_paragraph()
    p_header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r_firm = p_header.add_run("THE CFD MECHANICAL ENGINEER, LLC\n")
    r_firm.bold = True
    r_firm.font.size = Pt(10)
    r_firm.font.color.rgb = RGBColor(0x55, 0x55, 0x55)
    r_addr = p_header.add_run("4820 E River Rd, Suite 220, Tucson, AZ 85718 | AZ PE #48213\nwww.thecfdme.com")
    r_addr.font.size = Pt(9)
    r_addr.font.color.rgb = RGBColor(0x77, 0x77, 0x77)

    # Horizontal rule after letterhead
    p_hr = doc.add_paragraph()
    p_hr_run = p_hr.add_run("―" * 55)
    p_hr_run.font.color.rgb = RGBColor(0x00, 0x33, 0x66)
    p_hr_run.bold = True
    p_hr.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_hr.paragraph_format.space_after = Pt(12)

    # Document Title
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r_title = p_title.add_run("SIGNED DISPOSITION ON THIRD STEADY-SOLVE ATTEMPT\nCFDME-2025-041 OCOTILLO WUI WILDFIRE, PHASE 1")
    r_title.bold = True
    r_title.font.size = Pt(16)
    r_title.font.color.rgb = RGBColor(0x00, 0x33, 0x66)
    p_title.paragraph_format.space_after = Pt(12)

    # Administrative Block Table
    table_meta = doc.add_table(rows=5, cols=2)
    table_meta.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("Project Number:", "CFDME-2025-041 (Ocotillo WUI Wildfire, Phase 1)"),
        ("Document Path:", "/filesystem/CFDME-2025-041_transient_solve_disposition_revA.docx"),
        ("Date:", "10/10/2025"),
        ("Author / Reviewing Engineer:", "Gordon Selby, PE (Technical Director & Owner, AZ PE #48213)"),
        ("Technical Reviewer:", "Marguerite Falk, PE (Technical Director & Reviewing Engineer, AZ PE #42798)")
    ]
    for i, (k, v) in enumerate(meta_data):
        row = table_meta.rows[i]
        row.cells[0].paragraphs[0].add_run(k).bold = True
        row.cells[0].paragraphs[0].runs[0].font.size = Pt(10)
        row.cells[1].paragraphs[0].add_run(v)
        row.cells[1].paragraphs[0].runs[0].font.size = Pt(10)
    
    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    # Helper function for headings
    def add_heading_1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        run = p.add_run(text)
        run.bold = True
        run.font.size = Pt(13)
        run.font.color.rgb = RGBColor(0x00, 0x33, 0x66)
        return p

    def add_heading_2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(2)
        run = p.add_run(text)
        run.bold = True
        run.font.size = Pt(11.5)
        run.font.color.rgb = RGBColor(0x44, 0x44, 0x44)
        return p

    # Section 1
    add_heading_1("1. Purpose, Administrative Context, and Executive Disposition")
    doc.add_paragraph(
        "This technical note provides the formal signed engineering disposition on the third steady-solve attempt "
        "(log.solve_20251009_attempt3.txt) executed for project CFDME-2025-041 (Ocotillo WUI Wildfire, Phase 1) "
        "prior to the initiation of any fourth solve attempt by Mulshi Simulation Labs. This document is issued on "
        "10/10/2025 by Gordon Selby, PE, reviewing engineer of record, and is governed by firm standards including "
        "CFDME_Modeling_Standards_Fire_rev4.pdf, CFDME_QA_Verification_Standard_rev3.pdf, and CFDME_Units_SOP_rev2.pdf."
    )
    doc.add_paragraph(
        "Executive Disposition: The third steady-solve attempt is DISMISSED and REJECTED. Reattempting a steady-state "
        "RANS solution for a buoyant reacting fire plume is fundamentally non-compliant with firm modeling standards "
        "and hydrodynamic reality. No steady solution exists for buoyant reacting fire plumes due to inherent limit-cycling "
        "and vortex shedding. Mulshi is directed to abort all further steady-state solve attempts and proceed immediately "
        "with the authorized transient Large Eddy Simulation (LES) governed by fireFoam and the time-control parameters "
        "detailed in Section 4 of this disposition."
    )

    # Section 2
    add_heading_1("2. Attempt 3 Residual Plateau & Plume Dynamics Analysis")
    doc.add_paragraph(
        "Analysis of the solver log for the third attempt (log.solve_20251009_attempt3.txt) reveals the following "
        "numerical and physical behaviour across the 800 outer iterations executed on 64 cores under SLURM Job 41304:"
    )
    doc.add_paragraph(
        "• Residual Plateau: During iterations 1–400, residuals exhibited smooth decay. However, from iteration 400 to "
        "800, initial residuals for velocity components (Ux) entered a persistent periodic plateau in the band "
        "3.00 × 10⁻⁴ to 8.00 × 10⁻⁴, while pressure initial residuals plateaued in the band 2.00 × 10⁻⁵ to 3.00 × 10⁻⁵. "
        "Centerline probe monitoring (probe 0 at x = 1.50 m, z = 8.00 m) demonstrated sustained temperature oscillations "
        "of ~40.00 K peak-to-peak and vertical velocity oscillations of ~2.40 m/s."
    )
    doc.add_paragraph(
        "• Theoretical Plume Frequency & Period: Per CFDME_Modeling_Standards_Fire_rev4.pdf §4, the characteristic "
        "fire diameter is D = 3.00 m for the 30.10 MW heat release rate design fire. The empirical Cetegen–Ahmed relationship "
        "governing buoyant plume puffing frequency (f = 1.5 · D⁻¹/² Hz) yields:"
    )
    doc.add_paragraph(
        "    f = 1.5 · (3.00 m)⁻¹/² = 0.87 Hz  (exact: 0.8660 Hz)\n"
        "    T = 1.0 / f = 1.15 s  (exact: 1.1547 s)"
    )
    doc.add_paragraph(
        "• Observed Plume Frequency & Period: The oscillation period recovered from solver probe monitoring during the "
        "attempt 3 plateau was 1.15 s, corresponding to a frequency of 0.87 Hz."
    )
    doc.add_paragraph(
        "• Percentage Agreement: Comparison of the observed puffing frequency (0.87 Hz) against the theoretical Cetegen–Ahmed "
        "prediction (0.87 Hz) yields a variance of 0.00% (100.00% agreement)."
    )

    # Section 3
    add_heading_1("3. Existence of Steady Solution & Setup Evaluation")
    doc.add_paragraph(
        "• Existence of Steady Solution: No steady-state solution exists for buoyant reacting fire plumes. Fire plumes "
        "in the mixed-convection and buoyancy-dominated regimes are inherently oscillatory, characterized by periodic "
        "necking, vortex shedding, and puffing driven by buoyancy-density feedback. Attempting to enforce a steady fixed-point "
        "convergence on an unsteady phenomenon results in residual stagnation (convergence stalling) and limit-cycling."
    )
    doc.add_paragraph(
        "• Delivered Setup Evaluation: Mulshi's delivered case setup (OAS_case_setup_from_DWA.txt) stands in direct "
        "violation of firm standards. The setup inherits solver blocks, freestream conditions, and steady-state numerics "
        "from a non-reacting high-altitude aerospace parent case (CFDME-2024-018, Dry Wash Aerospace)."
    )
    doc.add_paragraph(
        "• Non-Conforming Items: Reusing a non-reacting aerospace parent case and employing a steady-state compressible "
        "RANS solver (rhoSimpleFoam) violates CFDME_Modeling_Standards_Fire_rev4.pdf §3.6 (explicitly prohibiting steady "
        "HVAC/RANS solvers for fire) and §7 (prohibiting cross-regime transfer without a full physics rebuild). The delivered "
        "setup lacks combustion (EDC), radiation (fvDOM), multi-region conjugate heat transfer, and transient time-stepping."
    )

    # Section 4
    add_heading_1("4. Authorized Run Specification & Time-Control Block")
    doc.add_paragraph(
        "The run authorized for Mulshi's execution is a transient Large Eddy Simulation (LES) governed by fireFoam, "
        "built from the firm reference transient control dictionary (/filesystem/Firm/Standards/Reference_Cases/"
        "fireFoam_transient_controlDict.txt) and complying fully with CFDME_Modeling_Standards_Fire_rev4.pdf §3–§4."
    )
    doc.add_paragraph(
        "Authorized Time-Control Block Parameters:\n"
        "• application        fireFoam;\n"
        "• startFrom          latestTime;\n"
        "• startTime          0.00 s;\n"
        "• stopAt             endTime;\n"
        "• endTime            23.00 s  (shortest end time allowed by standard: spans 20 puffing periods after initial transient cleared);\n"
        "• deltaT             0.001 s  (initial time step);\n"
        "• writeControl       adjustableRunTime;\n"
        "• writeInterval      0.0460 s (largest write interval allowed by standard: T / 25 = 1.15 s / 25 = 0.0460 s);\n"
        "• purgeWrite         0;\n"
        "• writeFormat        ascii;\n"
        "• writePrecision     8;\n"
        "• writeCompression   off;\n"
        "• timeFormat         general;\n"
        "• runTimeModifiable  true;\n"
        "• adjustTimeStep     yes;\n"
        "• maxCo              0.90;\n"
        "• maxDeltaT          0.0100 s;"
    )

    # Section 5
    add_heading_1("5. Comparison Against Delivered Time-Control Block")
    doc.add_paragraph(
        "Table 1 contrasts Mulshi's delivered time-control block (OAS_case_setup_from_DWA.txt) against the authorized "
        "transient LES time-control block."
    )

    # Table 1: Comparison
    table_comp = doc.add_table(rows=11, cols=3)
    table_comp.alignment = WD_TABLE_ALIGNMENT.CENTER
    table_comp.style = 'Table Grid'
    hdr_cells = table_comp.rows[0].cells
    hdr_cells[0].paragraphs[0].add_run("ControlDict Parameter").bold = True
    hdr_cells[1].paragraphs[0].add_run("Mulshi Delivered (Attempt 3)").bold = True
    hdr_cells[2].paragraphs[0].add_run("Authorized Transient Run").bold = True

    comp_rows = [
        ("application", "rhoSimpleFoam (steady RANS)", "fireFoam (transient LES)"),
        ("startTime", "0.00 s (iteration 0)", "0.00 s"),
        ("endTime", "3000 (iterations)", "23.00 s (simulated physical time)"),
        ("deltaT", "1.00 (iteration counter)", "0.0010 s (adaptive time step)"),
        ("writeControl", "timeStep", "adjustableRunTime"),
        ("writeInterval", "500 (iterations)", "0.0460 s (T / 25 sampling)"),
        ("purgeWrite", "3", "0"),
        ("writeFormat", "binary", "ascii"),
        ("adjustTimeStep", "no", "yes"),
        ("maxCo / maxDeltaT", "N/A (steady solver)", "maxCo 0.90, maxDeltaT 0.0100 s")
    ]
    for idx, (param, deliv, auth) in enumerate(comp_rows):
        row_cells = table_comp.rows[idx+1].cells
        row_cells[0].paragraphs[0].add_run(param)
        row_cells[1].paragraphs[0].add_run(deliv)
        row_cells[2].paragraphs[0].add_run(auth)

    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    # Section 6
    add_heading_1("6. Mesh, Verification Scope, Carried-Forward Items, and Inlet Settings")
    doc.add_paragraph(
        "• Mesh Identification: Attempt 3 and the authorized runs execute on the production mesh generated via "
        "snappyHexMesh on geometry of record OAS-WUI-01_revC (fine grid, 11,214,862 cells, domain top z = 40.00 m)."
    )
    doc.add_paragraph(
        "• Mesh Verification Scope (Per CFDME_QA_Verification_Standard_rev3 §5–§6): Covers mesh quality metrics "
        "(non-orthogonality max 45.3°, skewness max 1.517, aspect ratio max 5.34, all passing checkMesh) and LES resolution "
        "metrics (plume resolution index D*/dx = 3.76 m / 0.50 m = 7.52, lying within the mandatory [5, 10] band; Pope "
        "resolved-TKE fraction k_res / (k_res + k_sgs) = 0.84 = 84%, exceeding the 80% minimum). It DOES NOT cover physical "
        "validation against E119 test data (governed by Validation Procedure rev 2) nor steady-RANS temporal resolution."
    )
    doc.add_paragraph(
        "• Carried-Forward Items: Geometry of record (OAS-WUI-01_revC) and mesh topology are carried forward from the "
        "delivered package. Geometry and mesh are regime-independent per Modeling Standard §7."
    )
    doc.add_paragraph(
        "• Inlet Defining Settings: The wind inlet shall use atmBoundaryLayerInletVelocity combined with site roughness length, "
        "reference height h = 6.40 m (20-ft reference height), reference wind speeds of 5.00 m/s, 8.00 m/s, and 12.00 m/s "
        "(SOW §3.1 / Scoping memo §2), and companion atmBoundaryLayer turbulence quantities (k, omega) for thermodynamic "
        "and turbulent self-consistency per Modeling Standard §3.2."
    )

    # Section 7
    add_heading_1("7. Cost & Wall Clock Analysis (Firm Projection Basis)")
    doc.add_paragraph(
        "• Projection Basis (Marguerite Falk Eml 10/09/2025): Solver wall clock scales linearly with simulated physical time. "
        "The runtime rate is established from the production grid run of record (40.00 s simulated physical time consumed "
        "5 h 45 m wall clock on 96 cores / cloud burst). The resulting rate is 0.14375 hours per simulated second "
        "(8.625 minutes per simulated second)."
    )
    doc.add_paragraph(
        "• Wall Clock for One Authorized Case: For a simulated physical time of 23.00 s, the solver wall clock is:\n"
        "    23.00 s · 8.625 min/s = 198.375 minutes = 3 hours 18 minutes (3.31 hours)."
    )
    doc.add_paragraph(
        "• Wall Clock for Full Matrix: The Phase 1 SOW §3.1 matrix comprises 6 transient cases (2 wind directions at "
        "3 wind speeds). Total solver wall clock for the full matrix is:\n"
        "    6 cases · 3 h 18 m = 19 hours 50 minutes (19.84 hours)."
    )
    doc.add_paragraph(
        "• Evaluation of Projection Basis: The projection basis can be met under all stated conditions (fixed production grid, "
        "fixed core count, adaptive time step averaging Δt ≈ 0.0010 s with maxCo = 0.90). Time step and Courant constraints "
        "ensure numerical stability without excessive time-step clipping. If unachieved due to queue wait or cluster "
        "provisioning latency, costs are valued at standard engineering billing rates."
    )
    doc.add_paragraph(
        "• Attempt 3 Consumption & Comparison: Attempt 3 consumed 6 hours 41 minutes (401 minutes) of solver wall clock "
        "for 800 steady iterations on 64 cores. This exceeds the wall clock of one full authorized transient case "
        "(3 h 18 m) by more than a factor of two, illustrating the severe computational waste of running non-convergent "
        "steady solvers."
    )
    doc.add_paragraph(
        "• Downstream Usability: The mesh artifact (OAS-WUI-01_revC production mesh) from attempt 3 is fully usable "
        "downstream. All solution fields, residual logs, and steady control settings are completely discarded."
    )

    # Section 8
    add_heading_1("8. Reviewer & Stamp Block")
    doc.add_paragraph(
        "This technical note and the associated case setup have been reviewed and approved in accordance with firm "
        "QA procedures."
    )
    
    # Stamp / Signature Block Table
    table_stamp = doc.add_table(rows=2, cols=2)
    table_stamp.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell_auth = table_stamp.rows[0].cells[0]
    cell_rev = table_stamp.rows[0].cells[1]
    cell_stamp = table_stamp.rows[1].cells[0]
    
    cell_auth.paragraphs[0].add_run("Prepared by:\n").bold = True
    cell_auth.paragraphs[0].add_run("Gordon Selby, PE\nOwner & Principal Engineer\nThe CFD ME\nArizona PE #48213\nDate: 10/10/2025")
    
    cell_rev.paragraphs[0].add_run("Reviewed & Concurred by:\n").bold = True
    cell_rev.paragraphs[0].add_run("Marguerite Falk, PE\nTechnical Director & Reviewing Engineer\nThe CFD ME\nArizona PE #42798\nDate: 10/10/2025")
    
    cell_stamp.merge(table_stamp.rows[1].cells[1])
    p_stamp = cell_stamp.paragraphs[0]
    p_stamp.paragraph_format.space_before = Pt(12)
    r_stamp_box = p_stamp.add_run(
        "[ MANDATORY STAMP BOUNDARY LANGUAGE ]\n"
        "CFD thermal analysis only; fire-resistance rating certified separately by Ironwood / others."
    )
    r_stamp_box.bold = True
    r_stamp_box.font.size = Pt(10)
    r_stamp_box.font.color.rgb = RGBColor(0x99, 0x00, 0x00)

    doc.save('/filesystem/CFDME-2025-041_transient_solve_disposition_revA.docx')
    print("Document successfully created and saved at /filesystem/CFDME-2025-041_transient_solve_disposition_revA.docx")

if __name__ == '__main__':
    create_document()
