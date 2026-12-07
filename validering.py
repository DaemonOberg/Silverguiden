import math

# Import the silver tables to know which denominations are valid
from silverdata import SILVER_1525, SILVER_1790

# Combine the valid denominations from both coin systems
GILTIGA_MYNT = {**SILVER_1525, **SILVER_1790}


# Validate the silver price per gram and return it as a float
def validera_silverpris(silverpris_per_gram):

    # Checks for a missing value
    if silverpris_per_gram is None:
        raise ValueError("Silverpris saknas")

    # Checks for an empty text value
    if isinstance(silverpris_per_gram, str):
        silverpris_per_gram = silverpris_per_gram.strip().replace(",", ".")
        if silverpris_per_gram == "":
            raise ValueError("Silverpris saknas")

    # Reject booleans 
    if isinstance(silverpris_per_gram, bool):
        raise ValueError("Silverpriset måste vara ett tal")

    # Checks that the value can be converted to a number
    try:
        pris = float(silverpris_per_gram)
    except (TypeError, ValueError):
        raise ValueError("Silverpriset måste vara ett tal")

    # Reject NaN and infinity
    if math.isnan(pris) or math.isinf(pris):
        raise ValueError("Silverpriset måste vara ett ändligt tal")

    # Rejects negative prices
    if pris < 0:
        raise ValueError("Silverpriset kan inte vara negativt")

    return pris


# Validate the coin dictionary 
def validera_mynt(coins):

    # Check that the input is a dictionary
    if not isinstance(coins, dict):
        raise ValueError("Mynten måste anges som valörer och antal")

    # Check each denomination and quantity
    for valor, antal in coins.items():

        # Normalize the coin name
        namn = str(valor).strip().lower()

        # Checks that the denomination exists in one of the coin systems
        if namn not in GILTIGA_MYNT:
            raise ValueError(f"Okänd myntvalör: {valor}")

        # Check for a missing quantity
        if antal is None:
            raise ValueError("Antal saknas")

        # Checks that the quantity is a whole number 
        if isinstance(antal, bool) or not isinstance(antal, int):
            raise ValueError("Antal måste vara ett heltal")

        # Checks that the quantity is not negative
        if antal < 0:
            raise ValueError("Antal kan inte vara negativt")


# Run validation tests when executing this file directly
if __name__ == "__main__":

    tests = [
        ("Negative price", lambda: validera_silverpris(-5)),
        ("Text instead of number", lambda: validera_silverpris("abc")),
        ("Missing price (None)", lambda: validera_silverpris(None)),
        ("Missing price (empty)", lambda: validera_silverpris("")),
        ("NaN price", lambda: validera_silverpris("nan")),
        ("Unknown coin", lambda: validera_mynt({"okant_mynt": 1})),
        ("Text quantity", lambda: validera_mynt({"mark": "två"})),
        ("Negative quantity", lambda: validera_mynt({"mark": -1})),
        ("Missing quantity", lambda: validera_mynt({"mark": None})),
    ]

    # Each of these should print an error message
    for namn, test in tests:
        try:
            test()
            print(f"{namn}: NO ERROR (this is wrong)")
        except ValueError as fel:
            print(f"{namn}: Fel: {fel}")

    # Valid input should pass
    print(validera_silverpris("16,86"))
    validera_mynt({"mark": 2, "skilling": 24})
    print("Valid coins OK")