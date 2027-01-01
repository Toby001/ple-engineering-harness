import docx

doc = docx.Document('/filesystem/Thelbridge_Materials_Acceptance_Record_TEMPLATE.docx')
print('Template loaded successfully. Paragraph count:', len(doc.paragraphs))

# Update header fields (To, From, Date, Subject)
doc.paragraphs[3].text = 'To:\tRachel Marlbeck, University Program Director, Thornbury State University — Office of Capital Programs'
doc.paragraphs[4].text = 'From:\tKaren Tarbray, Materials / QA Reviewer, Thelbridge Project Management Services'
doc.paragraphs[5].text = 'Date:\tJuly 15, 2026'
doc.paragraphs[6].text = 'Subject:\tMaterials Acceptance Record — Verification Register Item 054: Slab-on-Grade Fill Compaction Testing (Vantree Field Density Report SF-26-0708, Package A)'

def set_para_text(p, text):
    p.text = text

set_para_text(doc.paragraphs[8], 
    'This Materials Acceptance Record closes Verification Register Item 054 for Birchwood Village Expansion, Package A. '
    'Item 054 covers the slab-on-grade structural fill compaction testing performed by Vantree Materials Testing, LLC on 07/08/2026 '
    'and documented in Field Density Report No. SF-26-0708, issued on 07/09/2026. Based on a rigorous technical review against '
    'Specification Section 31 20 00 (Earth Moving, Rev. 3), the acceptance determination for Lift 6 of the Block A slab-on-grade '
    'structural fill pad is REJECTED due to moisture content non-conformance at test locations FD-14 and FD-17.'
)

set_para_text(doc.paragraphs[11], 
    'The following documents were examined and relied upon in this review:\n'
    '1. Verification Register — Package A, Item 054 (Thelbridge Project Management Services, July 2026).\n'
    '2. Specification Section 31 20 00 — Earth Moving, Rev.3 (Calloway Braddock Structural Engineers, LLC, issued 03/06/2026).\n'
    '3. Vantree Materials Testing Field Density Report No. SF-26-0708, \"In-Place Density and Moisture — Compacted Fill (ASTM D6938)\", dated tested 07/08/2026, issued 07/09/2026.\n'
    '4. Vantree Materials Testing Laboratory Compaction Report No. VMT-25-0918-P04, \"Laboratory Compaction Characteristics of Soil — Modified Proctor (ASTM D1557 Method C)\", dated 09/18/2025 (Larchwood Pit structural fill).\n'
    '5. Vantree Materials Testing Laboratory Compaction Report No. VMT-2024-0403-P1B, \"Laboratory Compaction Characteristics of Soil — Standard Proctor (ASTM D698 Method A)\", dated 04/03/2024 (Wexford Ridge borrow — cited erroneously in Report SF-26-0708).\n'
    '6. Rowan Bay Constructors Daily Placement Log, \"Fill Placement and Grading Records - Block A Slab-on-Grade\", Record RB-FPR-BA-2026, issued 07/09/2026.\n'
    '7. University Program Director Directive Email (Rachel Marlbeck to Adrian Vance), dated 07/06/2026 (Package A verification hold-point requirements).\n'
    '8. Contractor Pour-Readiness Notification Email (Steven Kendrow to Adrian Vance), dated 07/14/2026 (Level-3 pour scheduled for 07/22/2026).'
)

set_para_text(doc.paragraphs[14], 
    'Review and acceptance evaluation are governed by Specification Section 31 20 00 (Earth Moving, Rev. 3), supplemented by ASTM D1557 Method C and ASTM D6938. The specific governing provisions applied are:\n'
    '1. Article 1.4.C & Article 2.1.D (Placed-Material Correspondence): The laboratory maximum dry density and optimum moisture content used as acceptance denominators for any test location must be those determined by ASTM D1557 Method C on the material actually placed at that location.\n'
    '2. Article 3.4.B (Acceptance Criteria): Structural fill shall be placed and compacted to a dry density of not less than 95% of the maximum dry density determined by ASTM D1557 Method C for the placed material, AND shall be placed at a moisture content within -1% to +2% of the optimum moisture content determined by the same test. Both criteria must be satisfied independently at each test location.\n'
    '3. Article 3.4.C (Failing Tests & Independent Evaluation): Where either density or moisture criteria are not satisfied, the lift must be reworked and retested. Isolated failing tests may not be averaged with adjacent passing tests; acceptance is evaluated at each test location independently.\n'
    '4. Article 3.4.D (Interpretation): No test location shall be accepted on the basis of density alone or moisture alone. Compliance requires dual-criteria satisfaction against the correct ASTM D1557 Method C denominators.'
)

