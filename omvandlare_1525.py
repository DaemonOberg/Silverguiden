from Valorer import VALORER

#behövde ändra denna funktion till att kunna ta in flera valörer samtidigt för omvandling till penning.

def omvandla_till_penningar(coins, tabell=VALORER):

    total = 0

    for valor, antal in coins.items():
        valor = valor.strip().lower()

        if valor not in tabell:
            raise ValueError(f"Ogiltig myntvalör: {valor}")

        total += antal * tabell[valor]
    
    return total



def omvandla_fran_penningar(valor, antal, tabell=VALORER):
    valor = valor.strip().lower()
    if valor in tabell:
        return antal / tabell[valor]
    else:
        raise ValueError("Ogiltig valör")

if __name__ == "__main__":
    print(omvandla_till_penningar("Mark", 2, VALORER))
    print(omvandla_fran_penningar("Mark", 768))
    print(omvandla_fran_penningar("Daler/Riksdaler", 768))
    print(omvandla_fran_penningar("Öre", 768))
    print(omvandla_fran_penningar("Mark", 96))
    print(omvandla_fran_penningar("Penning", 768))
    print(omvandla_fran_penningar("Fyrk", 768))
    print(omvandla_fran_penningar("Örtug", 768))
    print(omvandla_fran_penningar("Ferding", 768))