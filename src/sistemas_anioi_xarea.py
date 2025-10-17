import main
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import plotly.figure_factory as ff
import pandas as pd
import numpy as np
import plotly.io as pio
def ejecutar_anioi_xarea():
    # Crea la conexión
    conexion = main.mariadb_conexion
    cursor = conexion.cursor()
    table_textt=""
    # Recuperar datos de cantidad de sistemas por área
    cantS = []
    areas = []
    table_data = []
    try:
        # Ejecuta la consulta para obtener el recuento de sistemas por área
        cursor.execute("SELECT a.nombre, count(s.nombre) as cantidad FROM sistemas s INNER JOIN areas a ON a.id = s.id_propietario GROUP BY a.nombre ORDER BY cantidad DESC")
        # Recupera los resultados de la consulta y procesa completamente todos los resultados
        for nombre_area, cantidad in cursor.fetchall():
            areas.append(nombre_area)
            cantS.append(cantidad)
            # Ejecuta la consulta para obtener los sistemas para cada área
            cursor.execute("SELECT s.nombre AS sistema, s.implementacion FROM sistemas s INNER JOIN areas a ON s.id_propietario = a.id WHERE a.nombre = %s", (nombre_area,))
            # Recupera los resultados de la consulta y procesa completamente todos los resultados
            sistemas = cursor.fetchall()
            table_data.append(sistemas)
    except Exception as e:
        print("Error al ejecutar la consulta:", e)
    # Cerrar conexión
    ##conexion.close()
    fig = make_subplots(
        rows=len(areas) + 1, 
        cols=1, 
        specs=[[{'type': 'xy'}]] + [[{'type': 'table'}] for _ in range(len(areas))],
        subplot_titles=['Cantidad de sistemas por área'] + areas
    )

    # Agregar el gráfico de barras al subplot superior
    trace1 = go.Bar(x=areas, y=cantS, xaxis='x2', yaxis='y2', 
                    marker=dict(color='#0099ff'), 
                    name='Cantidad de sistemas por área')
    ##agrego el trace
    fig.add_trace(trace1, row=1, col=1)
    fig['layout']['xaxis2'] = {}
    fig['layout']['yaxis2'] = {}
    fig.layout.update({'height':1200})
    # Agregar las tablas a los subplots
    for i, sistemas in enumerate(table_data, start=2):  # Empieza en 2 porque el 1 es para el gráfico de barras
        header = ['Sistema', 'Año de Implementación']
        nombres, implementaciones = zip(*sistemas)
        fig.add_trace(go.Table(header=dict(values=header),
                               cells=dict(values=[nombres, implementaciones])),
                      row=i, col=1)

    # Ajustar el diseño del layout
    fig.update_layout(
        height=1400+ 200 * len(areas),  # Ajusta la altura según sea necesario
        title='Sistemas por Área',
        showlegend=False
    )
    #convertir a json
    json_fig = pio.to_json(fig)

    # Mostrar la figura
    return json_fig