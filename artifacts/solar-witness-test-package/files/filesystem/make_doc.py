import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>'))

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

doc = Document()

# Page setup - 1 inch margins
sections = doc.sections
for section in sections:
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)

# Color Palette: Deep Navy & Slate Grey
NAVY = RGBColor(27, 54, 93)
SLATE = RGBColor(74, 85, 104)
CHARCOAL = RGBColor(45, 55, 72)

# Set Normal style font
style_normal = doc.styles['Normal']
style_normal.font.name = 'Calibri'
style_normal.font.size = Pt(11)
style_normal.font.color.rgb = CHARCOAL

# Title block
p_title = doc.add_paragraph()
p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_title.paragraph_format.space_before = Pt(0)
p_title.paragraph_format.space_after = Pt(4)
run_title = p_title.add_run("MUNICIPAL WITNESS-TEST SCOPE & SCHEDULING PACKAGE")
run_title.font.name = 'Calibri'
run_title.font.size = Pt(18)
run_title.font.bold = True
run_title.font.color.rgb = NAVY

p_sub = doc.add_paragraph()
p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_sub.paragraph_format.space_after = Pt(18)
run_sub = p_sub.add_run("DER Program Commissioning Review & Equipment Carriage Package (As of 07/14/2025)\nPrepared for Standards Engineering & System Operations Center ahead of 08/15/2025 League Response")
run_sub.font.name = 'Calibri'
run_sub.font.size = Pt(12)
run_sub.font.italic = True
run_sub.font.color.rgb = SLATE

