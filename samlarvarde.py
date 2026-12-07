# Import date to get the current year
from datetime import date

# Import the coin tables for both coin systems
from silverdata import SILVER_1525, SILVER_1790

# Import the function that calculates the metal value
from metallvarde import berakna_metallvarde


# Calculate the collectible value of the coins
def berakna_samlarvarde(coins, silverpris_per_gram):

    # Calculate the total metal value of the selected coins
    metallvarde = berakna_metallvarde(coins, silverpris_per_gram)

    # Get the current year
    aktuellt_ar = date.today().year

    # Initialize the total age bonus
    alderstillagg = 0

    # Go through each selected coin denomination
    for valor in coins:

        # Convert the coin name to lowercase and remove extra spaces
        namn = valor.strip().lower()

        # Get the number of selected coins
        antal = coins[valor]

        # Calculate the age based on the coin system
        if namn in SILVER_1525:
            alder = aktuellt_ar - 1525
        elif namn in SILVER_1790:
            alder = aktuellt_ar - 1790
        else:
            # Raise an error if the coin denomination is unknown
            raise ValueError("Okänd myntvalör")

        # Add 10 SEK per year for each selected coin
        alderstillagg += alder * 10 * antal

    # Add the age bonus to the metal value
    samlarvarde = metallvarde + alderstillagg

    # Return the total collectible value
    return samlarvarde

#Tests
# Run tests when the file is executed directly
if __name__ == "__main__":

    # Test one riksdaler from the 1790 coin system
    resultat = berakna_samlarvarde(
        {"daler/riksdaler_1790": 1}, 16.86
    )
    print(resultat)

    # Test one riksdaler from the 1525 coin system
    resultat = berakna_samlarvarde(
        {"daler/riksdaler_1525": 1}, 16.86
    )
    print(resultat)

    # Test multiple coins from both coin systems
    resultat = berakna_samlarvarde(
        {"mark": 2, "skilling": 24}, 16.86
    )
    print(resultat)

    # Test that negative coin quantities raise an error
    try:
        resultat = berakna_samlarvarde({"mark": -2}, 16.86)
        print(resultat)
    except ValueError as fel:
        print(f"Fel: {fel}")

    # Test that unknown coin denominations raise an error
    try:
        resultat = berakna_samlarvarde({"okant_mynt": 1}, 16.86)
        print(resultat)
    except ValueError as fel:
        print(f"Fel: {fel}")
