from Valorer import VALORER


def omvandla_till_penningar(valor, antal, VALORER):
    valor = valor.strip().lower()

    if valor not in VALORER:
        raise ValueError(f"OgilTig myntvalör: {valor}")
    return antal * VALORER[valor]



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