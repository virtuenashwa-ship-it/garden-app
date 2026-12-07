# Hardcoded values for the season and plant type
season = "summer"  # TODO: Replace with input() to allow user interaction.
plant_type = "flower"  # TODO: Replace with input() to allow user interaction.


def get_season_advice(current_season):
    """Return gardening advice for a given season."""
    if current_season == "summer":
        return "Water your plants regularly and provide some shade.\n"
    elif current_season == "winter":
        return "Protect your plants from frost with covers.\n"
    else:
        return "No advice for this season.\n"


def get_plant_advice(current_plant_type):
    """Return gardening advice for a given plant type."""
    if current_plant_type == "flower":
        return "Use fertiliser to encourage blooms."
    elif current_plant_type == "vegetable":
        return "Keep an eye out for pests!"
    else:
        return "No advice for this type of plant."


def build_advice(current_season, current_plant_type):
    """Combine season and plant type advice into one message."""
    return get_season_advice(current_season) + get_plant_advice(current_plant_type)


# Build and print the generated advice
advice = build_advice(season, plant_type)
print(advice)

# TODO: Examples of possible features to add:
# - Add detailed comments explaining each block of code.
# - Refactor the code into functions for better readability and modularity.
# - Store advice in a dictionary for multiple plants and seasons.
# - Recommend plants based on the entered season.