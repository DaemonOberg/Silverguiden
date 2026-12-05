# Conversion table for the 1525 coin system, with values in penningar
VALORER_1525 = {
    "penning": 1,
    "fyrk": 6,
    "örtug": 8,
    "öre": 24,
    "ferding": 48,
    "mark": 192,
    "daler/riksdaler": 768
}


# Conversion table for the 1790 coin system, with values in penningar
VALORER_1790 = {
    "skilling": 16,
    "öre": 24,
    "daler/riksdaler": 768
}


# Store the conversion tables by year for easy access
VALORER = {
    1525: VALORER_1525,
    1790: VALORER_1790
}