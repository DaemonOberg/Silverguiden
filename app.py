# Import decimal rounding tools for rounding half up
from decimal import ROUND_HALF_UP, Decimal

# Import Flask and the required web application tools
from flask import Flask, redirect, render_template, request, url_for

# Import conversion functions for the 1525 coin system
from omvandlare_1525 import omvandla_1525_fran_penningar, omvandla_1525_till_penningar

# Import conversion functions for the 1790 coin system
from omvandlare_1790 import omvandla_1790_fran_penningar, omvandla_1790_till_penningar

# Import silver weight calculation functions
from silvervikt import berakna_silvervikt, berakna_total_silvervikt

# Import the coin conversion tables
from Valorer import VALORER_1525, VALORER_1790

# Import coin value comparison function
from vardejamforelse import jamfor_myntvarde

# Import external silver price API function
from silverpris_api import hamta_silverpris

# Initialize the Flask application
app = Flask(__name__)

# Display names for the coin denominations in the UI
COIN_LABELS = {
    "penning": "Penning (1525)",
    "fyrk": "Fyrk (1525)",
    "örtug": "Örtug (1525)",
    "öre_1525": "Öre (1525)",
    "öre_1790": "Öre (1790)",
    "ferding": "Ferding (1525)",
    "mark": "Mark (1525)",
    "skilling": "Skilling (1790)",
    "daler/riksdaler_1525": "Daler/Riksdaler (1525)",
    "daler/riksdaler_1790": "Daler/Riksdaler (1790)"
}

# Define the main route to display the coin input form
@app.route("/", methods=["GET"])
def index():
    return render_template(
        "index.html",
        selected_coin="penning",
        coins={},
        error_message=None
    )

# Define the result route to process the form and display the valuation
@app.route("/result", methods=["GET", "POST"])
def result_page():

    # Redirect to the start page if accessed directly without submitting the form
    if request.method == "GET":
        return redirect(url_for("index"))

    # Initialize the default result and selected coin
    result = None
    silver_result = None
    metallvarde = None
    samlarvarde = None
    alderstillagg = None
    silver_per_coin = {}
    selected_coin = "penning"
    tabell = None
    coins = {}
    error_message = None

    price_time = None
    price_stale = False
    price_cached = False

    # Get all coin quantities and default missing or empty values to 0
    try:
        #security : Define the allowed form fields to prevent unexpected input from malicious users,
        #only accepts the expected coin denominations and the target coin selection listed.
        #test html with development tools to ensure hacking attempts are not possible.
        accepted_requests = {
        "penning",
        "fyrk",
        "örtug",
        "öre_1525",
        "ferding",
        "mark",
        "daler/riksdaler_1525",
        "skilling",
        "öre_1790",
        "daler/riksdaler_1790",
        "to_coin"
        }

        # Check for unexpected submitted fields
        unexpected_fields = set(request.form.keys()) - accepted_requests

        if unexpected_fields:
            raise ValueError("Unexpected form field submitted.")
        
        # Get the selected target coin from the form
        selected_coin = request.form.get("to_coin", "penning")
        
        coins = {
            "penning": int(request.form.get("penning") or 0),
            "fyrk": int(request.form.get("fyrk") or 0),
            "örtug": int(request.form.get("örtug") or 0),
            "öre_1525": int(request.form.get("öre_1525") or 0),
            "ferding": int(request.form.get("ferding") or 0),
            "mark": int(request.form.get("mark") or 0),
            "daler/riksdaler_1525": int(request.form.get("daler/riksdaler_1525") or 0),
            "skilling": int(request.form.get("skilling") or 0),
            "öre_1790": int(request.form.get("öre_1790") or 0),
            "daler/riksdaler_1790": int(request.form.get("daler/riksdaler_1790") or 0)
        }

        # Validate that all coin quantities are within the allowed range
        for antal in coins.values():
            if antal < 0:
                raise ValueError("Coin quantity cannot be negative.")

            if antal > 9999999999:
                raise ValueError("Coin quantity is too large.")

        # Validate the selected target coin denomination
        if selected_coin not in VALORER_1525 and selected_coin not in VALORER_1790:
            raise ValueError("Invalid coin denomination.")

        # Calculate the total amount of pure silver in grams
        silver_result = berakna_total_silvervikt(coins)

        # Fetch the current silver price from the external API
        prisdata = hamta_silverpris()
        silverpris = prisdata["pris_per_gram"]

        # Prepare the price timestamp and status for display
        price_time = prisdata["source_time"]
        if price_time:
            
            # Make the timestamp easier to read (YYYY-MM-DD HH:MM:SS)
            price_time = price_time.replace("T", " ")[:19]
        price_stale = prisdata["stale"]
        price_cached = prisdata["from_cache"]


        # Calculate metal value, age bonus, and collectible value
        jamforelse = jamfor_myntvarde(coins, silverpris)

        metallvarde = jamforelse["metallvarde"]
        samlarvarde = jamforelse["samlarvarde"]
        alderstillagg = jamforelse["alderspaslag"]

        # Calculate the silver weight for each entered coin denomination to the third decimal. 
        # Added functionality to round up if the third decimal is 5 or higher, instead of rounding down.
        for valor, antal in coins.items():
            if antal > 0:
                vikt = berakna_silvervikt(valor, antal)
                label = COIN_LABELS.get(valor, valor)
                silver_per_coin[label] = Decimal(str(vikt)).quantize(Decimal('0.001'), rounding=ROUND_HALF_UP)

        # Initialize the combined total in penningar
        total_penning = 0

        # Convert coins in the 1525 system
        total_penning += omvandla_1525_till_penningar(coins)

        # Convert coins in the 1790 system
        total_penning += omvandla_1790_till_penningar(coins)

        # Select the appropriate conversion table
        if selected_coin in VALORER_1525:
            tabell = VALORER_1525

            result = omvandla_1525_fran_penningar(
                selected_coin,
                total_penning,
                tabell
            )

        elif selected_coin in VALORER_1790:
            tabell = VALORER_1790

            result = omvandla_1790_fran_penningar(
                selected_coin,
                total_penning,
                tabell
            )

    # Handle invalid input and display appropriate error messages
    except ValueError as e:

        # Display a user-friendly message for invalid number input
        if "invalid literal for int()" in str(e):
            error_message = "Please enter a valid whole number."
        else:
            error_message = str(e)

        return render_template(
        "index.html",
        selected_coin=selected_coin,
        coins=coins,
        error_message=error_message
    )

    # Render the dedicated result page with all calculated values
    return render_template(
        "result.html",
        result=result,
        selected_coin_label=COIN_LABELS.get(selected_coin, selected_coin),
        silver_result=silver_result,
        silver_per_coin=silver_per_coin,
        metallvarde=metallvarde,
        samlarvarde=samlarvarde,
        alderstillagg=alderstillagg,
        silver_price=silverpris,
        price_time=price_time,
        price_stale=price_stale,
        price_cached=price_cached
    )

# Start the Flask development server when running this file directly
if __name__ == "__main__":
    app.run(debug=True)