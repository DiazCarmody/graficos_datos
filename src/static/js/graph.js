$(document).ready(function() {
    // Función para cargar y actualizar gráficos
    function loadGraph(url) {
      $.ajax({
        url: url,
        type: 'GET',
        success: function(data) {
          var newGraphJSON = JSON.parse(data.graphJSON);
          // Ajusta el tamaño del gráfico para ocupar todo el contenedor
          Plotly.newPlot('graph', newGraphJSON.data, newGraphJSON.layout, {responsive: true});
        },
        error: function() {
          alert('Error al cargar los datos.');
        }
      });
    }

    // Eventos para cargar diferentes gráficos
    $('#link_sistemas_xai').click(function() {
      loadGraph('/cantidad_sistemas_xai');
    });

    $('#link_sistemas_xarea').click(function() {
      loadGraph('/cantidad_sistemas_xarea');
    });

    $('#link_sistemas_añoi').click(function() {
      loadGraph('/sistemas_añoi_xarea');
    });

    // Cargar el gráfico inicial al cargar la página
    loadGraph('/cantidad_sistemas_xai'); // Cambia según tu necesidad inicial
  });