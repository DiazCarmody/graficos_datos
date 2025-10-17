from flask import Flask, render_template, request, redirect, url_for, jsonify
import os
import main
import subprocess
from sample import create_plot
from sistemasAcumulados import ejecutarSistemasAcumulados
from cantidad_sistemas_xarea import ejecutar_cant_sistemas_xarea
from sistemas_anioi_xarea import ejecutar_anioi_xarea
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
    ###############
    cursor = con.cursor(dictionary=True)  # Usamos dictionary=True para obtener resultados como diccionarios
    # Consulta para obtener datos de la tabla areas
    select_areas = "SELECT * FROM areas"
    cursor.execute(select_areas)
    areas = cursor.fetchall()
    # Consulta para obtener datos de la tabla sistemas
    select_sistemas = "SELECT * FROM sistemas"
    cursor.execute(select_sistemas)
    sistemas = cursor.fetchall()
    # Consulta para obtener datos de la tabla actualizaciones
    select_actualizaciones = "SELECT * FROM actualizaciones"
    cursor.execute(select_actualizaciones)
    actualizaciones = cursor.fetchall()
    # Consulta para obtener datos de la tabla autenticacion
    select_autenticacion = "SELECT * FROM autenticacion"
    cursor.execute(select_autenticacion)
    autenticacion = cursor.fetchall()
    # Consulta para obtener datos de la tabla sistemas_webservices
    select_sistemas_webservices = "SELECT * FROM sistemas_webservices"
    cursor.execute(select_sistemas_webservices)
    sistemas_webservices = cursor.fetchall()
    # Consulta para obtener datos de la tabla webservices
    select_webservices = "SELECT * FROM webservices"
    cursor.execute(select_webservices)
    webservices = cursor.fetchall()
    # Consulta para obtener datos de la tabla relaciones
    select_relaciones = "SELECT * FROM relaciones"
    cursor.execute(select_relaciones)
    relaciones = cursor.fetchall()
    ###############
    graphJSON = create_plot()
    return render_template('interfaz.html', graphJSON=graphJSON, areass=areas, sistemass=sistemas, relacioness=relaciones, webservicess=webservices, sistemas_webservicess=sistemas_webservices, actualizacioness=actualizaciones, autenticacionn=autenticacion)
@app.route('/cantidad_sistemas_xai', methods=['GET'])
def sistemasAcumulados():
    graphJSON=ejecutarSistemasAcumulados()
    return jsonify(graphJSON=graphJSON)
    # return resultado
@app.route('/cantidad_sistemas_xarea', methods=['GET'])
def cantidad_sistemas_xarea():
    graphJSON=ejecutar_cant_sistemas_xarea()
    return jsonify(graphJSON=graphJSON)
    #return resultado
@app.route('/sistemas_añoi_xarea', methods=['GET'])
def sistemas_añoi_xarea():
    graphJSON=ejecutar_anioi_xarea()
    return jsonify(graphJSON=graphJSON)
    # return resultado
