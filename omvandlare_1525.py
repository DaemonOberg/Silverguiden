# Import the coin conversion table
from Valorer import VALORER_1525


# Convert multiple coin quantities from a dictionary into penningar
def omvandla_1525_till_penningar(coins, tabell=VALORER_1525):

    # Initialize the total amount
    total = 0

    # Iterate through each coin denomination and quantity
    for valor, antal in coins.items():

        # Normalize the coin name
        valor = valor.strip().lower()

        # Validate the coin denomination
        if valor not in tabell:
            continue  # Skip invalid coin denominations because of different tables like 1525 and 1790

        # Convert the coin quantity into penningar and add it to the total
        total += antal * tabell[valor]

    # Return the total amount in penningar
    return total


# Convert an amount in penningar into the selected coin denomination
def omvandla_1525_fran_penningar(selected_coin, total_penning, tabell=VALORER_1525):

    # Normalize the coin name
    selected_coin = selected_coin.strip().lower()

    # Check if the coin exists in the conversion table
    if selected_coin not in tabell:
        raise ValueError("Ogiltig valör")

    # Convert from penningar and preserve decimal values
    return total_penning / tabell[selected_coin]


# Run conversion tests when executing this file directly
if __name__ == "__main__":

    # Test conversion to penningar
    print(omvandla_1525_till_penningar({"Mark": 2}))

    # Test conversion from penningar
    print(omvandla_1525_fran_penningar("Mark", 768))
    print(omvandla_1525_fran_penningar("Daler/Riksdaler_1525", 768))
    print(omvandla_1525_fran_penningar("Öre_1525", 768))

    # Test conversion with a fractional result
    print(omvandla_1525_fran_penningar("Mark", 96))

    # Test the remaining coin denominations
    print(omvandla_1525_fran_penningar("Penning", 768))
    print(omvandla_1525_fran_penningar("Fyrk", 768))
    print(omvandla_1525_fran_penningar("Örtug", 768))
    print(omvandla_1525_fran_penningar("Ferding", 768))