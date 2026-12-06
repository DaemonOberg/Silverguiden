# Silver content of one daler/riksdaler in grams
SILVER_PER_DALER = 24.83

# Silver content per coin in the 1525 coin system
SILVER_1525 = {
    "penning": SILVER_PER_DALER / 768,
    "fyrk": SILVER_PER_DALER / 128,
    "örtug": SILVER_PER_DALER / 96,
    "öre_1525": SILVER_PER_DALER / 32,
    "ferding": SILVER_PER_DALER / 16,
    "mark": SILVER_PER_DALER / 4,
    "daler/riksdaler_1525": SILVER_PER_DALER
}

# Silver content per coin in the 1790 coin system
SILVER_1790 = {
    "skilling": SILVER_PER_DALER / 48,
    "öre_1790": SILVER_PER_DALER / 32,
    "daler/riksdaler_1790": SILVER_PER_DALER
}

# Store the silver content tables by year for easy access
SILVER = {
    1525: SILVER_1525,
    1790: SILVER_1790
}
