
# Import existing calculation functions
from metallvarde import berakna_metallvarde
from samlarvarde import berakna_samlarvarde


# Compare the metal value and collectible value
def jamfor_myntvarde(coins, silverpris_per_gram):

    # Calculate metal value
    metall = berakna_metallvarde(coins, silverpris_per_gram)

    # Calculate collectible value
    samlar = berakna_samlarvarde(coins, silverpris_per_gram)

    # Calculate the age premium
    alderstillagg = samlar - metall

    # Return all values in SEK
    return {
        "metallvarde": metall,
        "samlarvarde": samlar,
        "alderspaslag": alderstillagg
    }