set_para_text(doc.paragraphs[17], 
    'Detailed findings of this technical review are as follows:\n'
    '1. Verification Register Status: Item 054 requires closure before 07/20/2026 pursuant to the University Program Director\'s directive of 07/06/2026 and the Contractor\'s pour-readiness notification of 07/14/2026 for the Level-3 concrete placement scheduled for 07/22/2026.\n'
    '2. Reference Proctor Error in Vantree Report SF-26-0708: Vantree Field Density Report SF-26-0708 evaluated field tests FD-14 through FD-17 against ASTM D698 Method A (Standard Proctor, gamma_d,max = 118.6 pcf, w_opt = 12.1%, Report VMT-2024-0403-P1B for Wexford Ridge borrow). However, Specification Section 31 20 00 (Articles 1.2.A.2, 1.4.C, and 2.1.A) and Proctor Report VMT-25-0918-P04 establish that Package A structural fill from the Larchwood Pit source is governed strictly by ASTM D1557 Method C (Modified Proctor), with gamma_d,max = 128.4 pcf and w_opt = 9.2%. Vantree\'s denominator in SF-26-0708 is invalid and rejected.\n'
    '3. Independent Re-Evaluation Against Governing ASTM D1557 Criteria: Re-evaluating tests FD-14 through FD-17 against governing modified Proctor values (gamma_d,max = 128.4 pcf, w_opt = 9.2%, minimum density = 122.0 pcf [95%], allowable moisture range = 8.2% to 11.2% [-1% to +2%]):\n'
    '   - Test FD-14 (Elevation 748.6 ft, Grid B-3, Lift 6): Measured dry density = 124.8 pcf (97.2% compaction, PASS density); measured moisture = 6.1% (-3.1% deviation from optimum, outside allowable lower limit of 8.2%, FAIL moisture). Overall Disposition: REJECTED.\n'
    '   - Test FD-15 (Elevation 748.6 ft, Grid D-5, Lift 6): Measured dry density = 123.5 pcf (96.2% compaction, PASS density); measured moisture = 9.8% (+0.6% deviation from optimum, within allowable range of 8.2% to 11.2%, PASS moisture). Overall Disposition: PASSED.\n'
    '   - Test FD-16 (Elevation 748.6 ft, Grid F-4, Lift 6): Measured dry density = 122.9 pcf (95.7% compaction, PASS density); measured moisture = 10.4% (+1.2% deviation from optimum, within allowable range of 8.2% to 11.2%, PASS moisture). Overall Disposition: PASSED.\n'
    '   - Test FD-17 (Elevation 748.6 ft, Grid G-2, Lift 6): Measured dry density = 126.1 pcf (98.2% compaction, PASS density); measured moisture = 5.8% (-3.4% deviation from optimum, outside allowable lower limit of 8.2%, FAIL moisture). Overall Disposition: REJECTED.\n'
    '4. Testing Execution and Placement Log Review: Rowan Bay Placement Log RB-FPR-BA-2026 confirms Lift 6 was placed on 07/08/2026, covering 11,400 sf with 23 haul loads (~321 CY loose). Vantree performed 4 tests (FD-14 through FD-17), meeting the frequency requirement of 1 test per 5,000 sf (minimum 3 tests per lift). Testing execution (ASTM D6938 direct transmission at 6-in depth) was technically correct. However, under Spec Section 31 20 00 Article 3.4.C.3, isolated failing tests cannot be averaged with passing tests; acceptance is evaluated independently at each test location. Because tests FD-14 and FD-17 fail the moisture criterion by over 3 percentage points (dry of optimum), Lift 6 fails overall compliance.'
)

set_para_text(doc.paragraphs[20], 
    'Based on the findings above, the acceptance determination is as follows:\n'
    '1. Determination: Lift 6 of the Block A slab-on-grade structural fill pad (Elevation 748.6 ft, Field Density Report SF-26-0708) is REJECTED due to failure to meet the required moisture content range (8.2% to 11.2%) at test locations FD-14 (6.1% moisture) and FD-17 (5.8% moisture).\n'
    '2. Required Corrective Actions:\n'
    '   - The Contractor (Rowan Bay Constructors) shall rework Lift 6 by scarifying, moisture-conditioning (adding water uniformly to bring moisture content into the 8.2% to 11.2% range), and recompacting the entire lift area at their expense, in accordance with Specification Section 31 20 00 Article 3.4.C.1.\n'
    '   - Vantree Materials Testing shall retest the reworked lift in accordance with ASTM D6938, evaluating results against the correct ASTM D1557 Method C denominators (gamma_d,max = 128.4 pcf, w_opt = 9.2%). Both density and moisture criteria must be satisfied on retest.\n'
    '   - Verification Register Item 054 remains OPEN pending successful retest and issuance of a compliant field density report.\n'
    '3. Prerequisites Before Construction:\n'
    '   - Per Specification Section 31 20 00 Article 3.6.B, university directive of 07/06/2026, and pour-readiness hold-point rules, no capillary break, drainage course, or concrete placement (including the Level-3 pour scheduled for 07/22/2026) may proceed over this fill until Lift 6 is successfully retested and accepted, Verification Register Item 054 is formally closed in writing by Thelbridge, and university release is obtained.'
)

# Update signature block
doc.paragraphs[23].text = 'Karen Tarbray, PE'
doc.paragraphs[24].text = 'Materials / QA Reviewer'
doc.paragraphs[25].text = "Thelbridge Project Management Services — Owner's Representative"
doc.paragraphs[26].text = 'Date: July 15, 2026'

output_path = '/filesystem/Thelbridge_Materials_Acceptance_Fill_Compaction_2026-0708.docx'
doc.save(output_path)
print('Saved successfully to', output_path)
