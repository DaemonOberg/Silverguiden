from flask import Flask, render_template, request

from omvandlare_1525 import omvandla_fran_penningar, omvandla_till_penningar

app = Flask(__name__)



@app.route("/", methods=["GET", "POST"])
def index():

    result = None
    selected_coin = "penning"

    if request.method == "POST":

        selected_coin = request.form.get("to_coin", "penning")

        # Get all coin values from index.html with request.form.get and default to 0 if not provided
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
        #limit the number of coins to a maximum of 9999999999 and a minimum of 0
        for valor, antal in coins.items():
            if antal < 0 or antal > 9999999999:
                raise ValueError("Invalid coin quantity")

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