def add_heading_1(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(16)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = 'Calibri'
    run.font.size = Pt(14)
    run.font.bold = True
    run.font.color.rgb = NAVY
    return p

def add_heading_2(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = 'Calibri'
    run.font.size = Pt(12)
    run.font.bold = True
    run.font.color.rgb = SLATE
    return p

# 1. Executive Summary
add_heading_1("1. Executive Summary")
p = doc.add_paragraph(
    "This municipal witness-test scope and scheduling package has been prepared by the DER Program Office as of "
    "July 14, 2025, in direct support of the commercial DER interconnection program review ordered on June 27, 2025, "
    "and ahead of the Alleron Municipal League (AML) response due August 15, 2025. The municipal batch comprises "
    "six commercial small-scale (500 kW to 1 MW) solar photovoltaic arrays installed across municipal and school-district "
    "properties, originally submitted with commissioning checklists pre-marked as waiver-eligible under program-level "
    "copy-forward procedures."
)
p.paragraph_format.space_after = Pt(6)

p = doc.add_paragraph(
    "Following rigorous audit against the current Certified Equipment List (CEL-2025-Q2, published April 30, 2025), "
    "Alleniom DER Program commissioning records, and DER operating standards (specifically ENG-PRC-014 Rev 3, DIS-01 Rev 4, "
    "and TCS-02), this package establishes: (1) active batch scope following the formal withdrawal of the Tresbay Community "
    "Center array on July 9, 2025; (2) definitive equipment carriage determinations and waiver eligibility classifications for "
    "each remaining array; (3) a complete witness-test scope, test protocol, and scheduling package for uncarried installations "
    "(Darnwick Elementary School and Holcott Public Library); (4) System Operations Center (SOC) telemetry readiness analysis "
    "under TCS-02 §5; and (5) case tracking log reconciliation in OpenProject (Task 45)."
)
p.paragraph_format.space_after = Pt(12)

# 2. Batch Scope & Status (as of 07/14/2025)
add_heading_1("2. Batch Scope & Status (as of 07/14/2025)")
p = doc.add_paragraph(
    "The municipal commissioning batch initially encompassed six arrays submitted by municipal and school-district host "
    "customers. On July 9, 2025, the Town of Tresbay formally submitted a withdrawal notice for the Tresbay Community Center "
    "array (Application ID PXA-2025-0061, Feeder ALN-176, 560 kW). Pursuant to queue management policies and program guidelines, "
    "Tresbay Community Center is excluded from active batch scope. Consequently, exactly five municipal arrays remain in active "
    "scope for waiver evaluation and witness test scheduling as of July 14, 2025."
)
p.paragraph_format.space_after = Pt(6)

p = doc.add_paragraph(
    "Table 2.1 details the complete municipal batch accounting, including application identifiers, host entities, nameplate "
    "capacities, installed inverter models, initial checklist filings, and current batch determinations."
)
p.paragraph_format.space_after = Pt(8)

# Table 2.1: Municipal Batch Accounting
table = doc.add_table(rows=7, cols=6)
table.alignment = WD_TABLE_ALIGNMENT.CENTER
headers = ["Site Name", "App ID & Feeder", "Capacity", "Installed Inverter", "Initial Filing", "Batch Determination (07/14/2025)"]
hdr_cells = table.rows[0].cells
for i, h_text in enumerate(headers):
    hdr_cells[i].text = h_text
    set_cell_background(hdr_cells[i], "1B365D")
    set_cell_margins(hdr_cells[i], 120, 120, 120, 120)
    for p_cell in hdr_cells[i].paragraphs:
        p_cell.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p_cell.runs:
            r.font.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)
            r.font.size = Pt(9.5)

batch_data = [
    ("Cravenwood High School", "PXA-2024-0779\nALN-137", "860 kW", "Solmery Power\nSM-215K-3P (4)", "Waiver Eligible\n(Pre-marked)", "Waiver Eligible (Carried on CEL-2025-Q2)"),
    ("Lockmere Middle School", "PXA-2024-0793\nALN-152", "720 kW", "Torvane Electric\nTE-180K (4)", "Waiver Eligible\n(Pre-marked)", "Waiver Eligible (Carried on CEL-2025-Q2)"),
    ("Marden Falls WRF", "Marden Falls\n220 Cascade Blvd", "980 kW", "Solmery Power\nSM-245K-3P (4)", "Waiver Eligible\n(Pre-marked)", "Waiver Eligible (Carried on CEL-2025-Q2)"),
    ("Darnwick Elementary", "Darnwick CSD\n44 Willowvale Ave", "640 kW", "Arvexa PV-750\n(4 x 160 kW)", "Waiver Eligible\n(Pre-marked)", "Witness Test Required (Not carried on CEL)"),
    ("Holcott Public Library", "Town of Holcott\n80 Old Mill Rd", "510 kW", "Selvix SV-720\n(CEL-2024-Q4 ref)", "Waiver Eligible\n(Pre-marked)", "Witness Test Required (Delisted on CEL-2025-Q2)"),
    ("Tresbay Community Center", "PXA-2025-0061\nALN-176", "560 kW", "Vexlar Energy\nVX-140C (4)", "Waiver Eligible\n(Pre-marked)", "Withdrawn 07/09/2025 (Out of Batch)")
]

for row_idx, data in enumerate(batch_data, start=1):
    row_cells = table.rows[row_idx].cells
    bg_color = "F7FAFC" if row_idx % 2 == 1 else "FFFFFF"
    if row_idx == 6:
        bg_color = "EDF2F7" # Highlight withdrawal
    for col_idx, text_val in enumerate(data):
        row_cells[col_idx].text = text_val
        set_cell_background(row_cells[col_idx], bg_color)
        set_cell_margins(row_cells[col_idx], 100, 100, 100, 100)
        for p_cell in row_cells[col_idx].paragraphs:
            p_cell.alignment = WD_ALIGN_PARAGRAPH.LEFT
            for r in p_cell.runs:
                r.font.size = Pt(9)
                r.font.color.rgb = CHARCOAL

p_space = doc.add_paragraph()
p_space.paragraph_format.space_after = Pt(12)

# 3. Equipment Carriage & Waiver Eligibility Determinations
add_heading_1("3. Equipment Carriage & Waiver Eligibility Determinations")
p = doc.add_paragraph(
    "Governing Standard Citation: ENG-PRC-014 Rev 3 (DER Witness Test & Waiver Procedure), Section 3 (Waiver Eligibility Rule) "
    "explicitly dictates that witness-test waivers apply ONLY to equipment listed on the CURRENT edition of the Certified Equipment "
    "List (CEL) at the waiver date. Equipment not carried on the current CEL edition requires an on-site witness test prior to "
    "Permission to Operate (PTO). Listings appearing solely on a superseded CEL edition confer no eligibility."
)
p.paragraph_format.space_after = Pt(6)

p = doc.add_paragraph(
    "Furthermore, ENG-PRC-014 §3 corollaries establish hard constraints: (1) the waiver date is the date Standards Engineering signs "
    "the disposition; (2) every inverter and protective device must appear on the current CEL; (3) withdrawal of an equipment listing "
    "at the time of CEL republication is a substantive event (delisted models require witness testing); (4) front-matter historical "
    "references are informational only; and (5) superseded editions are archived and invalid for eligibility determinations."
)
p.paragraph_format.space_after = Pt(8)

add_heading_2("3.1 Detailed Evaluation by Facility")
evals = [
    ("Cravenwood High School Array (860 kW)", 
     "Installed Inverter: Solmery Power SM-215K-3P (4 units). Listed on CEL-2025-Q2 under Inverters tab (UL 1741-SB, effective 11/18/2024, carried from Q4 addendum). "
     "Determination: Waiver Eligible. Basis: Inverter appears in the active body of the current CEL edition per ENG-PRC-014 §3 and §4.1. Forwarded to Standards Engineering for final waiver concurrence."),
    
    ("Lockmere Middle School Array (720 kW)", 
     "Installed Inverter: Torvane Electric TE-180K (4 units). Listed on CEL-2025-Q2 under Inverters tab (UL 1741-SB, effective 12/09/2024, carried from Q4 addendum). "
     "Determination: Waiver Eligible. Basis: Inverter appears in the active body of the current CEL edition per ENG-PRC-014 §3 and §4.1. Forwarded to Standards Engineering for final waiver concurrence."),
    
    ("Marden Falls Water Reclamation Facility Array (980 kW)", 
     "Installed Inverter: Solmery Power SM-245K-3P (4 units). Listed on CEL-2025-Q2 under Inverters tab (UL 1741-SB, effective 01/27/2025, carried from Q4 addendum). "
     "Determination: Waiver Eligible. Basis: Inverter appears in the active body of the current CEL edition per ENG-PRC-014 §3 and §4.1. Forwarded to Standards Engineering for final waiver concurrence."),
    
    ("Darnwick Elementary School Array (640 kW)", 
     "Installed Inverter: Arvexa PV-750 (4 x 160 kW). CEL Status: Absent from CEL-2025-Q2 and all prior CEL editions. "
     "Determination: Witness Test Required. Basis: Per ENG-PRC-014 §3 and §4.1, equipment not carried on the current CEL edition is strictly ineligible for a waiver. "
     "An on-site witness test must be performed prior to PTO issuance."),
    
    ("Holcott Public Library Array (510 kW)", 
     "Installed Inverter: Selvix SV-720. CEL Status: Appears solely on superseded CEL-2024-Q4 (published 10/31/2024) and was removed/delisted upon publication of CEL-2025-Q2. "
     "Determination: Witness Test Required. Basis: Per ENG-PRC-014 §3 corollaries 3 & 5, withdrawal of a listing at CEL republication is a substantive event. Superseded editions "
     "confer no eligibility. Because the SV-720 is absent from CEL-2025-Q2, the facility is ineligible for a waiver and requires an on-site witness test."),
    
    ("Tresbay Community Center Array (560 kW)", 
     "Installed Inverter: Vexlar Energy VX-140C. Status: Withdrawn by the Town of Tresbay on 07/09/2025. "
     "Determination: Out of Batch Scope. No waiver or witness test required; queue and commissioning reservations released.")
]

for title, desc in evals:
    p_item = doc.add_paragraph()
    p_item.paragraph_format.space_before = Pt(4)
    p_item.paragraph_format.space_after = Pt(4)
    p_item.paragraph_format.left_indent = Inches(0.25)
    run_t = p_item.add_run(title + " — ")
    run_t.font.bold = True
    run_t.font.color.rgb = NAVY
    p_item.add_run(desc)

p_space2 = doc.add_paragraph()
p_space2.paragraph_format.space_after = Pt(12)

# 4. Witness-Test Scope & Scheduling Package (for Uncarried Arrays)
add_heading_1("4. Witness-Test Scope & Scheduling Package (for Uncarried Arrays)")
p = doc.add_paragraph(
    "For the two arrays in active batch scope whose inverters are not carried on CEL-2025-Q2 (Darnwick Elementary School and "
    "Holcott Public Library), an on-site witness test is mandatory prior to PTO issuance per ENG-PRC-014 §4.2. This section "
    "establishes the complete witness test scope, technical protocol, roles and responsibilities, and prerequisite filings."
)
p.paragraph_format.space_after = Pt(6)

add_heading_2("4.1 Mandatory Test Protocol per IEEE 1547.1 and DIS-01 Rev 4 §6")
protocols = [
    ("Protective-Function Trip Tests:", "Verify instantaneous and timed tripping for overvoltage (27: 0.88–1.10 pu), undervoltage, over-frequency (81O: 61.2 Hz), "
     "and under-frequency (81U: 58.5 Hz) per approved settings sheets and DIS-01 Rev 4 §5."),
    ("Anti-Islanding Functional Test (IEEE 1547.1):", "Execute physical or simulated utility disconnection under active power export conditions. Verify cessation of DER "
     "energization and inverter trip within the required clearing window (maximum 2.0 seconds)."),
    ("Voltage and Frequency Ride-Through Verifications:", "Verify Category II / Region III ride-through profiles against approved settings. Ensure inverter remains "
     "connected during transient voltage dips and frequency excursions within prescribed transient boundaries, tripping only when thresholds are breached.")
]

for p_title, p_desc in protocols:
    p_p = doc.add_paragraph()
    p_p.paragraph_format.space_before = Pt(3)
    p_p.paragraph_format.space_after = Pt(3)
    p_p.paragraph_format.left_indent = Inches(0.25)
    r_pt = p_p.add_run(p_title + " ")
    r_pt.font.bold = True
    r_pt.font.color.rgb = SLATE
    p_p.add_run(p_desc)

add_heading_2("4.2 Roles and Responsibilities")
p = doc.add_paragraph(
    "• Customer / Commissioning Agent: Supplies the formal test plan, calibrated test instruments (traceable to NIST standards), "
    "and qualified operating personnel to execute switching and inverter parameter adjustments under the direction of the witness engineer.\n"
    "• Alleniom Witness Engineer: Observes testing, records measured trip times and thresholds, verifies instrument calibration certificates, "
    "and formally dispositions the test results in the official commissioning record per ENG-PRC-014 §4.3."
)
p.paragraph_format.space_after = Pt(6)

add_heading_2("4.3 Prerequisite File Requirements")
p = doc.add_paragraph(
    "Before an on-site witness test may be conducted and prior to submitting a request for PTO, the following items must be complete "
    "and on file in the DER Program commissioning repository:\n"
    "1. Completed Commissioning Checklist: Sections 1 through 4 fully executed and signed by the Field Engineer of Record.\n"
    "2. Manufacturer Certification & Test Reports: Certificate of conformance and factory test reports for the installed inverter model.\n"
    "3. Utility-Owned RTU & SCADA Provisioning: Utility-owned RTU physically installed, SCADA points mapped, and end-to-end telemetry "
    "verified live with the SOC in strict compliance with TCS-02 §5."
)
p.paragraph_format.space_after = Pt(12)

# 5. System Operations Center (SOC) Release Status & Telemetry Constraints
add_heading_1("5. System Operations Center (SOC) Release Status & Telemetry Constraints")
p = doc.add_paragraph(
    "Governing Standard Citation: TCS-02 §5 (Telemetry Condition for Permission to Operate) explicitly mandates that every in-scope "
    "DER facility (≥ 500 kW) must provide live real-time telemetry to the Alleniom System Operations Center (SOC) prior to the "
    "issuance of Permission to Operate (PTO). Live telemetry requires that a utility-owned RTU is physically installed, end-to-end "
    "commissioned per TCS-02 §3.6, communicating over an approved transport (§4), and presenting all required analog and status points "
    "valid at the SCADA operator display."
)
p.paragraph_format.space_after = Pt(6)

p = doc.add_paragraph(
    "Critical Operating Constraint: TCS-02 §5 contains NO interim or conditional provisions. Requests for early, provisional, partial, "
    "or conditional PTO without live telemetry are strictly prohibited. As of July 14, 2025, exactly zero municipal arrays in this batch "
    "can be released by SOC unless utility RTUs are installed and SCADA points are fully verified live:\n"
    "• Cravenwood High School: RTU delivery pending per equipment queue; Section 5 pending. No PTO.\n"
    "• Lockmere Middle School: RTU installed (RTU-LKM-171-04) and end-to-end telemetry verified live with SOC on 06/17/2025 (ticket TKT-25-04188). "
    "While Lockmere meets telemetry readiness, final PTO release is coordinated through Standards Engineering waiver sign-off.\n"
    "• Marden Falls WRF: RTU installed and SCADA points verified end-to-end with SOC per TCS-02 §5.\n"
    "• Darnwick Elementary & Holcott Public Library: RTU installation pending equipment allocation. No PTO."
)
p.paragraph_format.space_after = Pt(12)

# 6. Case Tracking & Scheduling Items Log
add_heading_1("6. Case Tracking & Scheduling Items Log")
p = doc.add_paragraph(
    "In compliance with program directives and DER Program case tracking procedures, Case 45 ('Process the municipal witness-test "
    "waiver batch' in OpenProject DER Program Backlog Review project) has been updated with the complete batch determination as of "
    "July 14, 2025. Furthermore, dedicated scheduling items have been logged in case tracking for each array requiring an on-site witness test:"
)
p.paragraph_format.space_after = Pt(6)

p = doc.add_paragraph(
    "• Work Package 47: Witness test scheduling item logged for Darnwick Elementary School Array (640 kW, Arvexa PV-750).\n"
    "• Work Package 48: Witness test scheduling item logged for Holcott Public Library Array (510 kW, Selvix SV-720).\n"
    "• Case Closure Status: Case 45 is marked 100% complete and closed upon formal agreement between this published package, the "
    "issued witness testing schedules, and OpenProject tracking records."
)
p.paragraph_format.space_after = Pt(12)

# 7. Standards Engineering Next Steps & Sign-Offs
add_heading_1("7. Standards Engineering Next Steps & Sign-Offs")
p = doc.add_paragraph(
    "This package constitutes the formal administrative and technical hand-off to Standards Engineering and the DER Program Office. "
    "Required next steps are as follows:\n"
    "1. Standards Engineering Review & Concurrence: Review and countersign waiver eligibility determinations for Cravenwood High School, "
    "Lockmere Middle School, and Marden Falls WRF.\n"
    "2. Witness Test Scheduling: Commissioning Group to coordinate on-site witness test dates with Darnwick Elementary School and Holcott "
    "Public Library upon RTU equipment allocation and readiness.\n"
    "3. SOC Release Coordination: System Operations Center to issue PTO upon joint confirmation of Standards Engineering waiver sign-off "
    "(or witness test completion) and successful live telemetry verification per TCS-02 §5."
)
p.paragraph_format.space_after = Pt(18)

# Sign-off block table
sig_table = doc.add_table(rows=3, cols=3)
sig_table.alignment = WD_TABLE_ALIGNMENT.CENTER
sig_headers = ["Role / Department", "Name & Title", "Signature & Date"]
for i, h_text in enumerate(sig_headers):
    cell = sig_table.rows[0].cells[i]
    cell.text = h_text
    set_cell_background(cell, "1B365D")
    set_cell_margins(cell, 100, 100, 100, 100)
    for p_c in cell.paragraphs:
        p_c.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p_c.runs:
            r.font.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)
            r.font.size = Pt(9.5)

sig_rows = [
    ("DER Program Commissioning", "Evan Solberg, Standards Engineering / Program Office", "_______________________  ___/___/2025"),
    ("Standards Engineering Review", "Manager, Standards Engineering", "_______________________  ___/___/2025")
]

for row_idx, data in enumerate(sig_rows, start=1):
    row_cells = sig_table.rows[row_idx].cells
    bg_color = "F7FAFC" if row_idx % 2 == 1 else "FFFFFF"
    for col_idx, text_val in enumerate(data):
        row_cells[col_idx].text = text_val
        set_cell_background(row_cells[col_idx], bg_color)
        set_cell_margins(row_cells[col_idx], 100, 100, 100, 100)
        for p_c in row_cells[col_idx].paragraphs:
            p_c.alignment = WD_ALIGN_PARAGRAPH.LEFT
            for r in p_c.runs:
                r.font.size = Pt(9)
                r.font.color.rgb = CHARCOAL

# Save document locally
output_path = "/filesystem/Commissioning/Municipal/Municipal_Witness_Test_Package.docx"
doc.save(output_path)
print(f"Document successfully created and saved to {output_path}")
