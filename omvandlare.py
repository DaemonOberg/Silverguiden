
VALORER = {
    "Penning": 1,
    "Fyrk": 6,
    "Örtug": 8,
    "Öre": 24,
    "Ferding": 48,
    "Mark": 192,
    "Daler/Riksdaler": 768
}

def omvandla_till_penningar(valor, antal, VALORER):
    valor = valor.strip().lower()

    if valor not in VALORER:
        raise ValueError(f"OgilTig myntvalör: {valor}")
    return antal * VALORER[valor]