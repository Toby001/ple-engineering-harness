import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

def create_element(name):
    return OxmlElement(name)

def set_cell_background(cell, fill_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_color}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def build_memo():
    doc = docx.Document()

    # Page setup - 1 inch margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    # Base styling
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Calibri'
    normal_style.font.size = Pt(11)
    normal_style.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
    normal_style.paragraph_format.line_spacing = 1.15
    normal_style.paragraph_format.space_after = Pt(4)
    normal_style.paragraph_format.space_before = Pt(0)

    # Header / Title Block
    title_p = doc.add_paragraph()
    title_run = title_p.add_run("MEMORANDUM")
    title_run.font.name = 'Calibri'
    title_run.font.size = Pt(18)
    title_run.font.bold = True
    title_run.font.color.rgb = RGBColor(0x00, 0x33, 0x66)
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_p.paragraph_format.space_after = Pt(12)

    # Memo metadata block in a nice clean table or paragraph block
    meta_table = doc.add_table(rows=5, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("TO:", "Callaway Land Partners\nAttn: Garrett Nokes, Vice President, Land Development\n8880 W. Sunset Road, Suite 400, Las Vegas, NV 89148"),
        ("FROM:", "Max Braddock, PE — Drainage Lead / Project Manager\nSundial Engineering & Survey (NV COA #C-3874)\n4720 S. Rainbow Blvd., Suite 210, Las Vegas, NV 89103"),
        ("DATE:", "October 31, 2026"),
        ("PROJECT:", "Desert Sage Ranch Phase 3 (Application Nos. IP-26-100288 / FM-26-100290)"),
        ("SUBJECT:", "Emergency Spillway Dimensioning, Sizing Calculations, Master Drainage Study Review, and Clark County Public Works Comment G-4 Disposition")
    ]
    
    for i, (label, val) in enumerate(meta_data):
        row = meta_table.rows[i]
        c0 = row.cells[0]
        c1 = row.cells[1]
        c0.width = Inches(1.2)
        c1.width = Inches(5.3)
        
        p0 = c0.paragraphs[0]
        r0 = p0.add_run(label)
        r0.font.bold = True
        r0.font.color.rgb = RGBColor(0x00, 0x33, 0x66)
        p0.paragraph_format.space_after = Pt(2)
        
        p1 = c1.paragraphs[0]
        r1 = p1.add_run(val)
        r1.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
        p1.paragraph_format.space_after = Pt(2)
        
        set_cell_margins(c0, top=60, bottom=60, left=60, right=60)
        set_cell_margins(c1, top=60, bottom=60, left=60, right=60)

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    def add_heading_1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = 'Calibri'
        run.font.size = Pt(14)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0x00, 0x33, 0x66)
        return p

    def add_heading_2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = 'Calibri'
        run.font.size = Pt(12)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0x40, 0x40, 0x40)
        return p

    # Section 1
    add_heading_1("1. Purpose and Executive Summary")
    p = doc.add_paragraph(
        "This memorandum provides Sundial Engineering & Survey’s definitive engineering evaluation and technical "
        "disposition regarding Clark County Public Works (CCPW) first-round plan check comment G-4 for Desert Sage Ranch "
        "Phase 3 (Application No. IP-26-100288 / Final Map FM-26-100290). Specifically, civil plans examiner Dale Yeoman, PE, "
        "noted that the emergency spillway shown on Sheet C-9 lacks explicit freeboard dimensioning and downstream apron details, "
        "and requested supporting sizing calculations, a spillway cross-section, and erosion protection consistent with the "
        "Clark County Regional Flood Control District (CCRFCD) Hydrologic Criteria and Drainage Design Manual."
    )
    p = doc.add_paragraph(
        "Based on our thorough technical review of the Phase 3 improvement plans (Sheets C-1 through C-9, Job No. 2201-03), "
        "internal QA/QC checklist (Sundial QA/QC Procedure QC-05 Rev. 4, checked by Priya Sarwal, EIT on August 18, 2026), "
        "accepted Master Drainage Study (Revision 1 dated February 2022), CCRFCD Acceptance Letter (dated February 28, 2022), "
        "and supporting drainage worksheets, we have established the following definitive engineering dispositions:"
    )

    bullet_points = [
        ("Comment G-4 Responseability on Sheet C-9 Today: ",
         "We cannot answer comment G-4 with what is currently on Sheet C-9 today. While Sheet C-9 displays the key elevations "
         "(spillway crest elevation 2,858.50 ft NAVD 88, top of berm elevation 2,859.20 ft NAVD 88, 100-year water surface elevation "
         "2,857.91 ft NAVD 88) and rip-rap dimensions (15.00 ft × 20.00 ft, D50 = 12 inches) graphically, it lacks explicit dimension "
         "callouts between these elevations on the plan and section views, and omits the supporting broad-crested weir hydraulic sizing "
         "calculations. The revised C-9 sheet to be submitted in the resubmittal package will incorporate explicit freeboard dimension "
         "callouts, weir sizing calculations, and expanded apron details to fully satisfy comment G-4."),
        ("Master Drainage Study Amendment Trigger: ",
         "The revisions required to answer comment G-4 do not trigger a formal amendment to the accepted Master Drainage Study. "
         "The Phase 3 detention storage allocation of 6.40 acre-feet, 100-year water surface elevation of 2,857.91 ft NAVD 88, and "
         "site-wide outfall discharge cap of Q100 ≤ 78 cfs strictly comply with Table 4-1 of the accepted Master Drainage Study — "
         "Desert Sage Ranch (140 acres) (Revision 1 dated February 2022). Adding phase-level design calculations, explicit elevation "
         "callouts, and erosion protection details represents standard engineering detailing requested during agency plan check and "
         "does not alter tributary areas, impervious percentages, basin storage volumes, or outfall caps."),
        ("Revised Sheet C-9 Spillway Detail and Basin Notes: ",
         "The revised Sheet C-9 will incorporate detailed broad-crested weir specifications (20.00-ft length, 6.00-ft width, "
         "2,858.50-ft crest elevation, 12\" × 18\" articulated concrete block lining, and 15.00 ft × 20.00 ft grouted rip-rap apron "
         "with D50 = 12 inches extending to natural grade elevation 2,853.00 ft) along with comprehensive basin notes establishing "
         "storage allocations, freeboard dimensions (1.29 ft total freeboard, 0.70 ft spillway freeboard), and HOA maintenance responsibilities."),
        ("Overflow Routing and Outfall Destination: ",
         "Emergency overflow overtopping the eastern berm weir (elevation 2,858.50 ft NAVD 88) will cascade down the 15.00 ft × 20.00 ft "
         "grouted rip-rap apron to natural grade elevation 2,853.00 ft NAVD 88, where flow spreads into the open drainage swale within "
         "Common-Area Parcel \"E\" (and Parcel \"D\") and flows southerly within the designated drainage easement to discharge directly "
         "into the Windmill Lane right-of-way gutter line.")
    ]

    for title, text in bullet_points:
        bp = doc.add_paragraph(style='List Bullet')
        bp.paragraph_format.space_before = Pt(2)
        bp.paragraph_format.space_after = Pt(3)
        r_title = bp.add_run(title)
        r_title.font.bold = True
        r_title.font.color.rgb = RGBColor(0x00, 0x33, 0x66)
        r_text = bp.add_run(text)

    # Section 2
    add_heading_1("2. Detailed Technical Evaluation and Disposition on Comment G-4")
    add_heading_2("2.1 Evaluation of Existing Sheet C-9 vs. Comment G-4 Requirements")
    doc.add_paragraph(
        "Clark County Public Works comment G-4, issued by Civil Plans Examiner Dale Yeoman, PE on October 9, 2026 "
        "(Docket IP-26-100288 / FM-26-100290), states:"
    )
    
    quote_p = doc.add_paragraph()
    quote_p.paragraph_format.left_indent = Inches(0.5)
    quote_p.paragraph_format.right_indent = Inches(0.5)
    quote_run = quote_p.add_run(
        "\"G-4 The emergency spillway shown on Sheet C-9 lacks freeboard dimensioning and downstream apron details. "
        "Provide sizing calculations, spillway section, and erosion protection consistent with the RFCD Hydrologic Criteria and Drainage Design Manual.\""
    )
    quote_run.font.italic = True
    quote_run.font.color.rgb = RGBColor(0x55, 0x55, 0x55)

    doc.add_paragraph(
        "Upon inspecting the first submittal improvement plans (DSR_Ph3_Improvement_Plans_C1-C9.pdf, Sheet C-9), we verified "
        "that while the fundamental elevations and dimensions are present in isolated notes and graphical views—specifically, "
        "basin bottom at elevation 2,851.00 ft NAVD 88, 100-year design water surface elevation (WSEL) at 2,857.91 ft NAVD 88, "
        "emergency spillway crest elevation at 2,858.50 ft NAVD 88, top of berm elevation at 2,859.20 ft NAVD 88, and a downstream "
        "rip-rap apron dimensioned as 15.00 ft × 20.00 ft with D50 = 12 inches—they lack explicit vertical dimension chains "
        "and supporting hydraulic sizing calculations."
    )
    doc.add_paragraph(
        "Disposition: We cannot close comment G-4 with what is on Sheet C-9 today. We are amending Sheet C-9 for the upcoming "
        "resubmittal package to incorporate a dedicated Spillway Sizing & Freeboard Calculation block, explicit elevation dimension "
        "chains, and expanded cross-sectional callouts."
    )

    # Section 3
    add_heading_1("3. Master Drainage Study Amendment Determination")
    add_heading_2("3.1 Compliance with Accepted Master Drainage Study and CCRFCD Acceptance Letter")
    doc.add_paragraph(
        "The Master Drainage Study — Desert Sage Ranch (140 acres) (Revision 1, dated February 2022, prepared by Sundial Engineering & "
        "Survey and accepted by the Clark County Regional Flood Control District on February 28, 2022) established the framework "
        "drainage plan for the entire 140-acre subdivision across Phases 1, 2, and 3. The detention storage allocation is strictly "
        "governed by Table 4-1 of the accepted study:"
    )

    mds_bullets = [
        ("Phase 1: ", "45.0 gross acres, 39% impervious, allocated detention volume = 4.20 acre-feet."),
        ("Phase 2: ", "55.0 gross acres, 41% impervious, allocated detention volume = 5.80 acre-feet."),
        ("Phase 3: ", "40.0 gross acres, 42% impervious, allocated detention volume = 6.40 acre-feet."),
        ("Total Site: ", "140.0 gross acres, total allocated detention volume = 16.40 acre-feet.")
    ]
    for title, text in mds_bullets:
        bp = doc.add_paragraph(style='List Bullet')
        bp.paragraph_format.space_before = Pt(1)
        bp.paragraph_format.space_after = Pt(2)
        r_title = bp.add_run(title)
        r_title.font.bold = True
        bp.add_run(text)

    doc.add_paragraph(
        "Furthermore, Section 5 of the accepted Master Study and the CCRFCD Acceptance Letter establish a maximum permitted "
        "peak discharge cap of Q100 ≤ 78 cfs at the shared regional outfall at the southwest corner of the property."
    )

    add_heading_2("3.2 Master Study Amendment Determination")
    doc.add_paragraph(
        "Per the CCRFCD Acceptance Letter (page 2, Section \"Amendments\"), changes to accepted detention allocations, outfall "
        "allowance, or tributary area assumptions require a formal amendment to the study and district re-review prior to "
        "construction plan approval. However, the design refinements and calculations added to Sheet C-9 in response to comment G-4 "
        "do not alter the Phase 3 tributary area (40.0 acres), impervious cover (42%), allocated detention storage volume (6.40 acre-feet), "
        "basin bottom elevation (2,851.00 ft NAVD 88), 100-year water surface elevation (2,857.91 ft NAVD 88), or shared outfall "
        "discharge cap (Q100 ≤ 78 cfs)."
    )
    doc.add_paragraph(
        "Disposition: Because all parameters remain in exact numerical and spatial agreement with Table 4-1 of the accepted Master "
        "Drainage Study and the CCRFCD Acceptance Letter, no formal amendment to the accepted Master Drainage Study is triggered. "
        "The revisions constitute routine phase-level civil engineering detailing and clarification requested during agency review."
    )

    # Section 4
    add_heading_1("4. Revised Sheet C-9 Spillway Detail and Basin Notes Specifications")
    doc.add_paragraph(
        "To satisfy comment G-4 and Sundial's internal QA/QC procedures (QC-05 Rev. 4, checked by Priya Sarwal, EIT on August 18, 2026), "
        "Sheet C-9 of the resubmittal improvement plan set will incorporate the following exact details and basin notes:"
    )

    add_heading_2("4.1 Emergency Spillway Detail Specifications (Detail 4/C-9)")
    spillway_specs = [
        ("Weir Type & Location: ", "Broad-crested weir constructed over compacted fill on the eastern embankment berm of the detention basin within Common-Area Parcel \"E\"."),
        ("Crest Elevation: ", "2,858.50 ft NAVD 88."),
        ("Weir Dimensions: ", "Length = 20.00 ft (along the berm alignment); Width = 6.00 ft (in the direction of flow)."),
        ("Freeboard Relationships: ", "100-Year Design WSEL = 2,857.91 ft NAVD 88; Spillway Crest Elevation = 2,858.50 ft NAVD 88 (located 0.71 ft above the 100-year WSEL); Top of Berm Elevation = 2,859.20 ft NAVD 88 (located 0.70 ft above the spillway crest, and 1.29 ft above the 100-year WSEL)."),
        ("Crest and Slope Lining: ", "12-inch × 18-inch articulated concrete block (ACB) placed over non-woven geotextile filter fabric, extending across the 6-ft weir width and down the downstream embankment face."),
        ("Downstream Apron: ", "15.00 ft wide × 20.00 ft long grouted rip-rap apron with median stone size D50 = 12 inches over geotextile fabric, extending from the weir toe to natural grade at elevation 2,853.00 ft NAVD 88, preventing hydraulic scour.")
    ]
    for title, text in spillway_specs:
        bp = doc.add_paragraph(style='List Bullet')
        bp.paragraph_format.space_before = Pt(1)
        bp.paragraph_format.space_after = Pt(2)
        r_title = bp.add_run(title)
        r_title.font.bold = True
        bp.add_run(text)

    add_heading_2("4.2 Basin Notes (Revised Sheet C-9)")
    basin_notes = [
        ("Storage Allocation & Governing Study: ", "The detention basin is sized to store the Phase 3 allocation of 6.40 acre-feet between basin bottom elevation 2,851.00 ft NAVD 88 and 100-year design water surface elevation 2,857.91 ft NAVD 88, as tabulated in the Storage Summary Table on this sheet. Basin allocation is keyed to the accepted Master Drainage Study — Desert Sage Ranch (140 acres), Table 4-1, Revision 1 dated February 2022, accepted by the Clark County Regional Flood Control District on February 28, 2022."),
        ("Ownership and Maintenance: ", "Basin storage is provided within Common-Area Parcel \"E\" (see Sheet C-6). Common-Area Parcel \"E\" and all basin appurtenances (outlet control structure, orifice plate, emergency spillway, access ramp, maintenance path, and perimeter fencing) shall be owned, inspected, and maintained by the Desert Sage Ranch Community Association in accordance with the recorded CC&Rs and the approved O&M manual."),
        ("Freeboard Compliance: ", "Total freeboard between the 100-year design water surface elevation (2,857.91 ft NAVD 88) and the top of berm elevation (2,859.20 ft NAVD 88) is 1.29 ft, meeting and exceeding the CCRFCD minimum freeboard requirement of 1.00 foot. Spillway freeboard between the spillway crest elevation (2,858.50 ft NAVD 88) and the top of berm elevation (2,859.20 ft NAVD 88) is 0.70 ft."),
        ("Drainage and Outfall Attenuation: ", "Basin bottom shall be graded to positive drainage toward the outlet control structure at a minimum longitudinal slope of 0.5%, ensuring complete drainage of stored runoff within 72 hours of a design event. The outlet control orifice (12\" × 18\" opening in a 1/4\" steel plate on a 4' × 4' reinforced concrete headwall at invert elevation 2,851.00 ft NAVD 88) is sized to attenuate peak inflows such that the shared outfall discharge for the fully developed 140-acre subdivision satisfies the master study cap of Q100 ≤ 78 cfs.")
    ]
    for title, text in basin_notes:
        bp = doc.add_paragraph(style='List Bullet')
        bp.paragraph_format.space_before = Pt(1)
        bp.paragraph_format.space_after = Pt(2)
        r_title = bp.add_run(title)
        r_title.font.bold = True
        bp.add_run(text)

    # Section 5
    add_heading_1("5. Overflow Routing and Outfall Destination")
    doc.add_paragraph(
        "To answer precisely where emergency overflow ends up once it leaves the berm, we have traced the precise hydraulic "
        "flow path from the eastern embankment weir:"
    )
    routing_steps = [
        ("Embankment Overtopping Initiation: ", "During an extreme hydrologic event exceeding the 100-year, 24-hour design storm (inflow exceeding basin storage capacity and 30-inch outlet pipe capacity), water surface elevation in the basin rises above the emergency spillway crest elevation of 2,858.50 ft NAVD 88."),
        ("Weir Discharge: ", "Flow overtops the 20.00-ft wide broad-crested weir on the eastern embankment berm, spreading uniformly across the 6.00-ft wide articulated concrete block lined weir crest."),
        ("Dissipation and Apron Transition: ", "The cascading flow passes down the embankment face onto the 15.00 ft × 20.00 ft grouted rip-rap apron (D50 = 12 inches), which effectively dissipates hydraulic energy and transitions supercritical weir discharge to subcritical open-channel flow at natural grade elevation 2,853.00 ft NAVD 88."),
        ("Open Swale Conveyance: ", "Emerging from the downstream apron, the overflow enters the open drainage swale within Common-Area Parcel \"E\" (connecting to Common-Area Parcel \"D\" / park drainage swale)."),
        ("Right-of-Way Discharge: ", "The open swale conveys flow southerly within the recorded 25-foot drainage easement across the site remainder, discharging directly into the curb and gutter line of the Windmill Lane right-of-way (approximately 350 feet east of Desert Sage Parkway). From the Windmill Lane gutter line, flows enter the established regional storm drain infrastructure leading to the municipal flood control system, ensuring no adverse impacts to adjacent properties or offsite parcels.")
    ]
    for title, text in routing_steps:
        bp = doc.add_paragraph(style='List Bullet')
        bp.paragraph_format.space_before = Pt(1)
        bp.paragraph_format.space_after = Pt(2)
        r_title = bp.add_run(title)
        r_title.font.bold = True
        bp.add_run(text)

    # Section 6
    add_heading_1("6. Summary Table of Governing Values and Records")
    doc.add_paragraph(
        "For auditability and cross-reference, the key design values, governing parameters, and their source records are summarized below:"
    )

    table = doc.add_table(rows=1, cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr_cells = table.rows[0].cells
    hdr_titles = ["Parameter / Design Element", "Value / Specification", "Governing Record / Source"]
    for i, title in enumerate(hdr_titles):
        hdr_cells[i].text = title
        set_cell_background(hdr_cells[i], "003366")
        set_cell_margins(hdr_cells[i], top=100, bottom=100, left=150, right=150)
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        for r in p.runs:
            r.font.bold = True
            r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            r.font.size = Pt(10)

    col_widths = [Inches(2.2), Inches(2.2), Inches(2.6)]

    table_data = [
        ("Phase 3 Gross Tributary Area", "40.0 acres", "Master Drainage Study Table 4-1; Improvement Plans Sheet C-1 / C-3"),
        ("Phase 3 Detention Allocation", "6.40 acre-feet", "Master Drainage Study Table 4-1; CCRFCD Acceptance Letter (02/28/2022)"),
        ("Basin Bottom Elevation", "2,851.00 ft NAVD 88", "Master Drainage Study App. D-2; Improvement Plans Sheet C-9"),
        ("100-Year Design WSEL", "2,857.91 ft NAVD 88", "Master Drainage Study App. D-2; Improvement Plans Sheet C-9"),
        ("Emergency Spillway Crest Elevation", "2,858.50 ft NAVD 88", "Improvement Plans Sheet C-9 (Detail 4/C-9)"),
        ("Top of Berm Elevation", "2,859.20 ft NAVD 88", "Improvement Plans Sheet C-9 (Section A-A/C-9)"),
        ("Total Freeboard (Berm − WSEL)", "1.29 ft (exceeds 1.00 ft min)", "Improvement Plans Sheet C-9 Basin Notes; CCRFCD Manual"),
        ("Spillway Freeboard (Berm − Crest)", "0.70 ft", "Improvement Plans Sheet C-9 (Detail 4/C-9)"),
        ("Spillway Crest above 100-yr WSEL", "0.71 ft", "Improvement Plans Sheet C-9 (Detail 4/C-9)"),
        ("Shared Outfall Discharge Cap", "Q100 ≤ 78 cfs", "Master Drainage Study Section 5.2; CCRFCD Acceptance Letter"),
        ("Spillway Geometry & Lining", "Length = 20.00 ft; Width = 6.00 ft; 12\" × 18\" ACB over geotextile", "Improvement Plans Sheet C-9 (Detail 4/C-9)"),
        ("Downstream Apron Dimensions", "15.00 ft × 20.00 ft grouted rip-rap (D50 = 12 in) to elev. 2,853.00 ft", "Improvement Plans Sheet C-9 (Detail 4/C-9)"),
        ("QA/QC Procedure & Date", "Sundial QA/QC Procedure QC-05 Rev. 4, checked 08/18/2026", "DSR_Ph3_QAQC_Checklist.xlsx"),
        ("CCPW Review Comment G-4", "Application IP-26-100288 / FM-26-100290, dated 10/09/2026", "CC-PW_1stReview_Comments_10092026.pdf")
    ]

    for row_idx, data_tuple in enumerate(table_data):
        row = table.add_row()
        # Shading alternate rows
        bg_color = "F2F5F8" if row_idx % 2 == 1 else "FFFFFF"
        for col_idx, text in enumerate(data_tuple):
            cell = row.cells[col_idx]
            cell.text = text
            set_cell_background(cell, bg_color)
            set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
            p = cell.paragraphs[0]
            for r in p.runs:
                r.font.size = Pt(9.5)
                r.font.color.rgb = RGBColor(0x33, 0x33, 0x33)

    # Set column widths across all rows
    for row in table.rows:
        for idx, width in enumerate(col_widths):
            row.cells[idx].width = width

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    # Section 7
    add_heading_1("7. Conclusion and Action Plan")
    doc.add_paragraph(
        "Sundial will incorporate the emergency spillway sizing calculations, explicit freeboard dimension chains, and expanded "
        "rip-rap apron details onto revised Sheet C-9 for inclusion in the November 2026 resubmittal package. This approach "
        "fully resolves comment G-4, maintains strict compliance with the accepted Master Drainage Study without requiring an amendment, "
        "and keeps the project on schedule for the December 2026 final map recordation."
    )
    doc.add_paragraph(
        "Please let me know if you require any further coordination prior to final resubmittal package assembly."
    )

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    # Signature Block
    sig_p = doc.add_paragraph()
    sig_p.paragraph_format.keep_with_next = True
    sig_p.add_run("Respectfully submitted,\n").font.color.rgb = RGBColor(0x33, 0x33, 0x33)
    r_firm = sig_p.add_run("SUNDIAL ENGINEERING & SURVEY\n\n\n")
    r_firm.font.bold = True
    r_firm.font.color.rgb = RGBColor(0x00, 0x33, 0x66)
    
    r_sig = sig_p.add_run("(Signed)\n")
    r_sig.font.italic = True
    
    r_name = sig_p.add_run("Max Braddock, PE\n")
    r_name.font.bold = True
    
    r_title = sig_p.add_run("Project Manager / Drainage Lead\nNevada PE No. 14201")
    r_title.font.color.rgb = RGBColor(0x55, 0x55, 0x55)

    doc.save("/filesystem/Memo_to_Callaway_Spillway_2026-10-31.docx")
    print("Memo successfully created at /filesystem/Memo_to_Callaway_Spillway_2026-10-31.docx")

if __name__ == '__main__':
    build_memo()
