import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

def generate_memo():
    doc = docx.Document('/filesystem/Thelbridge_Verification_Memo_TEMPLATE_v1.docx')
    
    # Update header metadata
    doc.paragraphs[3].text = "To: Adrian Vance, Project Engineer, Thelbridge Project Management Services (cc: Rachel Marlbeck, University Program Director, Thornbury State University)"
    doc.paragraphs[4].text = "From: Rahul Nimkar, Geotechnical Reviewer, Thelbridge Project Management Services"
    doc.paragraphs[5].text = "Date: July 20, 2026"
    doc.paragraphs[6].text = "Subject: Verification Memorandum — Package A Verification Register Item 051: Block C Spread Footing Settlement and Long-Term Clay Consolidation"

    # Section 1: PURPOSE
    doc.paragraphs[8].text = (
        "This memorandum addresses Item 051 on the Package A Verification Register, assigned to Rahul Nimkar "
        "as Geotechnical Reviewer and falling due on July 20, 2026 (two days prior to the Level-3 concrete placement "
        "contractual hold-point scheduled for July 22, 2026). This review evaluates the structural and geotechnical "
        "design of the Block C spread-footing foundations, specifically examining the long-term primary consolidation "
        "settlement of the compressible CL clay aquitard underlying the footings. The evaluation determines whether the "
        "foundation design complies with project settlement criteria (1.0 inch total settlement, 0.5 inch differential "
        "settlement) and whether the settlement analysis is complete, reconciled against project tolerances, and "
        "correlated with field settlement monitoring records."
    )

    # Section 2: DOCUMENTS REVIEWED
    doc.paragraphs[11].text = (
        "The following project records, geotechnical reports, calculations, specifications, and field monitoring "
        "records were reviewed in detail:\n"
        "1. Kelbrook Geotechnical, Inc. — Geotechnical Investigation Report, Package A, Report KGI-2024-0417 Rev.2, "
        "dated February 14, 2025 (specifically Section 4.3 stratigraphy, Section 5 soil parameters, and Section 9.1 Block C "
        "spread footing recommendations).\n"
        "2. Vantree Materials Testing, LLC — Laboratory Consolidation Test Report, Report VMT-2025-0109-CON, dated "
        "January 9, 2025, covering ASTM D2435 one-dimensional consolidation tests on Shelby-tube samples B-06 U3 "
        "(El. 727.5) and B-08 U2 (El. 731.0).\n"
        "3. Calloway Braddock Structural Engineers, LLC — Structural Calculation CB-GEO-007 Rev.0, dated September 30, "
        "2025, 'Block C Spread Footing Settlement' (Prepared by Gregory Nash, PE; Checked by M. Halbrook, PE).\n"
        "4. Thelbridge Project Management Services — Thelbridge Review Comment and Verification Register — Package A "
        "(Rev. 2026.07, Item 051).\n"
        "5. Rowan Bay Constructors (Survey Crew 3, Dennis Halloran, PLS) — Settlement Monitoring Records — Block C, "
        "Workbook SM-BLKC-2026-Rev14.xlsx, latest reading date June 26, 2026 (Rounds 1 through 15).\n"
        "6. Specification Section 31 20 00 — Earth Moving, Rev.3.\n"
        "7. Calloway Braddock Structural Engineers, LLC — Structural Drawings S-101 (Foundation Plan Rev.4, dated "
        "09/12/2025) and S-201 (Foundation Sections & Details Rev.4).\n"
        "8. Correspondence & Program Records: Rachel Marlbeck Verification Directive (dated July 6, 2026); Steven "
        "Kendrow Pour Readiness Notification for Level-3 (dated July 14, 2026); Progress Meeting Minutes No. 26 (issued "
        "July 10, 2026).\n"
        "9. Geotechnical Index Test Data — Geotech_Index_Test_Data.xlsx."
    )

    # Section 3: BASIS OF REVIEW
    doc.paragraphs[14].text = (
        "The technical review was conducted in accordance with the following governing criteria, standards, and "
        "contractual requirements:\n"
        "1. Package A Verification Register Item 051 and Owner's Basis of Design Memorandum (Rev.1, dated June 12, "
        "2025), establishing maximum allowable total settlement of 1.0 inch and maximum differential settlement of 0.5 "
        "inch, with maximum angular distortion not exceeding 1/500 (AISC Design Guide 3; Bjerrum limits).\n"
        "2. Kelbrook GIR Rev.2 Section 9.1, which mandates that the Structural Engineer of Record (EOR) explicitly compute "
        "primary consolidation settlement of the Stratum 2 CL clay layer under the stress increase Δσ at mid-depth "
        "caused by each governing footing, using parameters from Table 5-1 (Cc = 0.28, e0 = 0.92, σ'p = 1,900 psf, "
        "σ'0 = 1,850 psf, H = 18 ft), reconcile the computed settlement against structural tolerances, and evaluate "
        "alternative foundation types (mat or deep foundations) if settlement exceeds allowable tolerances.\n"
        "3. ASTM D2435 — Standard Test Methods for One-Dimensional Consolidation Properties of Soils Using "
        "Incremental Loading."
    )

    # Section 4: FINDINGS
    doc.paragraphs[17].text = (
        "The findings of the verification review, including detailed working and engineering cross-checks, are "
        "set out below:\n\n"
        "1. Subsurface Profile and Stratigraphy (Kelbrook GIR Rev.2 §4.3, Table 5-1; Vantree Report VMT-2025-0109-CON): "
        "The subsurface profile beneath Block C consists of Stratum 1 SP-SM sand from existing grade (El. 750.0 ft) "
        "down to El. 738.0 ft (total thickness 12 ft, total unit weight γ = 118 pcf), underlain by Stratum 2 CL "
        "(low-plasticity clay) aquitard from El. 738.0 to El. 720.0 ft (thickness H = 18 ft = 216 in, total unit weight "
        "γ = 120 pcf), resting on Stratum 3 SW-GW sand and gravel aquifer. The long-term water table is at El. 742.0 ft. "
        "Block C spread footings are founded at design underside elevation El. 740.5 ft (resting in Stratum 1 sand, "
        "approximately 2.5 ft above the top of the Stratum 2 clay layer). Laboratory consolidation testing (Vantree "
        "Report VMT-2025-0109-CON, Samples B-06 U3 and B-08 U2) established the initial void ratio e0 = 0.92, "
        "compression index Cc = 0.28, recompression index Cr = 0.045, in-situ effective overburden pressure at mid-layer "
        "(El. 729.0 ft) σ'0 = 1,850 psf, and Casagrande preconsolidation pressure σ'p = 1,900 psf. The overconsolidation "
        "ratio OCR = σ'p / σ'0 = 1.03 indicates that the clay is essentially normally-consolidated, meaning any net stress "
        "increase applied at the top of the clay will induce virgin compression (Cc) rather than recompression (Cr).\n\n"
        "2. Immediate Elastic Settlement Analysis (Calculation CB-GEO-007 Sheet 3): Calculation CB-GEO-007 evaluated "
        "immediate elastic settlement using Schmertmann's strain-influence factor method to a depth of 2B beneath each "
        "footing base. For governing interior column F-C6 (10.5 ft × 10.5 ft footing, service D+L load 432 kips, net "
        "bearing pressure q_net = 3,730 psf), the computed immediate elastic settlement is Si = 0.90 inch. Across all "
        "Block C footings, immediate settlement ranges from 0.70 in (F-C12) to 0.90 in (F-C6). Maximum differential "
        "settlement between adjacent footings is 0.08 in (F-C6 to F-C7), and along the longest diagonal span "
        "(F-C6 to F-C12, 35.8 ft) is 0.20 in. The resulting maximum angular distortion is 1 / 2,150. These immediate "
        "elastic values comply individually with the project structural criteria (1.0 in total, 0.5 in differential, "
        "1/500 distortion).\n\n"
        "3. Omission and Independent Recomputation of Primary Consolidation Settlement (Calculation CB-GEO-007 Sheet 4; "
        "Kelbrook GIR Rev.2 §9.1): Calculation CB-GEO-007 Sheet 4 explicitly omitted primary consolidation settlement, "
        "stating: 'Not computed. Serviceability taken from immediate settlement result on Sheet 3.' This omission "
        "directly violates Kelbrook GIR Rev.2 Section 9.1, which mandates explicit computation of clay consolidation "
        "settlement. Independent recomputation of primary consolidation settlement (Sc) using Terzaghi's 1D consolidation "
        "formula with Vantree parameters (H = 18 ft = 216 in, e0 = 0.92, Cc = 0.28, Cr = 0.045, σ'0 = 1,850 psf, "
        "σ'p = 1,900 psf, and stress increase Δσ = 900 psf at mid-layer El. 729.0 ft under service loads):\n"
        "   Sc = [ (Cr * H) / (1 + e0) ] * log10(σ'p / σ'0) + [ (Cc * H) / (1 + e0) ] * log10( (σ'0 + Δσ) / σ'p )\n"
        "   Sc = [ (0.045 * 216) / 1.92 ] * log10(1900 / 1850) + [ (0.28 * 216) / 1.92 ] * log10(2750 / 1900)\n"
        "   Sc = 0.0586 + 5.0582 = 5.12 inches.\n"
        "When combined with immediate elastic settlement (Si = 0.90 in), the total estimated settlement reaches "
        "S_total = 0.90 + 5.12 = 6.02 inches. Primary consolidation alone (5.12 in) exceeds the total settlement "
        "tolerance of 1.0 inch by over 400% (utilization ratio 512%), and total settlement exceeds tolerance by over 500%.\n\n"
        "4. Correlation with Field Settlement Monitoring Records (Rowan Bay Survey Crew 3, Workbook SM-BLKC-2026-Rev14.xlsx): "
        "Field settlement monitoring of Block C columns (MP-1 through MP-12) establishes that cumulative settlement "
        "at monitoring point MP-7 (interior footing F-C7, heaviest tributary load) reached 0.61 inch as of June 26, 2026 "
        "(Round 15). Furthermore, the round-to-round settlement rate is non-decreasing and accelerating — the incremental "
        "settlement in the 14-day interval from 06/12/2026 to 06/26/2026 was 0.07 inch (rate 0.005 in/day), compared to "
        "0.03 inch per interval in early readings. This observed field behavior provides empirical confirmation of "
        "active, ongoing primary consolidation within the underlying CL clay layer, invalidating the structural "
        "calculation's assumption of negligible long-term settlement."
    )

    # Section 5: CONCLUSION AND RECOMMENDATION
    doc.paragraphs[20].text = (
        "1. Determination: NOT VERIFIED. Block C spread-footing foundations fail to satisfy project serviceability "
        "settlement criteria when long-term primary consolidation of the underlying compressible CL clay is properly "
        "computed.\n\n"
        "2. Register Disposition: Not Verified — Action Required by Structural Engineer of Record. Item 051 on the "
        "Package A Verification Register remains OPEN and cannot be closed in its current state. Furthermore, because "
        "Package A verification items must be fully cleared before permanent work proceeds (per Owner Verification Directive "
        "dated July 06, 2026), the Level-3 concrete placement contractual hold-point scheduled for July 22, 2026, cannot "
        "be released.\n\n"
        "3. Required Action and Responsible Party: Calloway Braddock Structural Engineers, LLC (Structural Engineer "
        "of Record, Gregory Nash, PE) must produce a revised foundation design package for Block C. Per Kelbrook GIR "
        "Rev.2 Section 9.1 recommendations, the EOR must replace or modify the spread-footing design — converting the "
        "Block C foundations either to a reinforced-concrete mat foundation or to a deep foundation system (driven steel "
        "pipe piles bearing in Stratum 3 sand and gravel) — accompanied by a complete, reconciled settlement analysis. "
        "The revised design package must be submitted to Thelbridge for review and verification prior to hold-point "
        "release."
    )

    # Sign-off metadata
    doc.paragraphs[23].text = "Rahul Nimkar"
    doc.paragraphs[24].text = "Geotechnical Reviewer"
    doc.paragraphs[25].text = "Thelbridge Project Management Services - Owner's Representative"
    doc.paragraphs[26].text = "July 20, 2026"

    doc.save('/filesystem/Thelbridge_Verification_Memo_Item051_BlockC.docx')
    print("Verification memorandum generated successfully at /filesystem/Thelbridge_Verification_Memo_Item051_BlockC.docx")

if __name__ == '__main__':
    generate_memo()
