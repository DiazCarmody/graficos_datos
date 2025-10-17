function showTable(tableId, event) {
    // Prevent the default action of the anchor element
    event.preventDefault();

    // Esconde todas las tablas
    let tables = document.querySelectorAll('table');
    tables.forEach(table => {
        table.classList.add('hidden');
    });

    // Oculta el div del gráfico
    document.getElementById('graph').classList.add('hidden');

    // Muestra la tabla seleccionada
    let selectedTable = document.getElementById(tableId);
    if (selectedTable) {
        selectedTable.classList.remove('hidden');
    }
}

function showGraph(event) {
    // Prevent the default action of the anchor element
    event.preventDefault();

    // Esconde todas las tablas
    let tables = document.querySelectorAll('table');
    tables.forEach(table => {
        table.classList.add('hidden');
    });

    // Muestra el div del gráfico
    document.getElementById('graph').classList.remove('hidden');
}