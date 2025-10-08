from flask import Flask

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/animales")
def animales():
    return render_template("/animales")

@app.route("/vehiculos")
def animales():
    return render_template("/vehiculos")


