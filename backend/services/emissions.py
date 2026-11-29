from backend.services.factors import get_factor
def calculate_electricity_emissions(
    monthly_kwh,
    months=12,
    household_members=1
):
    """
    Calculate an individual's allocated grid electricity CO2.

    Equal household sharing is an explicit assumption.
    """

    if monthly_kwh < 0:
        raise ValueError("Electricity consumption cannot be negative.")

    if not 1 <= months <= 12:
        raise ValueError("Months must be between 1 and 12.")

    if household_members < 1:
        raise ValueError("Household members must be at least 1.")

    factor = get_factor("electricity_india")

    annual_household_kwh = monthly_kwh * months

    individual_kwh = (
        annual_household_kwh / household_members
    )

    emissions_kg = individual_kwh * factor["value"]

    return {
        "category": "Electricity",
        "annual_kwh_allocated": round(individual_kwh, 2),
        "emissions_kg_co2": round(emissions_kg, 2),
        "factor": factor["value"],
        "factor_unit": factor["unit"],
        "reporting_year": factor["reporting_year"],
        "household_sharing_assumption": (
            "Equal sharing among household members"
        )
    }


def calculate_transport_emissions(
    car_km=0,
    scooter_km=0,
    bus_km=0,
    metro_km=0,
    months=12
):
    """
    Calculate annual transport emissions.

    Distances are monthly passenger-kilometres.
    Factors are expressed in kg CO2e/passenger-km.
    """

    distances = {
        "car_india": car_km,
        "scooter_india": scooter_km,
        "bus_india": bus_km,
        "metro_india": metro_km
    }

    if not isinstance(months, int) or not 1 <= months <= 12:
        raise ValueError("Months must be an integer between 1 and 12.")

    results = []
    total_emissions = 0

    for factor_name, monthly_distance in distances.items():

        if (
            isinstance(monthly_distance, bool)
            or not isinstance(monthly_distance, (int, float))
            or monthly_distance < 0
        ):
            raise ValueError(
                f"Distance must be a non-negative number: {factor_name}"
            )

        factor = get_factor(factor_name)

        annual_distance = monthly_distance * months

        emissions = annual_distance * factor["value"]

        total_emissions += emissions

        results.append({
            "transport_mode": factor["category"],
            "annual_distance_passenger_km": round(annual_distance, 2),
            "emissions_kg_co2e": round(emissions, 2),
            "emission_factor": factor["value"],
            "factor_unit": factor["unit"],
            "source": factor["source"]
        })

    return {
        "category": "Transport",
        "annual_emissions_kg_co2e": round(total_emissions, 2),
        "months_calculated": months,
        "breakdown": results
    }

def calculate_food_emissions(
    rice_kg=0,
    mutton_kg=0,
    milk_kg=0,
    months=12
):
    """
    Calculate estimated annual food production emissions.

    Inputs are monthly food quantities in kg.
    Factors are expressed in kg CO2e per kg of food.
    """

    food_quantities = {
        "rice_india": rice_kg,
        "mutton_india": mutton_kg,
        "milk_india": milk_kg
    }

    if isinstance(months, bool) or not isinstance(months, int) or not 1 <= months <= 12:
        raise ValueError("Months must be an integer between 1 and 12.")

    total_emissions = 0
    results = []

    for factor_name, monthly_quantity in food_quantities.items():

        if (
            isinstance(monthly_quantity, bool)
            or not isinstance(monthly_quantity, (int, float))
            or monthly_quantity < 0
        ):
            raise ValueError(
                f"Food quantity must be a non-negative number: {factor_name}"
            )

        factor = get_factor(factor_name)

        annual_quantity = monthly_quantity * months

        emissions = annual_quantity * factor["value"]

        total_emissions += emissions

        results.append({
            "food_item": factor["category"],
            "annual_quantity_kg": round(annual_quantity, 2),
            "emissions_kg_co2e": round(emissions, 2),
            "emission_factor": factor["value"],
            "factor_unit": factor["unit"],
            "source": factor["source"]
        })

    return {
        "category": "Food",
        "annual_emissions_kg_co2e": round(total_emissions, 2),
        "months_calculated": months,
        "breakdown": results
    }



def calculate_total_emissions(
    monthly_kwh=0,
    car_km=0,
    scooter_km=0,
    bus_km=0,
    metro_km=0,
    rice_kg=0,
    mutton_kg=0,
    milk_kg=0,
    household_members=1
):
    """Combine electricity, transport and food estimates."""

    electricity = calculate_electricity_emissions(
        monthly_kwh=monthly_kwh,
        months=12,
        household_members=household_members
    )

    transport = calculate_transport_emissions(
        car_km=car_km,
        scooter_km=scooter_km,
        bus_km=bus_km,
        metro_km=metro_km
    )

    food = calculate_food_emissions(
        rice_kg=rice_kg,
        mutton_kg=mutton_kg,
        milk_kg=milk_kg
    )

    electricity_kg = electricity["emissions_kg_co2"]
    transport_kg = transport["annual_emissions_kg_co2e"]
    food_kg = food["annual_emissions_kg_co2e"]

    return {
        "category": "Annual Footprint Summary",
        "electricity_kg_co2": electricity_kg,
        "transport_kg_co2e": transport_kg,
        "food_kg_co2e": food_kg,
        "combined_indicator_kg": round(
            electricity_kg + transport_kg + food_kg, 2
        ),
        "unit_warning": (
            "Combined indicator mixes CO2 and CO2e. "
            "It is not a fully harmonized CO2e total."
        )
    }
