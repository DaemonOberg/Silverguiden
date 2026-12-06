

# --- Temp version to be replaced by #19
from silverdata import SILVER_1525, SILVER_1790

SILVER_ALLA = {**SILVER_1525, **SILVER_1790}


def berakna_silvervikt(valor, antal=1):
    # Returns the silver weight in grams for a given quantity
    return SILVER_ALLA[valor] * antal


# Calculate the total amount of pure silver in grams for multiple coins
def berakna_total_silvervikt(coins):

    # Initialize the total
    total = 0.0

    # Loops through each coin denomination and quantity
    for valor, antal in coins.items():

        # Normalize the coin name
        valor = valor.strip().lower()

        # Checks so the amount is not negative
        if antal < 0:
            raise ValueError("Antal kan inte vara negativt")

        # Skips denominations with no coins or that do not exist
        if antal == 0 or valor not in SILVER_ALLA:
            continue

        # Reuses silver weight function and adds it to the total
        total += berakna_silvervikt(valor, antal)

    # Return the total silver weight in grams
    return round(total, 2)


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