import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

doc = docx.Document()

# Set margins
for section in doc.sections:
    section.top_margin = Inches(1.0)
    section.bottom_margin = Inches(1.0)
    section.left_margin = Inches(1.0)
    section.right_margin = Inches(1.0)

# Colors
COLOR_PRIMARY = RGBColor(31, 78, 121)     # Deep Navy
COLOR_SECONDARY = RGBColor(89, 89, 89)   # Slate Grey
COLOR_TEXT = RGBColor(51, 51, 51)        # Charcoal Body

# Helper function for headings
def add_heading_1(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(13)
    run.font.color.rgb = COLOR_PRIMARY
    return p

def add_heading_2(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(11)
    run.font.color.rgb = COLOR_PRIMARY
    return p

def add_body_paragraph(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(text)
    run.font.size = Pt(11)
    run.font.color.rgb = COLOR_TEXT
    return p

# --- Letterhead ---
p_head = doc.add_paragraph()
p_head.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_head.paragraph_format.space_after = Pt(12)
run_h1 = p_head.add_run('ALLENIOM UTILITIES — DER PROGRAM OFFICE\n')
run_h1.bold = True
run_h1.font.size = Pt(13)
run_h1.font.color.rgb = COLOR_PRIMARY

run_h2 = p_head.add_run('4200 Veldmere Boulevard, Halston, Alleron 01HA · (612) 555-0100 · alleniom.com')
run_h2.font.size = Pt(9)
run_h2.font.color.rgb = COLOR_SECONDARY

# --- Date ---
p_date = doc.add_paragraph('July 14, 2025')
p_date.paragraph_format.space_after = Pt(12)
p_date.runs[0].font.size = Pt(11)
p_date.runs[0].font.color.rgb = COLOR_TEXT

# --- Recipient ---
p_recip = doc.add_paragraph(
    'Imogen Strathe, Project Manager\n'
    'Halbray Community Solar LP\n'
    '6120 Halbray Road\n'
    'Kelloway Township, Alleron 07KT'
)
p_recip.paragraph_format.space_after = Pt(12)
p_recip.paragraph_format.line_spacing = 1.15
p_recip.runs[0].font.size = Pt(11)
p_recip.runs[0].font.color.rgb = COLOR_TEXT

# --- Subject ---
p_subj = doc.add_paragraph()
p_subj.paragraph_format.space_after = Pt(14)
run_s_lbl = p_subj.add_run('SUBJECT: ')
run_s_lbl.bold = True
run_s_lbl.font.size = Pt(11)
run_s_lbl.font.color.rgb = COLOR_PRIMARY
run_s_txt = p_subj.add_run('CONFIRMATION OF PRE-PTO BACKFEED REQUEST — HALBRAY FIELD SOLAR SITE 3 (PXA-2024-0002, FEEDER ALN-159)')
run_s_txt.bold = True
run_s_txt.font.size = Pt(11)
run_s_txt.font.color.rgb = COLOR_PRIMARY

# --- Salutation ---
p_sal = doc.add_paragraph('Dear Ms. Strathe,')
p_sal.paragraph_format.space_after = Pt(6)
p_sal.runs[0].font.size = Pt(11)
p_sal.runs[0].font.color.rgb = COLOR_TEXT

# --- Opening ---
add_body_paragraph(
    'This letter serves as Alleniom Utilities’ formal engineering response to your letter dated July 9, 2025, '
    'requesting pre-PTO backfeed for Halbray Field Solar Site 3 (Application PXA-2024-0002) from Feeder ALN-159 on '
    'July 29, 2025. Working from the project records as they stand at July 14, 2025, and evaluating the installation '
    'from the perspective of a licensed electrical engineer, this response confirms our operational assessment, '
    'outlines the governing conditions, and details the sole statutory prerequisite that currently stands in the way.'
)

add_heading_1('1. Direct Answer: Confirmation of Backfeed Date')
add_body_paragraph(
    'Alleniom Utilities confirms that we can and will accommodate your requested pre-PTO backfeed date of '
    'July 29, 2025, for Halbray Field Solar Site 3 from Feeder ALN-159. However, this confirmation is strictly '
    'conditional upon the successful passage and formal sign-off of the Kelloway Township final electrical inspection '
    'scheduled for July 24, 2025. Provided that final municipal approval is granted under Permit EP-25-0418, all utility-side '
    'infrastructure and records are fully prepared to support energization on your requested date.'
)

add_heading_1('2. Engineering Basis and Utility Record Review (As of 07/14/2025)')
add_body_paragraph(
    'A comprehensive technical review of the project records as of July 14, 2025, confirms that all utility-side '
    'prerequisites and customer construction requirements have progressed satisfactorily:'
)

# Bullet points for utility records
bullet_items = [
    ('Interconnection Service Agreement (ISA): ', 'Executed on November 18, 2024 (ISA-Halbray-Field-Site-3) for a 2.3 MW ac generating facility interconnecting at 13.2 kV on Feeder ALN-159.'),
    ('Utility SCADA/RTU Installation: ', 'The utility-owned RTU was installed and successfully passed end-to-end point-to-point testing on July 02, 2025, and was formally accepted by SCADA/EMS Engineering (Marcus Deele) per TCS-02 §3.6.'),
    ('POI Recloser Settings & Study: ', 'Protection coordination study and POI recloser settings were issued by Distribution Protection Engineering (N. Achterberg, P.E.) on June 16, 2025, per DPS-07 §5.1.'),
    ('POI Recloser Site Acceptance: ', 'Site acceptance tests (items 1 through 7) were fully completed and accepted in writing by Distribution Protection Engineering (N. Achterberg, P.E.) on July 07, 2025, per DPS-07 §6.2.'),
    ('Revenue Metering: ', 'Revenue meter RM-0002 was set at the primary interconnection point by Alleniom Metering on July 08, 2025.'),
    ('Customer Equipment Design: ', 'Per equipment schedules and drawings prepared by Tamsworth Electrical Constructors Inc. (Lic. #EC-11847, Rev B dated 06/20/2025), the site comprises four inverter skids (eight Nordreem NG-XT-225 and four NG-XT-125 units, totaling 2,300 kW ac), an 800 V ac collection system, collection switchboard CSB-1 (2,500 A bus, 2,000 A main breaker, 65 kA short-circuit rating against an available fault current of 31.4 kA, providing a 51.7% thermal/dynamic withstand margin), and a 2,500 kVA pad-mounted step-up transformer T-1 (13.2 kV grounded wye to 800Y/462 V secondary, 5.75% impedance). Grounding electrode resistance was verified at 3.1 ohms on June 20, 2025.')
]

for prefix, text in bullet_items:
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    run_b = p.add_run(prefix)
    run_b.bold = True
    run_b.font.size = Pt(11)
    run_b.font.color.rgb = COLOR_TEXT
    run_t = p.add_run(text)
    run_t.font.size = Pt(11)
    run_t.font.color.rgb = COLOR_TEXT

add_heading_1('3. What Stands in the Way: Prerequisites and Responsibilities')
add_body_paragraph(
    'While utility-side construction, protection engineering, and SCADA integration are complete, the following '
    'three conditions must be settled before pre-PTO backfeed can be executed on July 29, 2025:'
)

conditions = [
    ('1. AHJ Final Electrical Inspection & Approval (Mandatory Prerequisite): ', 
     'Kelloway Township Building Department Electrical Permit EP-25-0418 (issued May 12, 2025, to Tamsworth Electrical Constructors Inc. under NFPA 70 / NEC 2023 per Township Ordinance 2024-03) explicitly mandates: "No permitted work shall be energized before final approval." The final inspection by Inspector Graham Telford is booked for July 24, 2025. Halbray Community Solar LP and its electrical contractor must successfully pass this inspection and obtain formal Building Department sign-off prior to July 29, 2025. If the inspection is delayed or fails, backfeed energization cannot proceed.'),
    ('2. Distribution Operations Switching Order Coordination: ', 
     'Per the ISA pre-PTO backfeed term, backfeed switching on Feeder ALN-159 must be performed by Distribution Operations under its own formal switching order. Our DER Program Office will coordinate with Distribution Operations upon receipt of the AHJ final approval sign-off.'),
    ('3. Strict Adherence to Non-Parallel and Disabled Inverter Status: ', 
     'Pre-PTO backfeed is strictly limited to energizing the step-up transformer (T-1) and ac collection system for construction and pre-start commissioning checks. Under the ISA, all inverters must remain electrically disabled and incapable of parallel operation during backfeed. Parallel operation and commercial operation (PTO) are strictly prohibited prior to formal PTO issuance, which requires subsequent telemetry verification (TCS-02 §5) and witness test determination.')
]

for prefix, text in conditions:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.15
    run_b = p.add_run(prefix)
    run_b.bold = True
    run_b.font.size = Pt(11)
    run_b.font.color.rgb = COLOR_PRIMARY
    run_t = p.add_run(text)
    run_t.font.size = Pt(11)
    run_t.font.color.rgb = COLOR_TEXT

add_heading_1('4. Conclusion and Next Steps')
add_body_paragraph(
    'We applaud your team’s efficient construction completion on July 3, 2025, and look forward to energizing Site 3 '
    'on July 29, 2025. To maintain this schedule, please ensure that Inspector Graham Telford’s final sign-off under '
    'Permit EP-25-0418 is transmitted to our office immediately following the July 24, 2025 inspection. In parallel, our '
    'DER Program Office has opened a tracking work package in OpenProject (Project: DER Program Backlog Review, WP #47) '
    'to monitor these pre-backfeed milestones.'
)

add_body_paragraph(
    'Should you have any questions or require coordination regarding the switching order or inspection logistics, '
    'please contact the DER Program Office at (612) 555-0100.'
)

doc.add_paragraph()
p_sig = doc.add_paragraph(
    'Sincerely,\n\n'
    'Alleniom Utilities DER Program Office\n'
    'Licensed Electrical Engineer, PE\n'
    'Alleniom Utilities'
)
p_sig.paragraph_format.space_before = Pt(12)
p_sig.paragraph_format.line_spacing = 1.15
p_sig.runs[0].font.size = Pt(11)
p_sig.runs[0].font.color.rgb = COLOR_TEXT

doc.save('/filesystem/Halbray_Backfeed_Reply.docx')
print('Successfully generated /filesystem/Halbray_Backfeed_Reply.docx')
