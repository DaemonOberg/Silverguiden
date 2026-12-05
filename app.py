# Import Flask and the required web application tools
from flask import Flask, render_template, request

# Import conversion functions for the 1525 coin system
from omvandlare_1525 import omvandla_fran_penningar, omvandla_till_penningar

# Initialize the Flask application
app = Flask(__name__)


# Define the main route and allow GET and POST requests
@app.route("/", methods=["GET", "POST"])
def index():

    # Initialize the default result and selected coin
    result = None
    selected_coin = "penning"

    # Process the form when the user submits a conversion request
    if request.method == "POST":

        # Get the selected target coin from the form
        selected_coin = request.form.get("to_coin", "penning")

        # Get all coin quantities and default missing or empty values to 0
        coins = {
            "penning": int(request.form.get("penning") or 0),
            "fyrk": int(request.form.get("fyrk") or 0),
            "örtug": int(request.form.get("örtug") or 0),
            "öre": int(request.form.get("öre") or 0),
            "ferding": int(request.form.get("ferding") or 0),
            "mark": int(request.form.get("mark") or 0),
            "skilling": int(request.form.get("skilling") or 0),
            "daler/riksdaler": int(request.form.get("daler/riksdaler") or 0)
        }

        # Validate that all coin quantities are within the allowed range
        for antal in coins.values():
            if antal < 0 or antal > 9999999999:
                raise ValueError("Invalid coin quantity")

        # Convert all entered coins into a total amount in penningar
        total_penning = omvandla_till_penningar(coins)

        # Convert the total amount into the selected coin denomination
        result = omvandla_fran_penningar(
            selected_coin,
            total_penning
        )

    # Render the HTML template with the result and form values
    return render_template(
        "index.html",
        result=result,
        selected_coin=selected_coin,
        coins=coins if request.method == "POST" else {}
    )


# Start the Flask development server when running this file directly
if __name__ == "__main__":
    app.run(debug=True)