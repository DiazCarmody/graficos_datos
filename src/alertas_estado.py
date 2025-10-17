# alertas_estado.py
import main  # archivo de conexión a MariaDB
import plotly.express as px
import plotly.io as pio
import pandas as pd

def ejecutar_alertas_estado():
    conexion = main.mariadb_conexion
    cursor = conexion.cursor()

    # ✅ Consulta combinando ambas tablas
    query = """
    SELECT 
        SUM(CASE WHEN ap.procesado = 1 THEN 1 ELSE 0 END) AS procesadas,
        SUM(CASE WHEN ap.procesado = 0 THEN 1 ELSE 0 END) AS no_procesadas,
        (SELECT COUNT(*) FROM alertas) AS total_alertas
    FROM alertas_pendientes ap;
    """
    
    cursor.execute(query)
    resultado = cursor.fetchone()
    cursor.close()

    procesadas = resultado[0] or 0
    no_procesadas = resultado[1] or 0
    total = resultado[2] or 0

    # Si hay alertas sin registro en alertas_pendientes (por algún error o pendiente sin fila)
    sin_estado = total - (procesadas + no_procesadas)
    if sin_estado < 0:
        sin_estado = 0

    # 📊 Crear DataFrame
    df = pd.DataFrame({
        "Estado": ["Procesadas", "No procesadas", "Sin registro"],
        "Cantidad": [procesadas, no_procesadas, sin_estado]
    })

    # 🎨 Crear gráfico de barras con colores claros
    fig = px.bar(
        df,
        x="Estado",
        y="Cantidad",
        color="Estado",
        color_discrete_map={
            "Procesadas": "#00cc96",     # verde
            "No procesadas": "#ff6361",  # rojo
            "Sin registro": "#636efa"    # azul
        },
        text="Cantidad",
        title="Estado actual de las alertas médicas",
        labels={"Estado": "Tipo de alerta", "Cantidad": "Cantidad de registros"}
    )

    fig.update_traces(textposition='outside')
    fig.update_layout(
        plot_bgcolor="#f9f9f9",
        paper_bgcolor="#ffffff",
        title_font_size=22,
        font=dict(size=14),
        bargap=0.4
    )

    json_fig = pio.to_json(fig)
    return json_fig
