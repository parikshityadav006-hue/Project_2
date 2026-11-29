
"""
CarbonSense emission factor library.

All factors must include their source, unit, year and boundary.
Unverified factors must not be used in calculations.
"""

EMISSION_FACTORS = {
    "electricity_india": {
        "value": 0.675,
        "unit": "kg CO2/kWh",
        "gas": "CO2",
        "category": "purchased_grid_electricity",
        "country": "India",
        "reporting_year": "FY 2025-26",
        "source": (
            "Central Electricity Authority, "
            "CO2 Baseline Database for the Indian Power Sector, "
            "Version 22.0"
        ),
        "source_url": "https://www.cea.nic.in/",
        "boundary": (
            "Location-based national grid generation average; "
            "direct electricity-generation CO2"
        ),
        "status": "verified_reference",
        "notes": (
            "Latest reference factor currently adopted by this project."
        )
    },

    "car_india": {
        "value": 0.162,
        "unit": "kg CO2e/passenger-km",
        "gas": "CO2e",
        "category": "private_petrol_car",
        "country": "India",
        "reporting_year": "2023 study",
        "source": "OECD, Life-Cycle Assessment of Passenger Transport: An Indian Case Study",
        "source_url": "https://www.oecd.org/content/dam/oecd/en/publications/reports/2023/08/life-cycle-assessment-of-passenger-transport_9e2ebe5e/2d11e416-en.pdf",
        "boundary": "Life-cycle emissions",
        "status": "research_reference"
    },

    "scooter_india": {
        "value": 0.074,
        "unit": "kg CO2e/passenger-km",
        "gas": "CO2e",
        "category": "private_petrol_scooter",
        "country": "India",
        "reporting_year": "2023 study",
        "source": "OECD, Life-Cycle Assessment of Passenger Transport: An Indian Case Study",
        "source_url": "https://www.oecd.org/content/dam/oecd/en/publications/reports/2023/08/life-cycle-assessment-of-passenger-transport_9e2ebe5e/2d11e416-en.pdf",
        "boundary": "Life-cycle emissions",
        "status": "research_reference"
    },

    "bus_india": {
        "value": 0.028,
        "unit": "kg CO2e/passenger-km",
        "gas": "CO2e",
        "category": "urban_non_ac_bus",
        "country": "India",
        "reporting_year": "2023 study",
        "source": "OECD, Life-Cycle Assessment of Passenger Transport: An Indian Case Study",
        "source_url": "https://www.oecd.org/content/dam/oecd/en/publications/reports/2023/08/life-cycle-assessment-of-passenger-transport_9e2ebe5e/2d11e416-en.pdf",
        "boundary": "Life-cycle emissions",
        "status": "research_reference"
    },

    "metro_india": {
        "value": 0.024,
        "unit": "kg CO2e/passenger-km",
        "gas": "CO2e",
        "category": "metro_rail",
        "country": "India",
        "reporting_year": "2023 study",
        "source": "OECD, Life-Cycle Assessment of Passenger Transport: An Indian Case Study",
        "source_url": "https://www.oecd.org/content/dam/oecd/en/publications/reports/2023/08/life-cycle-assessment-of-passenger-transport_9e2ebe5e/2d11e416-en.pdf",
        "boundary": "Life-cycle emissions",
        "status": "research_reference"
    },

    "rice_india": {
        "value": 5.65,
        "unit": "kg CO2e/kg",
        "gas": "CO2e",
        "category": "rice_production",
        "country": "India",
        "reporting_year": "2017 study",
        "source": "Greenhouse gas emissions from agricultural food production to supply Indian diets (2017)",
        "source_url": "https://pubmed.ncbi.nlm.nih.gov/28148994/",
        "boundary": "Agricultural production stage",
        "status": "research_reference"
    },

    "mutton_india": {
        "value": 45.54,
        "unit": "kg CO2e/kg",
        "gas": "CO2e",
        "category": "mutton_production",
        "country": "India",
        "reporting_year": "2017 study",
        "source": "Greenhouse gas emissions from agricultural food production to supply Indian diets (2017)",
        "source_url": "https://pubmed.ncbi.nlm.nih.gov/28148994/",
        "boundary": "Agricultural production stage",
        "status": "research_reference"
    },

    "milk_india": {
        "value": 2.40,
        "unit": "kg CO2e/kg",
        "gas": "CO2e",
        "category": "milk_production",
        "country": "India",
        "reporting_year": "2017 study",
        "source": "Greenhouse gas emissions from agricultural food production to supply Indian diets (2017)",
        "source_url": "https://pubmed.ncbi.nlm.nih.gov/28148994/",
        "boundary": "Agricultural production stage",
        "status": "research_reference"
    },

}


def get_factor(name):
    """Return a factor by its registered name."""

    if name not in EMISSION_FACTORS:
        raise KeyError(f"Emission factor not found: {name}")

    factor = EMISSION_FACTORS[name]

    if factor["status"] not in [
        "verified_reference",
        "research_reference"
    ]:
        raise ValueError(f"Factor is not approved for use: {name}")

    return factor
 