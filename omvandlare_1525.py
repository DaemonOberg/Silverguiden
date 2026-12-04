from Valorer import VALORER

def omvandla_till_penningar(valor, antal, VALORER):
    valor = valor.strip().lower()

    if valor not in VALORER:
        raise ValueError(f"OgilTig myntvalör: {valor}")
    return antal * VALORER[valor]