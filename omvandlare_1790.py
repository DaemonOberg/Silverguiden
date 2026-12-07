# Import the conversion table for the 1790 coin system
from Valorer import VALORER_1790


# Convert a coin quantity into penningar
def omvandla_1790_till_penningar(coins, tabell=VALORER_1790):

    # Initialize the total amount
    total = 0

    # Iterate through each coin denomination and quantity
    for valor, antal in coins.items():

        # Normalize the coin name
        valor = valor.strip().lower()

        # Check that the amount is not negative
        if antal < 0:
            raise ValueError("Antal kan inte vara negativt")

        # Check if the coin exists in the conversion table
        if valor not in tabell:
            continue  # Skip invalid coin denominations because of different tables like 1525 and 1790

        # Convert the coin quantity into penningar
        total += antal * tabell[valor]

    return total


# Convert an amount in penningar into the selected coin denomination
def omvandla_1790_fran_penningar(selected_coin, total_penning, tabell=VALORER_1790):

    # Normalize the coin name
    selected_coin = selected_coin.strip().lower()

    # Check that the amount is not negative
    if total_penning < 0:
        raise ValueError("Antal kan inte vara negativt")

    # Check if the coin exists in the conversion table
    if selected_coin not in tabell:
        raise ValueError("Ogiltig valör")

    # Convert from penningar and preserve decimal values
    return total_penning / tabell[selected_coin]


# Run conversion tests when executing this file directly
if __name__ == "__main__":

    # Test conversion to penningar
    print(omvandla_1790_till_penningar({"skilling": 24}))
    print(omvandla_1790_till_penningar({"öre_1790": 16}))
    print(omvandla_1790_till_penningar({"daler/riksdaler_1790": 1}))

    # Test conversion from penningar
    print(omvandla_1790_fran_penningar("skilling", 384))
    print(omvandla_1790_fran_penningar("öre_1790", 384))
    print(omvandla_1790_fran_penningar("daler/riksdaler_1790", 768))

    # Test conversion with a fractional result
    print(omvandla_1790_fran_penningar("skilling", 24))