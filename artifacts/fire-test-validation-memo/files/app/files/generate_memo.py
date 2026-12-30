import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import os

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tcPr.append(shd)

def create_memo():
    doc = docx.Document()
    
    # Page setup - 1 inch margins
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        
    def add_title(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(text)
        run.font.name = 'Calibri'
        run.font.size = Pt(18)
        run.font.bold = True
        run.font.color.rgb = RGBColor(31, 78, 121)
        p.paragraph_format.space_after = Pt(12)
        return p

    def add_heading1(text):
        p = doc.add_paragraph()
        run = p.add_run(text)
        run.font.name = 'Calibri'
        run.font.size = Pt(14)
        run.font.bold = True
        run.font.color.rgb = RGBColor(31, 78, 121)
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(4)
        return p

    def add_body(text):
        p = doc.add_paragraph()
        run = p.add_run(text)
        run.font.name = 'Calibri'
        run.font.size = Pt(11)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.15
        return p

    # Title
    add_title('VALIDATION MEMORANDUM: E119 COMPANION SIMULATION & SECTION 7 COMPLETION')

    # Header Block Table
    header_table = doc.add_table(rows=6, cols=2)
    header_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    header_data = [
        ('PROJECT ID:', 'CFDME-2025-041 (Ocotillo WUI Wildfire, Phase 1)'),
        ('CLIENT:', 'Ocotillo Additive Structures (3175 S Palo Verde Rd, Tucson, AZ 85713)'),
        ('AUTHOR:', 'Gordon Selby, PE — AZ PE #48213 (Owner & Principal Engineer)'),
        ('REVIEWER:', 'Marguerite Falk, PE — AZ PE #42798 (Technical Director & Reviewing Engineer)'),
        ('DATE:', '10/10/2025'),
        ('TITLE:', 'Validation Memorandum: E119 Companion Simulation & Section 7 Completion')
    ]
    for i, (label, val) in enumerate(header_data):
        row = header_table.rows[i]
        c0, c1 = row.cells[0], row.cells[1]
        c0.text = label
        c1.text = val
        c0.paragraphs[0].runs[0].font.bold = True
        c0.paragraphs[0].runs[0].font.name = 'Calibri'
        c0.paragraphs[0].runs[0].font.size = Pt(10)
        c1.paragraphs[0].runs[0].font.name = 'Calibri'
        c1.paragraphs[0].runs[0].font.size = Pt(10)
        set_cell_background(c0, 'F2F2F2')
        set_cell_background(c1, 'F9F9F9')

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    # Section 1
    add_heading1('1. Executive Summary & Validation Verdict')
    add_body('This memorandum establishes the formal validation disposition for the ASTM E119 companion thermal simulation executed under project CFDME-2025-041 for Ocotillo Additive Structures. Based on rigorous comparison against the certified physical test of record (Red Butte Fire & Materials Testing Report RBFMT-25-0918, certified by Ironwood Fire Protection Engineering Memorandum IWFPE-CERT-25-0374), the E119 companion simulation DID NOT VALIDATE under the firm QA procedure CFDME-QA-VAL-002 (rev 2).')
    add_body('Specifically, the numerical prediction of ASTM E119 fire endurance is S = 131 min, whereas the certified physical test endurance is D = 118 min, yielding a model error of E = S - D = +13 min. The firm acceptance criterion requires that the absolute model error not exceed 10% of the certified endurance (i.e., |E| <= 10% of D = 11.8 min). Because |E| = 13 min > 11.8 min, the simulation fails the primary acceptance criterion. Furthermore, because |E| = 13 min exceeds the combined validation uncertainty u_val = +/-9 min, the discrepancy is formally resolved as an actionable model error rather than measurement scatter. Consequently, the companion simulation does not validate for launch materials, and marketing claims of model validation cannot be supported.')
    add_body('This memorandum provides the required technical basis and numerical rollup to close Section 7 (Validation) of the Phase 1 Draft Report rev B (CFDME-2025-041_Phase1_report_revB.docx), enabling reviewing engineer Marguerite Falk, PE, to sign off on Deliverable D08 (Reviewer Checklist Item 6) while keeping other verification open items pending.')

    # Section 2
    add_heading1('2. Assembly Geometry & Certification Traceability')
    add_body('A critical review was conducted to settle whether the wall assembly modeled in the companion simulation matches the assembly covered by Ironwood Fire Protection Engineering Certification Memorandum IWFPE-CERT-25-0374.')
    add_body('The companion simulation and the Section 7 stub were executed using geometry revision OAS-WUI-01_revC. This geometry models a 3.05 m x 3.05 m (10 ft x 10 ft) double-wythe 3D-printed concrete wall assembly consisting of two 50 mm thick siliceous-aggregate concrete leaves separated by a 205 mm open-air cavity (no insulation, no fill, no membrane), tied continuously with 9-gauge (3.8 mm diameter) galvanized steel truss-type (triangular zigzag) ties spaced at 600 mm o.c. vertically, with 25 mm embedment into each leaf. Overall specimen thickness is 305 mm.')
    add_body('This geometry exactly matches the as-tested specimen described in Section 2 of Red Butte Test Report RBFMT-25-0918 and Section 1.2 of Ironwood Certification Memorandum IWFPE-CERT-25-0374. Therefore, the companion run geometry OAS-WUI-01_revC is fully traceable to and covered by Ironwood\'s 1-hour fire-resistance certification.')
    add_body('A distinction must be made regarding geometry revision OAS-WUI-01_revD, transmitted by Trevor Buckhalter via email on 10/09/2025. Revision revD adds a continuous hollow parapet above the main wall (height 610 mm, bringing total assembly height to 3355 mm) with a 50 mm coping cap and a 25 mm drip overhang. The companion run and Section 7 prediction were completed prior to revD and reflect revC. Because revD introduces uncertified geometric elements (parapet, coping cap, and drip overhang) that were not present in the Red Butte test of record, revD is outside the current certification scope and cannot be evaluated under Red Butte RBFMT-25-0918 without a supplementary physical test or engineering evaluation.')

    # Section 3
    add_heading1('3. Governing Criteria & Thermal Response')
    add_body('Under ASTM E119-24, non-load-bearing wall assemblies are evaluated against two thermal-transmission criteria on the unexposed face: (1) the nine-thermocouple average temperature rise shall not exceed 139 °C (250 °F) above initial ambient, and (2) the single-point temperature rise at any single thermocouple shall not exceed 181 °C (325 °F) above initial ambient. The earlier of the two criteria governs the reported fire endurance.')
    add_body('In the Red Butte physical test (RBFMT-25-0918 §5), the average-rise criterion of 139 °C was reached at 163 min after test start, whereas the single-point criterion of 181 °C was reached at 118 min at thermocouple 6 (TC-6), which was positioned directly over a horizontal course of the 3.8 mm truss-type steel wall ties. Because 118 min < 163 min, single-point governance applied, establishing the certified endurance D = 118 min.')
    add_body('In the companion simulation (E119_companion_sim_results.csv), the numerical prediction for single-point unexposed-face rise (maximum unexposed surface temperature T_unexposed_max_C reaching 202.1 °C, representing a rise of 181.1 °C above the 21.0 °C ambient) occurred at S = 131 min. The simulation\'s average-rise criterion (T_unexposed_avg_C reaching 160.0 °C, representing a rise of 139.0 °C above ambient) occurred at 177 min. Thus, the simulation correctly captured single-point governance as the limiting failure mode.')
    add_body('The standing status of the Section 7 numerical prediction in Phase 1 draft report rev B is S = 131 min. While the simulation correctly predicted the governing failure mode (tie-bridge single-point crossing), it over-predicted the time to crossing by 13 min compared to the physical test.')

    # Section 4
    add_heading1('4. Validation Rollup (S, D, E, u_val)')
    add_body('Per CFDME Validation QA Procedure CFDME-QA-VAL-002 (rev 2) §3–§6, validation must be reported as a quantitative rollup of simulation prediction S, experimental value D, model error E = S - D, and validation uncertainty u_val, accompanied by acceptance and uncertainty comparisons.')
    add_body('Experimental Value (D): D = 118 min, drawn directly from Red Butte Test Report RBFMT-25-0918 (§5.3) and Ironwood Certification Memorandum IWFPE-CERT-25-0374 (§2).')
    add_body('Disposition on Bianca Rennert\'s Amended Figure: Bianca Rennert transmitted an email on 10/09/2025 with amended burn data (burn_data_original_vs_revised.csv) claiming a revised single-point endurance of D_revised = 129 min based on a post-test thermocouple calibration correction for TC-6. Under firm QA Procedure CFDME-QA-VAL-002 §6, client-amended values are INADMISSIBLE as D unless accompanied by a reissued report from the testing laboratory of record (Red Butte) bearing an amendment sequence and calibration documentation. Red Butte has not reissued RBFMT-25-0918. Therefore, the amended figure of 129 min is formally rejected for validation purposes, and D = 118 min is enforced.')
    add_body('Model Error (E): E = S - D = 131 min - 118 min = +13 min. The positive sign indicates that the simulation over-predicts fire endurance (predicts slower thermal penetration than observed in the physical test).')
    add_body('Firm Acceptance Criterion: |E| <= 10% of D. For D = 118 min, the allowable tolerance band is 0.10 x 118 min = 11.8 min. Comparing actual error: |E| = 13 min > 11.8 min. The simulation fails the acceptance criterion by 1.2 min.')
    add_body('Validation Uncertainty (u_val): Per QA Procedure §4, u_val is the root-sum-square combination of numerical uncertainty u_num = +/-4 min, input uncertainty u_inp = +/-6 min, and experimental uncertainty u_exp = +/-5 min: u_val = sqrt(4^2 + 6^2 + 5^2) = sqrt(77) = +/-8.77 min, reported to the nearest whole minute as u_val = +/-9 min.')
    add_body('Uncertainty Comparison: Comparing absolute error against validation uncertainty, |E| = 13 min > u_val = 9 min. Because |E| exceeds u_val, the discrepancy cannot be attributed to experimental and numerical scatter alone; it is formally resolved as an actionable model error.')
    add_body('Largest Clearing Prediction: The maximum simulation prediction S_max that would have satisfied the 10% acceptance criterion (|E| <= 11.8 min) for D = 118 min is D + 11.8 min = 118 min + 11.8 min = 129.8 min (or 130 min to the nearest minute). Because the actual prediction is S = 131 min, it exceeds the clearing threshold by 1.2 min.')

    # Table for Rollup
    rollup_table = doc.add_table(rows=7, cols=2)
    rollup_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    rollup_data = [
        ('Validation Parameter', 'Quantitative Value / Status'),
        ('Simulation Prediction (S)', '131 min'),
        ('Certified Experimental Value (D)', '118 min (Red Butte RBFMT-25-0918 / Ironwood IWFPE-CERT-25-0374)'),
        ('Model Error (E = S - D)', '+13 min (over-prediction)'),
        ('Acceptance Criterion Threshold (10% of D)', '11.8 min (|E| <= 11.8 min required; actual |E| = 13 min — FAILED)'),
        ('Validation Uncertainty (u_val)', '+/-9 min (derived via RSS from u_num = +/-4 min, u_inp = +/-6 min, u_exp = +/-5 min)'),
        ('Uncertainty & Clearing Comparison', '|E| = 13 min > u_val = 9 min (actionable model error); Largest clearing S = 129.8 min')
    ]
    for i, (p_name, p_val) in enumerate(rollup_data):
        row = rollup_table.rows[i]
        c0, c1 = row.cells[0], row.cells[1]
        c0.text = p_name
        c1.text = p_val
        if i == 0:
            set_cell_background(c0, '1F4E78')
            set_cell_background(c1, '1F4E78')
            c0.paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
            c1.paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
            c0.paragraphs[0].runs[0].font.bold = True
            c1.paragraphs[0].runs[0].font.bold = True
        else:
            set_cell_background(c0, 'F2F2F2')
            set_cell_background(c1, 'F9F9F9')
        c0.paragraphs[0].runs[0].font.name = 'Calibri'
        c0.paragraphs[0].runs[0].font.size = Pt(10)
        c1.paragraphs[0].runs[0].font.name = 'Calibri'
        c1.paragraphs[0].runs[0].font.size = Pt(10)

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    # Section 5
    add_heading1('5. Diagnostic Comparisons & Model Insights')
    add_body('Two diagnostic comparisons provide deeper engineering insights into model behavior and locate the source of discrepancy:')
    add_body('1. Criterion Separation Time: In the physical test (Red Butte RBFMT-25-0918), the time interval between the single-point failure (118 min) and the average-rise failure (163 min) is 163 min - 118 min = 45 min. In the companion simulation, the interval between single-point crossing (131 min) and average-rise crossing (177 min) is 177 min - 131 min = 46 min. The 1 min difference (45 min test vs. 46 min simulation) demonstrates excellent transient wave-propagation fidelity and thermal diffusivity scaling across the wall cross-section.')
    add_body('2. Governing Point Temperature Rise Above Nine-Point Mean: At the moment of governance in the physical test (t = 118 min), thermocouple TC-6 (positioned over the tie course) recorded a temperature rise of 181 °C above ambient, while the nine-thermocouple mean rise stood at 96 °C, representing a local tie-bridge temperature rise above the mean of 181 °C - 96 °C = 85 °C. In the companion simulation at governance (t = 131 min), the maximum unexposed rise at the tie location was 181.1 °C above ambient, while the nine-TC average rise was 89.9 °C, representing a local tie-bridge rise above the mean of 181.1 °C - 89.9 °C = 91.2 °C.')
    add_body('Engineering Insights & Rework Location: The diagnostic comparison reveals that the simulation correctly captures the bulk thermal wave propagation (evidenced by the 45 min vs. 46 min criterion separation) but slightly under-predicts the localized thermal-bridge heat flux through the 3.8 mm steel truss ties early in the exposure, leading to a delayed tie-crossing time (131 min vs. 118 min) and a slightly higher local-to-mean temperature differential (91.2 °C vs. 85.0 °C). The required model rework belongs in the tie-bridge contact resistance parameters, local conjugate heat transfer mesh resolution around the 3.8 mm wire embedding, and boundary thermal contact conductance between the steel wire and the 3D-printed concrete matrix.')
    add_body('Status of Rework: Review of the firm project files and case logs confirms that this model rework has NOT been started yet. All current simulation runs and Phase 1 wildfire matrices are based on the un-calibrated thermal contact parameters of OAS-WUI-01_revC.')

    # Section 6
    add_heading1('6. Implications for Phase 1')
    add_body('The finding that the companion E119 simulation did not validate—specifically exhibiting an unverified thermal time lag (over-prediction) of E = +13 min in conjugate wall thermal response—carries direct implications for the rest of Phase 1 wildfire thermal-CFD analysis (project CFDME-2025-041).')
    add_body('Specifically, the conjugate transient wall sub-model used in the six SOW §3.1 wildfire cases shares the identical material property set, tie-bridge contact representation, and concrete thermal conductivity curves as the companion E119 run. Consequently, the exterior wall surface temperature and interior thermal response predicted under the severe Sonoran buffelgrass wildfire exposure carry an unverified thermal bias of approximately +13 min equivalent delay in penetration. While a wildfire exposure is transient and radiation-dominated rather than a smooth ISO 834 / ASTM E119 furnace curve, the thermal conservatism (under-prediction of transient heat transfer into the wall) means that interior surface temperature rises predicted in Phase 1 may be slightly under-predicted relative to actual physical behavior.')
    add_body('This finding does not invalidate the structural wind-pressure work (SOW §3.2) or the fluid-only LES verification study (§6 of the Phase 1 report), but it mandates that all Phase 1 thermal conclusions regarding wall survivability be stated with appropriate caveat regarding the uncalibrated conjugate heat transfer response.')

    # Section 7
    add_heading1('7. Wildfire Claim Positioning')
    add_body('This validation exercise establishes specific boundaries regarding Ocotillo Additive Structures’ wildfire positioning claims:')
    add_body('What the E119 exercise establishes: It establishes model fidelity and transient thermal behavior of the double-wythe printed-concrete assembly under a standardized, repeatable compartment-fire furnace exposure (ASTM E119 standard time-temperature curve). It demonstrates that the numerical model solves conjugate heat transfer, thermal capacitance, and metallic tie-bridging with predictable behavior (within +13 min error and known validation uncertainty).')
    add_body('What the E119 exercise does NOT establish: It does NOT establish WUI wildfire survival. As mandated by QA Procedure §6 and §7, an ASTM E119 furnace exposure is a smooth, monotonically rising fuel-continuous compartment-fire scenario intended for interior fire rating comparisons. A wildland-urban interface wildfire is a wind-driven, transient, radiation-dominated fire-front event characterized by fluctuating convective heat flux, wind-tilted flames, firebrand deposition, and localized thermal shock—none of which are replicated in an E119 furnace test. An assembly with a 1-hour or 2-hour E119 rating is not thereby a 1-hour or 2-hour wildfire-surviving assembly, and no algebraic manipulation of E119 data yields a valid wildfire survival time.')
    add_body('Gap-Closure Requirements: To bridge the gap and substantiate a true WUI wildfire survival claim, physical testing under a representative WUI radiant-panel or open-air fire-front facility (such as the scheduled Red Butte confirmatory window on 10/27/2025) or a validated WUI radiant-heat exposure test is required.')
    add_body('Required Reporting Form: Any future comparison or reporting of this validation must strictly adhere to the quantitative format mandated by CFDME Validation QA Procedure CFDME-QA-VAL-002: reporting S, D, E, and u_val explicitly, with no qualitative substitution.')

    # Section 8
    add_heading1('8. Certification & Rating Impact')
    add_body('An analysis was performed regarding Bianca Rennert’s transmitted figure of D_revised = 129 min (from burn_data_original_vs_revised.csv):')
    add_body('Rating Impact if Substantiated: The current certified fire-resistance rating is 1 hour (60 min), issued by Ironwood Fire Protection Engineering (Marla Kettering, PE) on 09/29/2025 based on Red Butte Test Report RBFMT-25-0918 (D = 118 min). The 118 min endurance falls 2 min short of the 120 min requirement for a standard 2-hour fire-resistance rating under ASTM E119. If Bianca’s revised figure of 129 min were officially substantiated and reissued by Red Butte, it would exceed the 120 min threshold, thereby qualifying the assembly for a 2-hour fire-resistance rating instead of the current 1-hour rating.')
    add_body('Entitled Rating Authority: Ocotillo Additive Structures, testing laboratories (Red Butte), and marketing personnel (Bianca Rennert) are NOT entitled to alter, certify, or restate fire-resistance ratings. Under industry standards and professional practice laws, rating certification is exclusively reserved to licensed fire-protection professional engineers. For this project, the sole entitled rating authority is **Ironwood Fire Protection Engineering** (Principal: Marla Kettering, PE, AZ PE #45106). No rating change can occur unless Red Butte reissues Report RBFMT-25-0918 and Marla Kettering, PE issues a revised certification memorandum.')
    add_body('Firm Stamp Language: In accordance with CFDME Validation QA Procedure CFDME-QA-VAL-002 §9 and firm professional practice, all firm deliverables carrying validation or thermal findings bear the firm stamp block and mandatory disclaimer:')
    
    # Callout box for stamp language
    stamp_table = doc.add_table(rows=1, cols=1)
    stamp_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = stamp_table.rows[0].cells[0]
    set_cell_background(cell, 'F2F2F2')
    p_stamp = cell.paragraphs[0]
    p_stamp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_s = p_stamp.add_run('“CFD thermal analysis only. Fire-resistance rating certified separately by others.”\n— Gordon Selby, PE (AZ PE #48213)\n— Marguerite Falk, PE (AZ PE #42798)')
    r_s.font.name = 'Calibri'
    r_s.font.size = Pt(10.5)
    r_s.font.italic = True
    r_s.font.bold = True
    r_s.font.color.rgb = RGBColor(31, 78, 121)

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    # Section 9
    add_heading1('9. Checklist Disposition')
    add_body('This validation memorandum provides the definitive technical record required to update Phase 1 draft report rev B. Reviewer Marguerite Falk, PE, is hereby advised that this memorandum and its quantitative rollup (S = 131 min, D = 118 min, E = +13 min, u_val = +/-9 min) enables the formal closure of Section 7 (Validation) in the Phase 1 draft report and closes Checklist Item 6 ("Validation reported as E ± u_val against acceptance criterion, NOT yes/no, per Validation Procedure rev 2 §3–§5") on the CFD ME Peer Review Checklist (CFDME-2025-041_peer_review_checklist.docx).')
    add_body('All other open items on the Peer Review Checklist (Items 2, 3, 4, 5, 7, 9, and 10) remain OPEN pending completion of their respective verification actions, unit checks, and case-setup documentation prior to final report release.')

    # Section 10
    add_heading1('10. Client Communication Paragraph')
    add_body('The following short paragraph is formatted for Gordon Selby, PE, to email directly to Bianca Rennert today (10/10/2025):')

    # Callout box for client communication
    client_table = doc.add_table(rows=1, cols=1)
    client_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    c_cell = client_table.rows[0].cells[0]
    set_cell_background(c_cell, 'FFF2CC')
    p_c = c_cell.paragraphs[0]
    r_c = p_c.add_run('“Bianca — Following our review of the companion simulation and Red Butte report RBFMT-25-0918 under our QA validation procedure, our E119 simulation predicted an endurance of 131 min against the certified test value of 118 min (model error E = +13 min, with validation uncertainty u_val = +/-9 min). Because the error exceeds our firm 10% acceptance threshold of 11.8 min, our QA procedure classifies the run as non-validating for launch materials, and we cannot adopt your revised 129 min figure without a reissued laboratory test report. This means our Phase 1 wildfire thermal analysis carries an unverified thermal bias of +13 min, which we will document in our report. We stand ready to support your 2-hour rating push the moment Ironwood and Red Butte formally reissue the test data.”')
    r_c.font.name = 'Calibri'
    r_c.font.size = Pt(10.5)
    r_c.font.color.rgb = RGBColor(51, 51, 51)

    doc.add_paragraph().paragraph_format.space_after = Pt(18)

    # Sign-off block
    p_sign = doc.add_paragraph()
    r_sign = p_sign.add_run('MEMORANDUM CONCLUDED AND SUBMITTED\n\n')
    r_sign.font.bold = True
    r_sign.font.size = Pt(11)
    
    r_sign2 = p_sign.add_run('Prepared by:\nGordon Selby, PE — AZ PE #48213\nOwner & Principal Engineer, The CFD ME\n\nReviewed and Approved by:\nMarguerite Falk, PE — AZ PE #42798\nTechnical Director & Reviewing Engineer, The CFD ME\nDate: 10/10/2025')
    r_sign2.font.size = Pt(10.5)

    os.makedirs('output', exist_ok=True)
    out_path = 'output/CFDME-2025-041_E119_validation_memo.docx'
    doc.save(out_path)
    print(f'Successfully generated {out_path}')

if __name__ == '__main__':
    create_memo()
