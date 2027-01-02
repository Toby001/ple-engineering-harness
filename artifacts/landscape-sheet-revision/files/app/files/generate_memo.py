import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
import os

doc = docx.Document()

# Set standard margins
for section in doc.sections:
    section.top_margin = Inches(1.0)
    section.bottom_margin = Inches(1.0)
    section.left_margin = Inches(1.0)
    section.right_margin = Inches(1.0)

# Memo Header
title_p = doc.add_paragraph()
title_run = title_p.add_run('MEMORANDUM')
title_run.bold = True
title_run.font.size = Pt(16)
title_run.font.color.rgb = RGBColor(0, 51, 102)
title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER

meta_table = doc.add_table(rows=4, cols=2)
meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
meta_data = [
    ('TO:', 'Garrett Nokes, Vice President, Land Development, Callaway Land Partners'),
    ('FROM:', 'Max Braddock, Project Manager, Sundial Engineering & Survey'),
    ('DATE:', 'October 31, 2026'),
    ('SUBJECT:', 'Desert Sage Ranch Phase 3 — Feasibility Evaluation of 11/30 Resubmittal for Comment L-4 (Street Tree Revision) and Associated Landscape/Map Requirements')
]
for i, (k, v) in enumerate(meta_data):
    row = meta_table.rows[i]
    cell_k = row.cells[0]
    cell_v = row.cells[1]
    cell_k.text = k
    cell_v.text = v
    cell_k.paragraphs[0].runs[0].bold = True
    cell_k.width = Inches(1.2)
    cell_v.width = Inches(5.3)

doc.add_paragraph().add_run().font.size = Pt(6)

def add_heading_1(text):
    h = doc.add_paragraph()
    run = h.add_run(text)
    run.bold = True
    run.font.size = Pt(13)
    run.font.color.rgb = RGBColor(0, 51, 102)
    h.paragraph_format.space_before = Pt(12)
    h.paragraph_format.space_after = Pt(4)
    return h

def add_heading_2(text):
    h = doc.add_paragraph()
    run = h.add_run(text)
    run.bold = True
    run.font.size = Pt(11)
    run.font.color.rgb = RGBColor(51, 51, 51)
    h.paragraph_format.space_before = Pt(8)
    h.paragraph_format.space_after = Pt(2)
    return h

# 1. Executive Answer & Commitment Feasibility
add_heading_1('1. Executive Answer & Commitment Feasibility')
doc.add_paragraph(
    'You asked whether Sundial Engineering & Survey and Callaway Land Partners can commit to the November 30, 2026 '
    'resubmittal target date for the Desert Sage Ranch Phase 3 improvement plans and final map package back to Dale Yeoman '
    'at Clark County Public Works (CCPW), specifically incorporating the street tree revision required by Comment L-4. '
    'Based on our technical workload and coordination review as of October 31, 2026, our conclusion is as follows:'
)

p_callout = doc.add_paragraph()
p_callout_run = p_callout.add_run(
    'COMMITMENT FEASIBILITY CONCLUSION:\n'
    'It is technically feasible to redline landscape sheets L-1, L-2, and L-4, increase the street tree count from 58 to '
    '208 to satisfy Comment L-4, update the annual irrigation demand worksheet, and adjust the Engineer\'s Estimate by '
    'our internal completion target of November 22, 2026, thereby meeting the November 30 resubmittal date. However, an '
    'unconditioned commitment is NOT RECOMMENDED unless four prerequisite items—specifically physical utility corridor '
    'clearances, irrigation and cost adjustments, HOA park amenity resolution, and statutory map runway confirmation—are '
    'addressed immediately.'
)
p_callout.paragraph_format.left_indent = Inches(0.5)
p_callout.paragraph_format.right_indent = Inches(0.5)
p_callout_run.bold = True
p_callout_run.font.color.rgb = RGBColor(153, 0, 0)