@app.route('/datos', methods=['POST'])
def insertar_datos():
    cursor2 = None
    try:
        formulario_tipo = request.form['formulario_tipo']

        if formulario_tipo == 'areas':
            area_nombre = request.form['area_nombre']
            area_responsable = request.form['area_responsable']

            if area_nombre and area_responsable:
                cursor2 = con.cursor()
                insertar = "INSERT INTO areas() VALUES (NULL,%s,%s)"
                datos = (area_nombre, area_responsable)
                cursor2.execute(insertar, datos)
                con.commit()

        elif formulario_tipo == 'sistemas':
            sistema_nombre = request.form['nombreSistema']
            sistema_id_propietario = request.form['sistema_propietario']
            sistema_proveedor = request.form['sistema_proveedor']
            sistema_desarrollo = request.form['sistema_desarrollo']
            sistema_motor_bd = request.form['sistema_motor_bd']
            sistema_version = request.form['sistema_version']
            sistema_bd_version = request.form['sistema_bd_version']
            sistema_link = request.form['sistema_link']
            sistema_restricciones = request.form['sistema_restricciones']
            sistema_tipo_acceso = request.form['sistema_tipo_acceso']
            sistema_id_autenticacion = request.form['sistema_id_autenticacion']
            sistema_implementacion = request.form['sistema_implementacion']
            sistema_exp_resolucion = request.form['sistema_exp_resolucion']                        
            if sistema_nombre and sistema_proveedor and sistema_id_propietario:
                cursor2 = con.cursor()
                insertar = "INSERT INTO sistemas() VALUES (NULL,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s);"
                datos = (sistema_nombre, sistema_id_propietario, sistema_proveedor, sistema_desarrollo,
                        sistema_version, sistema_motor_bd, sistema_bd_version, sistema_link,
                        sistema_restricciones, sistema_tipo_acceso,
                        sistema_id_autenticacion, sistema_implementacion, sistema_exp_resolucion)
                cursor2.execute(insertar, datos)
                con.commit()
        elif formulario_tipo == 'actualizaciones':
            actualizacion_fecha = request.form['actualizacion_fecha']
            actualizacion_id_sistema = request.form['actualizacion_id_sistema']
            actualizacion_version_anterior= request.form['actualizacion_version_anterior']
            actualizacion_version_nueva= request.form['actualizacion_version_nueva']

            if actualizacion_fecha and actualizacion_id_sistema and actualizacion_version_anterior:
                cursor2 = con.cursor()
                insertar = "INSERT INTO actualizaciones() VALUES (%s, %s, %s, %s)"
                datos = (actualizacion_fecha,actualizacion_id_sistema,actualizacion_version_anterior,
                        actualizacion_version_nueva)
                cursor2.execute(insertar, datos)
                con.commit()
        elif formulario_tipo == 'autenticacion':
            autenticacion_tipo = request.form['autenticacion_tipo']
            if autenticacion_tipo:
                cursor2 = con.cursor()
                insertar = "INSERT INTO autenticacion() VALUES (NULL,%s)"
                datos = (autenticacion_tipo)
                cursor2.execute(insertar, datos)
                con.commit()
        elif formulario_tipo == 'sistemas_webservices':
            id_sistemas = request.form['sw_idsistema']
            id_webservice = request.form['sw_idwebservice']

            if id_sistemas and id_webservice:
                cursor2 = con.cursor()
                insertar = "INSERT INTO sistemas_webservices() VALUES (%s, %s)"
                datos = (id_sistemas, id_webservice)
                cursor2.execute(insertar, datos)
                con.commit()
        elif formulario_tipo == 'webservices':
            webservice_nombre = request.form['webservice_nombre']
            webservice_function = request.form['webservice_funcion']

            if webservice_nombre and webservice_function:
                cursor2 = con.cursor()
                insertar = "INSERT INTO webservices() VALUES (NULL, %s, %s)"
                datos = (webservice_nombre, webservice_function)
                cursor2.execute(insertar, datos)
                con.commit()
        elif formulario_tipo == 'relaciones':
            relacion_sistema=request.form['relacion_sistema']
            descripcionRelacion=request.form['descripcionRelacion']
            relacion_tipo=request.form['relacion_tipo']
            relacion_sist_relacion=request.form['relacion_sist_relacion']
            relacion_datos=request.form['relacion_datos']
            relacion_webservice=request.form['relacion_webservice']
            if relacion_sistema and relacion_webservice:
                cursor2=con.cursor()
                insertar="INSERT INTO relaciones() VALUES (%s, %s, %s, %s, %s, %s)"
                datos=(relacion_sistema, descripcionRelacion, relacion_tipo, relacion_sist_relacion, relacion_datos, relacion_webservice)
                cursor2.execute(insertar, datos)
                con.commit()
    except Exception as e:
        return str(e)
    finally:
        if cursor2:
            cursor2.close()

    return redirect(url_for('home'))
