def ejecutar_cant_sistemas_xarea():
    import main
    import plotly.graph_objects as go
    import plotly.express as px
    from plotly.subplots import make_subplots
    import pandas as pd
    import plotly.io as pio

    # Crea la conexión
    conexion=main.mariadb_conexion
    # Crea un cursor para ejecutar consultas
    cursor =conexion.cursor()
    #Recuperar datos de cantidad de sistemas por área
    cantS=[]
    areas=[]
    try:
        # Ejecuta una consulta para obtener datos de la tabla "Sistemas"
        cursor.execute("select a.nombre, count(s.nombre) as cantidad from sistemas s inner join areas a on a.id=s.id_propietario group by a.nombre order by cantidad desc")

        # Imprime los datos de cada registro
        for nombre, cantidad in cursor:
            cantS.append({cantidad})
            areas.append({nombre})

    except conexion.Error as error:
        print(f"Error: {error}")
    # Cierra la conexión
    # conexion.close()

    #Armar visualización
    TotalS=43

    size=[]
    cantidades1=[]
    s1=cantS
    for en in s1:
        ele=en.pop()
        cantidades1.append(ele)
        size.append(ele/TotalS)

    areas1=[]    
    a1=areas
    for en in a1:
        ele=en.pop()
        areas1.append(ele)
    
    
    fig1 = go.Figure(data=[go.Scatter(
        x=areas1,
        y=cantidades1,
        mode='markers',
        marker=dict(
            color=[14, 7, 1],
            size=size,
            sizemode='area',
            sizeref=2.*max(size)/(200.**2),
            sizemin=0,
            showscale=True
        )
    )])

    fig1.update_layout(
        title='Cantidad de Sistemas por Área',
        xaxis=dict(
            title='Áreas',
            gridcolor='white'
        ),
        yaxis=dict(
            title='Cantidad de Sistemas',
            gridcolor='white'
        ),
        #paper_bgcolor='rgb(243, 243, 243)',
        plot_bgcolor='rgb(243, 243, 243)',
    )

    fig2 = px.pie(cursor, values=cantidades1, names=areas1,
                 title='Porcentaje de Sistemas asociados por Área')
    fig2.update_traces(textposition='inside', textinfo='percent+label')
    json_fig = pio.to_json(fig2)
    return json_fig
# ejecutar()
#sistemas que implementan webservices con cantidad por sistema
sql="select s.nombre, count(r.webservice) from relaciones r inner join sistemas s on s.id = r.id_sistema WHERE webservice <> 0 group by id_sistema"
