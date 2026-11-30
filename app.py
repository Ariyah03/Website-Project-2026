from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/Research")
def research():
    return render_template("Research.html")

@app.route("/RealWorld")
def realworld():
    return render_template("RealWorld.html")

@app.route("/Reflection")
def reflection():
    return render_template("Reflection.html")

@app.route("/Bibliography")
def bibliography():
    return render_template("Bibliography.html")

@app.route("/StyleSheet")
def stylesheet():
    return render_template("StyleSheet.html")

if __name__ == "__main__":
    app.run(debug=True)
