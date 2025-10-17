import plotly
import plotly.graph_objs as go
import json
import plotly.io as pio

def create_plot():
    data = [
        go.Scatter(
            x=[1, 2, 3, 4],
            y=[10, 11, 12, 13],
            mode='lines+markers',
            name='lines+markers'
        )
    ]

    layout = go.Layout(
        title='Ejemplo de Gráfico',
        xaxis=dict(title='Eje X'),
        yaxis=dict(title='Eje Y')
    )

    graph = dict(data=data, layout=layout)
    json_fig = pio.to_json(graph)

    return json_fig