doc.add_paragraph(
    'While your directive of October 26 is clear—to treat L-2 and L-4 as clerical redlines and keep the package moving '
    'without introducing added process—proceeding without clearing the underlying technical conflicts and stakeholder '
    'expectations introduces severe secondary exposure. Specifically, adding 150 large trees into narrow right-of-way '
    'planting strips without verifying dry utility trench composite alignments (U-1) risks direct physical clashes that '
    'will trigger re-review rejections. Furthermore, unresolved community expectations regarding park amenities (Parcel A / '
    'Parcel D) risk coordinated homeowner intervention at the Enterprise Town Advisory Board (TAB) meeting on November 18, '
    '2026, which would directly contradict your objective of avoiding public hearing delays.'
)

# 2. Analysis of Comment L-4 vs. Current Sheets and Resubmittal Tracker
add_heading_1('2. Analysis of Comment L-4 vs. Current Landscape Sheets and Resubmittal Tracker')
doc.add_paragraph(
    'On October 9, 2026, CCPW Development Review issued its first-round review letter (App. IP-26-100288 / FM-26-100290) '
    'signed by Dale Yeoman. Comment L-4 specifically targets the street frontage planting density for Phase 3:'
)

p_l4 = doc.add_paragraph()
p_l4.paragraph_format.left_indent = Inches(0.5)
r_l4 = p_l4.add_run(
    'Comment L-4: "Street frontage planting shall meet the Title 30 ch. 30.64 standard of one (1) tree per twenty (20) '
    'linear feet of street frontage. Based on 4,160 linear feet of frontage, 208 trees are required; 58 trees are shown. '
    'Provide revised planting plan and a revised annual irrigation demand with the resubmittal."'
)
r_l4.italic = True

doc.add_paragraph(
    'Cross-checking this comment against our current design documents and tabulation workbook (DSR_Ph3_Turf_Planting_Tabulation.xlsx) '
    'reveals the following baseline metrics and required revisions:'
)

table_metrics = doc.add_table(rows=5, cols=3)
table_metrics.alignment = WD_TABLE_ALIGNMENT.CENTER
headers = ['Parameter / Document Item', 'Current Approved/Submitted Value', 'Revised Requirement (L-4 Compliance)']
for j, h in enumerate(headers):
    cell = table_metrics.rows[0].cells[j]
    cell.text = h
    cell.paragraphs[0].runs[0].bold = True

data_metrics = [
    ('Total Street Frontage (Dedicated R/W)', '4,160 linear feet', '4,160 linear feet (unchanged)'),
    ('Street Tree Density Standard', '1 tree per 20 LF (Title 30 ch. 30.64)', '1 tree per 20 LF (mandatory code)'),
    ('Required Street Trees', '208 trees (calculated)', '208 trees (mandatory)'),
    ('Current Trees Shown on Sheets L-1/L-2', '58 trees (34 Windmill, 16 Collector, 8 Rainbow)', '208 trees (+150 net addition)')
]

for i, row_data in enumerate(data_metrics):
    row = table_metrics.rows[i+1]
    for j, val in enumerate(row_data):
        row.cells[j].text = val

for row in table_metrics.rows:
    for cell in row.cells:
        cell.paragraphs[0].paragraph_format.space_before = Pt(3)
        cell.paragraphs[0].paragraph_format.space_after = Pt(3)

