from flask import Flask, render_template, request
from omvandlare_1525 import (omvandla_till_penningar, omvandla_fran_penningar)

app = Flask(__name__)



@app.route("/", methods=["GET", "POST"])
def index():

    result = None
    selected_coin = "penning"

    if request.method == "POST":

        selected_coin = request.form.get("to_coin", "penning")

        # Get all coin values from index.html with request.form.get and default to 0 if not provided
        coins = {
            "penning": int(request.form.get("penning", 0)),
            "fyrk": int(request.form.get("fyrk", 0)),
            "örtug": int(request.form.get("örtug", 0)),
            "öre": int(request.form.get("öre", 0)),
            "ferding": int(request.form.get("ferding", 0)),
            "mark": int(request.form.get("mark", 0)),
            "daler/riksdaler": int(request.form.get("daler/riksdaler", 0))
        }

        # Convert all entered coins into Penning
        total_penning = omvandla_till_penningar(coins)

        # Convert total Penning into selected coin
        result = omvandla_fran_penningar(
            selected_coin,
            total_penning
        )

    return render_template(
        "index.html",
        result=result,
        selected_coin=selected_coin,
        coins=coins if request.method == "POST" else {}
    )
    


if __name__ == "__main__":
    app.run(debug=True)
