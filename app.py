from flask import Flask, render_template, request
import requests
from bs4 import BeautifulSoup

def obtener_preview(url):
    respuesta = requests.get(url, timeout=10)

    soup = BeautifulSoup(respuesta.text, "html.parser")

    if soup.title and soup.title.string:
        titulo = soup.title.string.strip()
    else:
        titulo = "Sin título"

    descripcion = "Sin descripción"

    meta_description = soup.find("meta", attrs={"name": "description"})
    if meta_description and meta_description.get("content"):
        descripcion = meta_description.get("content").strip()

    return {
        "titulo": titulo,
        "descripcion": descripcion
    }

app = Flask(__name__)



@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/api/saludo")
def saludo():
    return {"mensaje": "Prueba del funcionamiento del API"}

@app.route("/api/titulo", methods=["POST"])
def titulo():
    data = request.get_json()
    url = data.get("url")

    preview = obtener_preview(url)

    return {
        "url": url,
        "titulo": preview["titulo"],
        "descripcion": preview["descripcion"]
    }

if __name__ == "__main__":
    app.run (debug=True)


