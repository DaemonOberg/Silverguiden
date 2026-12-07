
from silverdata import SILVER_1525, SILVER_1790

# Combine the silver content tables from both coin systems
SILVER_ALLA = {**SILVER_1525, **SILVER_1790}


# Calculate the silver weight in grams for a given coin
def berakna_silvervikt(valor, antal=1):

    # Get the silver content for the selected coin
    silver_per_mynt = SILVER_ALLA[valor]

    # Calculate the total silver weight
    silver_totalt = silver_per_mynt * antal

    return silver_totalt


# Calculate the total amount of pure silver in grams for multiple coins
def berakna_total_silvervikt(coins):

    # Initialize the total silver weight
    total_silver = 0.0

    # Go through each coin denomination
    for valor in coins:

        # Normalize the coin name
        namn = valor.strip().lower()

        # Get the quantity of the selected coin
        antal = coins[valor]

        # Check that the amount is not negative
        if antal < 0:
            raise ValueError("Antal kan inte vara negativt")

        # Check if the coin exists and has a quantity above zero
        if namn in SILVER_ALLA and antal > 0:

            # Calculate the silver weight and add it to the total
            silver = berakna_silvervikt(namn, antal)
            total_silver += silver

    # Return the total silver weight rounded to three decimals
    return round(total_silver, 3)


# Run silver weight tests when executing this file directly
if __name__ == "__main__":

    # Test a single coin (expected: 24.83)
    print(berakna_total_silvervikt({"daler/riksdaler_1525": 1}))

    # Test multiple coins of the same denomination (expected: 24.83)
    print(berakna_total_silvervikt({"mark": 4}))

    # Test combining 1525 and 1790 coins (expected: 49.66)
    print(berakna_total_silvervikt({"mark": 4, "skilling": 48}))

    # Test an empty input (expected: 0.0)
    print(berakna_total_silvervikt({}))