doc.add_paragraph(
    'To implement this revision, Ocotillo Landscape Studio (Bea Cortland, PLA #742) must modify three design sheets and '
    'two supporting calculations:'
)
doc.add_paragraph('• Sheet L-1 (Cover & Plant Schedule): Update plant quantities, species distribution, and material tallies to reflect the 150 additional 24-inch box trees (Chilopsis linearis, Parkinsonia x \'Desert Museum\', Prosopis \'Phoenix\').', style='List Bullet')
doc.add_paragraph('• Sheet L-2 (Streetscape Plan & Sections): Reconfigure tree spacing along the 2,560 LF Windmill Lane frontage, 1,180 LF interior collector, and 420 LF Rainbow Boulevard frontage to accommodate 208 trees while maintaining horizontal utility clearances.', style='List Bullet')
doc.add_paragraph('• Sheet L-4 (Entry Monument & Frontage Details): Adjust frontage entry planting details to match expanded tree groupings.', style='List Bullet')
doc.add_paragraph('• Annual Irrigation Demand Worksheet: Recalculate per-tree annual water allowance. Adding 150 trees at 2,000 gallons/tree/year increases annual tree water demand by 300,000 gallons (0.92 ac-ft/year), bringing total annual irrigation demand from 3.28 ac-ft/year to 4.20 ac-ft/year across the 40,600 sf total planted area.', style='List Bullet')
doc.add_paragraph('• Engineer\'s Estimate of Probable Cost (Item B-01 / B-04 / Section 6): Update landscape and irrigation subtotal to account for 150 additional 24-inch box trees and associated point-source drip emitter assemblies and lateral lines.', style='List Bullet')

# 3. Prerequisites & Critical Path Items ("What Has to Happen First")
add_heading_1('3. Prerequisites & Critical Path Items (\"What Has to Happen First\")')
doc.add_paragraph(
    'To ensure that the November 30 resubmittal is successful and does not result in a second-round rejection or public '
    'hearing controversy, the following four prerequisites must be addressed prior to finalizing plan revisions:'
)

add_heading_2('Prerequisite 1: Physical Space & Utility Conflict Resolution for 150 Additional Trees')
doc.add_paragraph(
    'Adding 150 large trees (24-inch box) along 4,160 linear feet of street frontage increases tree density to one tree '
    'every 20 linear feet on average. In narrow planting strips (such as the 6.5-foot parkways along interior collectors), '
    'root balls and canopy spreads will interact directly with underground utilities (water, sewer, storm drain) and overhead '
    'dry utility joint-trench lines shown on Composite Utility Plan U-1. Before L-2 and L-4 are redlined, Sundial\'s utilities '
    'lead must cross-check the proposed tree locations against the dry utility composite and Clark County Uniform Design and '
    'Construction Standards (UDACS) horizontal separation rules (minimum 10-foot horizontal separation between water and '
    'sanitary sewer mains, and 18-inch vertical clearance at crossings).'
)

add_heading_2('Prerequisite 2: Irrigation Demand & Cost Estimate Update')
doc.add_paragraph(
    'Comment L-4 explicitly requires an updated annual irrigation demand calculation. The current water budget '
    '(DSR_Irrigation_Demand_Worksheet.xlsx) tabulates 74 total trees consuming 148,000 gal/yr (0.45 ac-ft/yr). Incorporating '
    '150 additional street trees increases the total tree count to 224 trees, raising annual tree water consumption by '
    '300,000 gallons/year to 448,000 gal/yr (1.37 ac-ft/yr). Total annual irrigation demand across the project rises from '
    '3.28 ac-ft/yr to 4.20 ac-ft/yr. Simultaneously, Jonathan Kessler (Sundial principal engineer) and Bea Cortland must update '
    'Section 6 of the Engineer\'s Estimate (DSR_Ph3_Engineers_Estimate.xlsx) to incorporate the 150 additional tree units '
    'and lateral drip lines, ensuring the bonded amount ($5,357,000 total) accurately reflects the expanded scope.'
)

