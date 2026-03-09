from flask import Flask, render_template

app = Flask(__name__)



@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/api/saludo")
def saludo():
    return {"mensaje": "Prueba del funcionamiento del API"}

if __name__ == "__main__":
    app.run (debug=True)
