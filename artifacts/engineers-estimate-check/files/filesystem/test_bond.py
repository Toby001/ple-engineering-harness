sections = {
    "Section 1 — Earthwork": 504191.75,
    "Section 2 — Storm Drain and Detention": 1276934.00,
    "Section 3 — Streets and Paving": 1037800.00,
    "Section 4 — Wet Utilities": 1031100.00,
    "Section 5 — Dry Utilities": 517200.00,
    "Section 6 — Landscape and Irrigation": 389340.00,
    "Section 7 — Monumentation and Survey": 40000.00,
    "Section 8 — Traffic Control and Signage": 60000.00
}

construction_subtotal = sum(sections.values())
print(f"Construction Subtotal (Sections 1–8): ${construction_subtotal:,.2f}")

sec9_mobilization = 350000.00
sec9_contingency = 150000.00
sec9_subtotal = sec9_mobilization + sec9_contingency
print(f"Section 9 Allowances Subtotal: ${sec9_subtotal:,.2f}")

grand_total_unrounded = construction_subtotal + sec9_subtotal
print(f"Grand Total (Unrounded): ${grand_total_unrounded:,.2f}")

import math
bond_figure = math.ceil(grand_total_unrounded / 1000.0) * 1000
print(f"Revised Rounded Bond Figure: ${bond_figure:,.2f}")
