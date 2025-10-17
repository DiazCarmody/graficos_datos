import main
import plotly.graph_objects as go
import plotly.io as pio
def ejecutarSistemasAcumulados():
    # Crea la conexión
    conexion = main.mariadb_conexion

    # Crea un cursor para ejecutar consultas
    cursor = conexion.cursor()

    # Recuperar datos de cantidad de sistemas por área
    cantidades = []
    anios = []

    try:
        # Ejecuta una consulta para obtener datos de la tabla "Sistemas"
        cursor.execute("SELECT s.implementacion AS anioImplementacion, COUNT(s.id) AS cantidad FROM sistemas s GROUP BY s.implementacion ORDER BY s.implementacion;")
        resultadosSA = cursor.fetchall()
        
        for (anioImplementacion, cantidad) in resultadosSA:
            cantidades.append(cantidad)
            anios.append(anioImplementacion)

    except conexion.Error as error:
        print(f"Error: {error}")

    # Calcular las sumas acumulativas
    suma = 0
    suma_acumulador = []

    for cant in cantidades:
        suma += cant
        suma_acumulador.append(suma)

    # Imprimir los resultados
    # for i in range(len(anios)):
    #     print(f"Año: {anios[i]}, Cantidad acumulada: {suma_acumulador[i]}")
    # Crear el gráfico de barras
    fig_bar = go.Figure()

    trace1 = go.Bar(x=anios, y=suma_acumulador, xaxis='x2', yaxis='y2',
                    marker=dict(color='#0099ff'),
                    name='Cantidad acumulada de sistemas')
    trace2 = go.Bar(x=anios, y=cantidades, xaxis='x2', yaxis='y2',
                    marker=dict(color='#fc5d00'),
                    name='Cantidad de sistemas por año de implementación')
    fig_bar.add_trace(trace1)
    fig_bar.add_trace(trace2)
    # Inicializar xaxis1 y yaxis2
    fig_bar['layout']['xaxis2'] = {}
    fig_bar['layout']['yaxis2'] = {}

    # Editar layout para subplots
    fig_bar.layout.yaxis.update({'domain': [0, 0.75]})
    fig_bar.layout.yaxis2.update({'domain': [0.8, 1]})

    # Los ejes yaxis2 deben estar anclados a los ejes xaxis2 y viceversa
    fig_bar.layout.yaxis2.update({'anchor': 'x2'})
    fig_bar.layout.xaxis2.update({'anchor': 'y2'})

    fig_bar.layout.yaxis2.update({'title': 'Cantidad'})
    fig_bar.layout.xaxis2.update({'title': 'Años'})

    # Actualizar los márgenes para agregar un título y ver las etiquetas del gráfico
    fig_bar.layout.margin.update({'t': 75, 'l': 50})
    fig_bar.layout.update({'title': 'Sistemas por Área'})

    # Actualizar la altura debido a la adición del gráfico vertical
    fig_bar.layout.update({'height': 1500})
    #convertir a json
    json_fig = pio.to_json(fig_bar)

    # Mostrar la figura
    return json_fig
