items = [
    ('2.04', '36-inch RCP, Class III', 870, 'LF', 172.00),
    ('2.06', '48-inch RCP, Class III', 687, 'LF', 258.00),
    ('2.08', '60-inch RCP, Class III', 1334, 'LF', 372.00),
    ('2.30', 'Catch basin, Type A', 12, 'EA', 4850.00),
    ('2.34', 'Drop inlet, area drain', 2, 'EA', 3900.00),
    ('2.35', 'Storm drain manhole, 48-in', 14, 'EA', 6400.00),
    ('2.39', 'Junction structure', 60, 'CY', 1150.00),
    ('2.40', 'Headwall', 2, 'EA', 5400.00),
    ('2.42', 'Riprap, D50=12"', 500, 'SY', 86.00),
    ('2.44', 'Detention basin excavation', 10000, 'CY', 9.75),
    ('2.45', 'Detention basin outlet structure', 1, 'LS', 28000.00),
    ('2.46', 'Detention basin fencing', 1400, 'LF', 34.00),
    ('2.99', 'Field connections', 1, 'LS', 2300.00)
]

subtotal = 0
for item, desc, qty, unit, price in items:
    ext = qty * price
    subtotal += ext
    print(f"{item}: {qty} {unit} @ ${price:,.2f} = ${ext:,.2f}")

print(f"Section 2 Subtotal: ${subtotal:,.2f}")
