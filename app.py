from flask import Flask
import os
import mysql.connector

app = Flask(__name__)

@app.route("/")
def inicio():
    return """
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Mi proyecto ADSO</title>
    </head>
    <body>
        <h1>🚀 Mi proyecto está funcionando</h1>
        <p>Aplicación Flask desplegada con Docker en AWS.</p>
        <p>Proyecto personal de ADSO.</p>
    </body>
    </html>
    """

@app.route("/saludo")
def saludo():
    return {
        "mensaje": "Hola, mi API Flask está funcionando correctamente",
        "servidor": "AWS EC2",
        "contenedor": "Docker"
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050)