add_heading_2('Prerequisite 3: Client Direction on Park Amenities (Parcel A / Parcel D) and HOA Coordination')
doc.add_paragraph(
    'While Comment L-2 / L-3 regarding nonfunctional turf has been successfully resolved by legal counsel (Adrienne Vogel memo '
    'dated 10/20/2026 confirming that R-2 single-family zoning exempts Phase 3 common-area park Parcel A / Parcel D from AB 356 '
    'conversion mandates), a parallel community relations risk exists. On October 17, 2026, Ruthann Meeker (Community '
    'Association Manager, Sagebrook Community Management) submitted a formal letter on behalf of the Phase 1/2 HOA Board '
    'expressing strong concern that the Phase 3 common-area park omits playground amenities (slides, swings, climbing '
    'structures) present in Phase 1/2. Furthermore, the letter warns that homeowners have organized to speak during public '
    'comment at the Enterprise Town Advisory Board (TAB) meeting on November 18, 2026 (Lorna Pike, Chair). Callaway must '
    'decide whether to incorporate playground equipment into Parcel A / Parcel D or engage in proactive outreach before '
    'the TAB meeting to prevent public hearing opposition.'
)

add_heading_2('Prerequisite 4: Tentative Map / Successive Final Map Presentation Deadline Confirmation')
doc.add_paragraph(
    'Comment M-1 in the County review letter advises the applicant to confirm the successive final map presentation deadline '
    'under NRS 278.360 with Comprehensive Planning. While title officer Neil Petrosyan (Silver Butte Title email dated '
    '10/26/2026, Order SBT-2026-04188) confirmed that Tentative Map TM-22-500041 (approved 03/14/2022) carries a 4-year '
    'base life to March 14, 2026, plus a 2-year statutory extension out to March 14, 2028, Principal Planner Odette Marchetti '
    'requires formal written verification of the Phase 1/2 recordation sequence to establish the exact successive map '
    'clock. Max Braddock must obtain formal written confirmation from Comprehensive Planning by November 6, 2026, to '
    'validate that the December 18, 2026 recordation target is fully supported by statutory runway.'
)

# 4. Recommended Action Plan & Timeline
add_heading_1('4. Recommended Action Plan & Immediate Next Steps')
doc.add_paragraph(
    'To achieve the November 30 resubmittal target safely while satisfying your directive to avoid unnecessary delays, '
    'we recommend the following gated action plan:'
)

tasks = [
    ('By Nov 03, 2026:', 'Sundial survey/utilities leads complete utility clearance check (U-1 composite vs. 150 tree locations).'),
    ('By Nov 06, 2026:', 'Max Braddock confirms NRS 278.360 successive map schedule with Odette Marchetti (CC Comprehensive Planning) and finalizes Title Schedule B exception review.'),
    ('By Nov 07, 2026:', 'Callaway provides formal direction on Parcel A / Parcel D park playground amenities and authorizes community outreach to Sagebrook HOA (Ruthann Meeker).'),
    ('By Nov 13, 2026:', 'Ocotillo Landscape Studio (Bea Cortland) completes revised sheets L-1, L-2, L-4, updated plant schedule, and revised annual irrigation demand worksheet.'),
    ('By Nov 18, 2026:', 'Enterprise TAB meeting (monitor public comment; deploy outreach if needed).'),
    ('By Upload / Nov 22, 2026:', 'Sundial completes internal QA/QC checklist, Jonathan Kessler seals revised estimate, and package is compiled for resubmittal.'),
    ('By Nov 30, 2026:', 'Formal resubmittal package transmitted to Dale Yeoman (Clark County Public Works).')
]

for t_date, t_desc in tasks:
    p_t = doc.add_paragraph()
    r_date = p_t.add_run(f'• {t_date} ')
    r_date.bold = True
    p_t.add_run(t_desc)

doc.add_paragraph().add_run().font.size = Pt(8)
p_sig = doc.add_paragraph()
p_sig.add_run('Respectfully submitted,\n\n\n_____________________________________\nMax Braddock, Project Manager\nSundial Engineering & Survey')

os.makedirs('output', exist_ok=True)
doc.save('output/DSR_Ph3_Callaway_L4_Resubmittal_Memo.docx')
print('Memorandum generated successfully at output/DSR_Ph3_Callaway_L4_Resubmittal_Memo.docx')
