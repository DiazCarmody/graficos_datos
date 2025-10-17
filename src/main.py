##importación de módulos.
##import mariadb #type: ignore
import mysql.connector
from mysql.connector import errorcode
##################################################################################
#Variable de conexión. Es mejor hacer una función.
try:
    mariadb_conexion = mysql.connector.connect(
            user='root',
            password='1234',
            host='localhost',
            database='hospital'
    )
except mysql.connector.Error as err:
    if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
        print("Algo está mal con tu nombre de usuario o contraseña")
    elif err.errno == errorcode.ER_BAD_DB_ERROR:
        print("La base de datos no existe")
    else:
        print(err)
