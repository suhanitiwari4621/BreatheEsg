from dateutil import parser

EMISSION_FACTORS = {
    'diesel': 2.68,
    'petrol': 2.31,
    'electricity': 0.82,
    'flight_economy': 0.115,
    'flight_business': 0.18,
}

def normalize_quantity(quantity, unit):
    unit = unit.upper()

    if unit == 'GAL':
        return quantity * 3.78541, 'L'

    if unit == 'MWH':
        return quantity * 1000, 'KWH'

    return quantity, unit

def calculate_emissions(activity_type, quantity):
    factor = EMISSION_FACTORS.get(activity_type.lower(), 0)
    return quantity * factor

def normalize_date(date_string):
    return parser.parse(date_string).date()