from flask import Flask, render_template, request, redirect, url_for, jsonify
import os
import main
import subprocess
from sample import create_plot
from alertas_estado import ejecutar_alertas_estado
##variable de conexión
con=main.mariadb_conexion
##unir los directorios
template_dir = os.path.dirname(os.path.abspath(os.path.dirname(__file__)))
template_dir = os.path.join(template_dir, 'src', 'templates')

app = Flask(__name__, template_folder = template_dir)
##RUTAS DE LA APP
##ruta principal
@app.route('/')
def home():
    # Generar el gráfico directamente al cargar la página
    graphJSON = ejecutar_alertas_estado()
    return render_template('index.html', graphJSON=graphJSON)

@app.route('/alertas_estado', methods=['GET'])
def alertas_estado():
    graphJSON = ejecutar_alertas_estado()
    return jsonify(graphJSON=graphJSON)

    # return resultado
if (__name__ == '__main__'):
    app.run(debug=True, port=4000)