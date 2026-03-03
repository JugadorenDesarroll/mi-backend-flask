from flask import Flask, request
import mysql.connector
import os

app = Flask(__name__)

def conectar_db():
    return mysql.connector.connect(
        host=os.environ["DB_HOST"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        database=os.environ["DB_NAME"],
        port=int(os.environ["DB_PORT"])
    )

@app.route('/')
def inicio():
    return "Backend funcionando correctamente!"

@app.route('/insertar', methods=['POST'])
def insertar_nombre():
    nombre = request.form['nombre']

    conexion = conectar_db()
    cursor = conexion.cursor()

    consulta = "INSERT INTO Personas (nombre) VALUES (%s)"
    cursor.execute(consulta, (nombre,))
    conexion.commit()

    cursor.close()
    conexion.close()

    return "Persona insertada correctamente en la base de datos."

# NO app.run()

# Render usa gunicorn


