from flask import Flask, render_template

app = Flask(__name__)

VALORER = {
    "Penning": 1,
    "Fyrk": 6,
    "Örtug": 8,
    "Öre": 24,
    "Ferding": 48,
    "Mark": 192,
    "Daler/Riksdaler": 768
}

@app.route("/")
def index():
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