##ruta para editar datos **SIN TERMINAR**
@app.route('/editarDatos', methods=['POST'])
def editarDatos():
     cursor2 = None
     try:
        id = request.form['id']
        table = request.form['table']
        cursor2=con.cursor()
        if table == 'areas':
            area_nombre = request.form['area_nombre']
            area_responsable = request.form['area_responsable']
            actualizar = "UPDATE areas SET nombre = %s, responsable = %s WHERE id = %s"
            if area_nombre and area_responsable:
             cursor2 = con.cursor()
             datos = (area_nombre, area_responsable, id)
             cursor2.execute(actualizar, datos)
             con.commit()
        elif table == 'sistemas':
           sistema_nombre = request.form['nombreSistema']
           sistema_id_propietario = request.form['sistema_propietario']
           sistema_proveedor = request.form['sistema_proveedor']
           sistema_desarrollo = request.form['sistema_desarrollo']
           sistema_motor_bd = request.form['sistema_motor_bd']
           sistema_version = request.form['sistema_version']
           sistema_bd_version = request.form['sistema_bd_version']
           sistema_link = request.form['sistema_link']
           sistema_restricciones = request.form['sistema_restricciones']
           sistema_tipo_acceso = request.form['sistema_tipo_acceso']
           sistema_id_autenticacion = request.form['sistema_id_autenticacion']
           sistema_implementacion = request.form['sistema_implementacion']
           sistema_exp_resolucion = request.form['sistema_exp_resolucion']
           actualizar = "UPDATE sistemas SET nombre = %s, id_propietario = %s, proveedor = %s, Desarrollo = %s, version_sist = %s, motor_bd = %s, version = %s, link = %s, restricciones = %s, tipo_acceso = %s, id_autenticacion = %s, implementacion = %s, exp_res= %s WHERE id = %s"
           if sistema_nombre and sistema_proveedor and sistema_id_propietario:
             cursor2 = con.cursor()
             datos = (sistema_nombre, sistema_id_propietario, sistema_proveedor, sistema_desarrollo,
                        sistema_version, sistema_motor_bd, sistema_bd_version, sistema_link,
                        sistema_restricciones, sistema_tipo_acceso,sistema_id_autenticacion,
                        sistema_implementacion, sistema_exp_resolucion, id)
             cursor2.execute(actualizar, datos)
             con.commit()
        elif table == 'autenticacion':
           autenticacion_tipo = request.form['autenticacion_tipo']
           actualizar = "UPDATE autenticacion SET tipo = %s WHERE id = %s"
           if autenticacion_tipo:
             cursor2 = con.cursor()
             datos = (autenticacion_tipo, id)
             cursor2.execute(actualizar, datos) 
        elif table == 'webservices':
           webservice_nombre = request.form['webservice_nombre']
           webservice_function = request.form['webservice_funcion']
           actualizar = "UPDATE webservices SET nombre = %s, funcion = %s WHERE id = %s"
           if webservice_nombre and webservice_function:
                cursor2 = con.cursor()
                datos = (webservice_nombre, webservice_function)
                cursor2.execute(actualizar, datos)
                con.commit()
        elif table == 'actualizaciones':
            actualizacion_fecha = request.form['actualizacion_fecha']
            actualizacion_id_sistema = request.form['actualizacion_id_sistema']
            actualizacion_version_anterior= request.form['actualizacion_version_anterior']
            actualizacion_version_nueva= request.form['actualizacion_version_nueva']
            actualizar = "UPDATE actualizaciones SET fecha = %s, id_sistema = %s, version_anterior = %s, version_nueva = %s WHERE id = %s;"
            if actualizacion_fecha and actualizacion_id_sistema and actualizacion_version_anterior:
                cursor2 = con.cursor()
                datos = (actualizacion_fecha,actualizacion_id_sistema,actualizacion_version_anterior,
                        actualizacion_version_nueva)
                cursor2.execute(actualizar, datos)
                con.commit()
        elif table == 'relaciones':
            relacion_sistema=request.form['relacion_sistema']
            descripcionRelacion=request.form['descripcionRelacion']
            relacion_tipo=request.form['relacion_tipo']
            relacion_sist_relacion=request.form['relacion_sist_relacion']
            relacion_datos=request.form['relacion_datos']
            relacion_webservice=request.form['relacion_webservice']
            actualizar = "UPDATE relaciones SET id_sistema = %s, descripcion = %s, tipo = %s, id_sist_relacion = %s, datos = %s, webservice = %s WHERE relacion_id = %s;"
            if relacion_sistema and relacion_webservice:
                cursor2=con.cursor()
                datos=(relacion_sistema, descripcionRelacion, relacion_tipo, relacion_sist_relacion, relacion_datos, relacion_webservice)
                cursor2.execute(actualizar, datos)
                con.commit()
        elif table == 'sistemas_webservices':
            id_sistemas = request.form['sw_idsistema']
            id_webservice = request.form['sw_idwebservice']
            actualizar = "UPDATE sistemas_webservices SET id_sistema = %s, id_webservice = %s WHERE id = %s"
            if id_sistemas and id_webservice:
                cursor2 = con.cursor()
                datos = (id_sistemas, id_webservice)
                cursor2.execute(actualizar, datos)
        else:
            return f"Tabla {table} no encontrada"

     except Exception as e:
         return str(e)
     finally:
         if cursor2:
             cursor2.close()
     return redirect(url_for('home'))
##ruta para eliminar datos
@app.route('/eliminar/<table>/<int:id>')
def eliminar(table, id):
     cursor3 = None
     try:
         cursor3 = con.cursor()
         if table == 'areas':
            eliminar = "DELETE FROM areas WHERE id = %s"
         elif table == 'sistemas':
            eliminar= "DELETE FROM sistemas WHERE id = %s"
         elif table == 'autenticacion':
            eliminar= "DELETE FROM autenticacion WHERE id = %s"
         elif table == 'webservices':
            eliminar= "DELETE FROM webservices WHERE id = %s"
         elif table == 'actualizaciones':
            eliminar= "DELETE FROM actualizaciones WHERE id = %s"
         elif table == 'relaciones':
            eliminar= "DELETE FROM relaciones WHERE relacion_id = %s"
         elif table == 'sistemas_webservices':
            eliminar= "DELETE FROM sistemas_webservices WHERE id = %s"
         else:
             return f"Tabla {table} no encontrada"
         datos = (id,)
         cursor3.execute(eliminar, datos)
         con.commit()
     except Exception as e:
         return str(e)
     finally:
         if cursor3:
             cursor3.close()
     return redirect(url_for('home'))

##ejecuto la aplicación
if (__name__ == '__main__'):
    app.run(debug=True, port=4000)
##La variable formulario_tipo es para saber qué quiero agregar: areas, sistemas, etc. A partir de eso, sé qué variables declarar.