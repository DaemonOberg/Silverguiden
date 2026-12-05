# Import the conversion table for the 1790 coin system
from Valorer import VALORER_1790


# Convert a coin quantity into penningar
def omvandla_1790_till_penningar(valor, antal, tabell=VALORER_1790):

    # Normalize the coin name
    valor = valor.strip().lower()

    # Check that the amount is not negative
    if antal < 0:
        raise ValueError("Antal kan inte vara negativt")

    # Check if the coin exists in the conversion table
    if valor in tabell:

        # Convert the coin quantity into penningar
        return antal * tabell[valor]
    else:
        raise ValueError("Ogiltig valör")


# Convert an amount in penningar into the selected coin denomination
def omvandla_1790_fran_penningar(valor, antal, tabell=VALORER_1790):

    # Normalize the coin name
    valor = valor.strip().lower()

    # Check that the amount is not negative
    if antal < 0:
        raise ValueError("Antal kan inte vara negativt")

    # Check if the coin exists in the conversion table
    if valor in tabell:

        # Convert from penningar and preserve decimal values
        return antal / tabell[valor]
    else:
        raise ValueError("Ogiltig valör")


# Run conversion tests when executing this file directly
if __name__ == "__main__":

    # Test conversion to penningar
    print(omvandla_1790_till_penningar("skilling", 24))
    print(omvandla_1790_till_penningar("öre", 16))
    print(omvandla_1790_till_penningar("daler/riksdaler", 1))

    # Test conversion from penningar
    print(omvandla_1790_fran_penningar("skilling", 384))
    print(omvandla_1790_fran_penningar("öre", 384))
    print(omvandla_1790_fran_penningar("daler/riksdaler", 768))

    # Test conversion with a fractional result
    print(omvandla_1790_fran_penningar("skilling", 24))