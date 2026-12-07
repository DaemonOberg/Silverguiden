# Import decimal rounding tools
from decimal import ROUND_HALF_UP, Decimal

# Import the total silver weight calculation function
from silvervikt import berakna_total_silvervikt

# Import input validation functions
from validering import validera_mynt, validera_silverpris


# Calculate the metal value in SEK
def berakna_metallvarde(coins, silverpris_per_gram):

    # Validate the input before calculating
    validera_mynt(coins)
    silverpris_per_gram = validera_silverpris(silverpris_per_gram)

    # Calculate the total silver weight in grams
    total_silver = berakna_total_silvervikt(coins)

    # Calculate the metal value in SEK
    metallvarde = total_silver * silverpris_per_gram
    
    # Round the result to two decimal places
    metallvarde = Decimal(str(metallvarde)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    return metallvarde

# Run metal value tests when executing this file directly
if __name__ == "__main__":

    # Test one riksdaler (expected: 418.63 SEK)
    print(berakna_metallvarde({"daler/riksdaler_1790": 1}, 16.86))

    # Test one öre (expected: 13.08 SEK)
    print(berakna_metallvarde({"öre_1790": 1}, 16.86))

    # Test one skilling (expected: 8.72 SEK)
    print(berakna_metallvarde({"skilling": 1}, 16.86))

    # Test multiple coins from both coin systems (expected: 418.63 SEK)
    print(berakna_metallvarde({"mark": 2, "skilling": 24}, 16.86))

    # Test with a different silver price (expected: 496.60 SEK)
    print(berakna_metallvarde({"daler/riksdaler_1790": 1}, 20.00))