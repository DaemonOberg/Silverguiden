from Valorer import VALORER_1790


def omvandla_1790_till_penningar(valor,antal,tabell=VALORER_1790):
    valor = valor.strip().lower()

    if antal<0:
        raise ValueError("Antal kan inte vara negativt")

    if valor in tabell:
        return antal * tabell[valor]
    else:
        raise ValueError("Ogiltig valör")

def omvandla_1790_fran_penningar(valor, antal, tabell=VALORER_1790):
    valor = valor.strip().lower()

    if antal < 0:
        raise ValueError("Antal kan inte vara negativt")

    if valor in tabell:
        return antal / tabell[valor]
    else:
        raise ValueError("Ogiltig valör")

if __name__ == "__main__":
    print(omvandla_1790_till_penningar("skilling",24))
    print(omvandla_1790_till_penningar("öre", 16))
    print(omvandla_1790_till_penningar("daler/riksdaler", 1))
    print(omvandla_1790_fran_penningar("skilling", 384))
    print(omvandla_1790_fran_penningar("öre", 384))
    print(omvandla_1790_fran_penningar("daler/riksdaler", 768))
    print(omvandla_1790_fran_penningar("skilling", 24))
