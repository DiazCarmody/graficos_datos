def ejecutar_cant_sistemas_xai():
    import main # type: ignore
    import plotly.graph_objects as go
    import plotly.express as px
    from plotly.subplots import make_subplots
    import plotly.figure_factory as ff
    import pandas as pd
    import numpy as np
    import plotly.io as pio

#Sistemas implementados por año
    query="select implementacion, nombre, proveedor from sistemas s order by implementacion asc"
    ########################################################################
    # Crea la conexión
    conexion=main.mariadb_conexion
    # Crea un cursor para ejecutar consultas
    cursor =conexion.cursor()
    try:
        # Ejecuta una consulta para obtener datos de la tabla "Sistemas"
        cursor.execute("select s.implementacion, count(s.id) as cantidad from sistemas s group by s.implementacion ")
        resultadosSA=cursor.fetchall()
    except:
        print("error")
    ##except conexion.Error as error:
    ##    print(f"Error: {error}")

    #############################################################
    # Cierra la conexión
    # conexion.close()

    fig = px.line(resultadosSA, x=0, y=1, title="Cantidad de sistemas por año de Implementación", labels={0: 'Eje X', 1: 'Eje Y'})
    # fig.update_layout(
    #     height=1400# Ajusta la altura según sea necesario
    # )
    json_fig = pio.to_json(fig)

    return json_fig
# ejecutar()
