# ==============================================================================
# Configuration / Input Variables
# ==============================================================================
# Hardcoded values representing the user's current season and plant category.
season = "summer"  # TODO: Replace with input() to allow user interaction.
plant_type = "flower"  # TODO: Replace with input() to allow user interaction.


# ==============================================================================
# Helper Functions
# ==============================================================================
def get_season_advice(current_season):
    """Return gardening care instructions tailored to the given season."""
    # Check the season and return the matching care recommendation
    if current_season == "summer":
        return "Water your plants regularly and provide some shade.\n"
    elif current_season == "winter":
        return "Protect your plants from frost with covers.\n"
    else:
        # Fallback message for unrecognized seasons (e.g., spring or autumn)
        return "No advice for this season.\n"


def get_plant_advice(current_plant_type):
    """Return gardening care instructions tailored to the given plant type."""
    # Check the plant category and return the matching care recommendation
    if current_plant_type == "flower":
        return "Use fertiliser to encourage blooms."
    elif current_plant_type == "vegetable":
        return "Keep an eye out for pests!"
    else:
        # Fallback message for unrecognized plant categories
        return "No advice for this type of plant."


def build_advice(current_season, current_plant_type):
    """Combine season and plant type advice into a single formatted string."""
    # Concatenate season advice (with trailing newline) and plant advice
    return get_season_advice(current_season) + get_plant_advice(current_plant_type)


# ==============================================================================
# Main Execution
# ==============================================================================
# Generate the combined gardening advice using the configured variables
advice = build_advice(season, plant_type)

# Display the final advice message in the console
print(advice)

# ==============================================================================
# Future Enhancements
# ==============================================================================
# TODO: Examples of possible features to add:
# - Store advice in a dictionary for multiple plants and seasons.
# - Recommend plants based on the entered season.