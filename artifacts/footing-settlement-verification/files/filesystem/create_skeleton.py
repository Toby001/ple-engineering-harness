import docx

doc = docx.Document('/filesystem/Thelbridge_Verification_Memo_TEMPLATE_v1.docx')
doc.paragraphs[3].text = "To: Adrian Vance, Project Engineer, Thelbridge Project Management Services (cc: Rachel Marlbeck, University Program Director, Thornbury State University)"
doc.paragraphs[4].text = "From: Rahul Nimkar, Geotechnical Reviewer, Thelbridge Project Management Services"
doc.paragraphs[5].text = "Date: July 20, 2026"
doc.paragraphs[6].text = "Subject: Verification Memorandum — Package A Verification Register Item 051: Block C Spread Footing Settlement and Long-Term Clay Consolidation"

doc.paragraphs[8].text = "Initial skeleton draft for Item 051."
doc.paragraphs[11].text = "Initial skeleton draft."
doc.paragraphs[14].text = "Initial skeleton draft."
doc.paragraphs[17].text = "Initial skeleton draft."
doc.paragraphs[20].text = "Initial skeleton draft."

doc.paragraphs[23].text = "Rahul Nimkar"
doc.paragraphs[24].text = "Geotechnical Reviewer"
doc.paragraphs[25].text = "Thelbridge Project Management Services - Owner's Representative"
doc.paragraphs[26].text = "July 20, 2026"

doc.save('/filesystem/Thelbridge_Verification_Memo_Item051_BlockC.docx')
print("Initial skeleton created successfully.")
