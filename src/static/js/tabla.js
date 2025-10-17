function toggleTable(tableId) {
    const tables = document.querySelectorAll('.table-section');
    tables.forEach(table => {
        if (table.id === tableId) {
            table.style.display = table.style.display === 'block' ? 'none' : 'block';
        } else {
            table.style.display = 'none';
        }
    });
}

function openModal(modalId) {
    document.getElementById(modalId).style.display = 'flex';
}

function closeModal(modalId) {
    document.getElementById(modalId).style.display = 'none';
}

function addRow(event, tableId) {
    event.preventDefault();
    const form = event.target;
    const table = document.querySelector(`#${tableId} tbody`);
    const newRow = document.createElement('tr');

    Array.from(form.elements).forEach(element => {
        if (element.tagName === 'INPUT') {
            const newCell = document.createElement('td');
            newCell.textContent = element.value;
            newRow.appendChild(newCell);
        }
    });

    table.appendChild(newRow);
    form.reset();
    closeModal(form.parentElement.parentElement.id);
}
let currentRowActualizaciones;
let currentRowAreas;
let currentRowAutenticacion;
let currentRowRelaciones;
let currentRowSistemas;
let currentRowSistemasWebServices;
let currentRowWebSistemas;

// Funciones para abrir el modal y rellenar los campos con los datos de la fila actual

function openModalActualizaciones(button) {
    currentRowActualizaciones = button.parentNode.parentNode;
    const modal = document.getElementById('modal-actualizaciones');
    
    // Rellenar los campos del modal con los datos de la fila seleccionada
    modal.querySelector('input[name="actualizacion_fecha"]').value = currentRowActualizaciones.cells[1].innerText;
    modal.querySelector('input[name="actualizacion_id_sistema"]').value = currentRowActualizaciones.cells[2].innerText;
    modal.querySelector('input[name="actualizacion_version_anterior"]').value = currentRowActualizaciones.cells[3].innerText;
    modal.querySelector('input[name="actualizacion_version_nueva"]').value = currentRowActualizaciones.cells[4].innerText;
    
    // Mostrar el modal
    modal.style.display = "flex";
}

function openModalAreas(button) {
    currentRowAreas = button.parentNode.parentNode;
    const modal = document.getElementById('modal-areas');
    
    modal.querySelector('input[name="area_nombre"]').value = currentRowAreas.cells[1].innerText;
    modal.querySelector('input[name="area_responsable"]').value = currentRowAreas.cells[2].innerText;

    modal.style.display = "flex";
}

function openModalAutenticacion(button) {
    currentRowAutenticacion = button.parentNode.parentNode;
    const modal = document.getElementById('modal-autenticacion');
    
    modal.querySelector('input[name="usuario"]').value = currentRowAutenticacion.cells[1].innerText;

    modal.style.display = "flex";
}

function openModalRelaciones(button) {
    currentRowRelaciones = button.parentNode.parentNode;
    const modal = document.getElementById('modal-relaciones');
    
    modal.querySelector('input[name="number"]').value = currentRowRelaciones.cells[1].innerText;
    modal.querySelector('input[name="nombre"]').value = currentRowRelaciones.cells[2].innerText;
    modal.querySelector('input[name="nombre2"]').value = currentRowRelaciones.cells[3].innerText;
    modal.querySelector('input[name="number2"]').value = currentRowRelaciones.cells[4].innerText;
    modal.querySelector('input[name="nombre3"]').value = currentRowRelaciones.cells[5].innerText;
    modal.querySelector('input[name="number3"]').value = currentRowRelaciones.cells[6].innerText;

    modal.style.display = "flex";
}

function openModalSistemas(button) {
    currentRowSistemas = button.parentNode.parentNode;
    const modal = document.getElementById('modal-sistemas');
    
    modal.querySelector('input[name="nombre"]').value = currentRowSistemas.cells[1].innerText;
    modal.querySelector('input[name="number"]').value = currentRowSistemas.cells[2].innerText;
    modal.querySelector('input[name="nombre2"]').value = currentRowSistemas.cells[3].innerText;
    modal.querySelector('input[name="nombre3"]').value = currentRowSistemas.cells[4].innerText;
    modal.querySelector('input[name="nombre4"]').value = currentRowSistemas.cells[5].innerText;
    modal.querySelector('input[name="nombre5"]').value = currentRowSistemas.cells[6].innerText;
    modal.querySelector('input[name="number2"]').value = currentRowSistemas.cells[7].innerText;
    modal.querySelector('input[name="nombre6"]').value = currentRowSistemas.cells[8].innerText;
    modal.querySelector('input[name="nombre7"]').value = currentRowSistemas.cells[9].innerText;
    modal.querySelector('input[name="nombre8"]').value = currentRowSistemas.cells[10].innerText;
    modal.querySelector('input[name="number3"]').value = currentRowSistemas.cells[11].innerText;
    modal.querySelector('input[name="nombre9"]').value = currentRowSistemas.cells[12].innerText;

    modal.style.display = "flex";
}

function openModalSistemasWebServices(button) {
    currentRowSistemasWebServices = button.parentNode.parentNode;
    const modal = document.getElementById('modal-sistemas-web-services');
    
    modal.querySelector('input[name="nombre"]').value = currentRowSistemasWebServices.cells[1].innerText;
    modal.querySelector('input[name="nombre2"]').value = currentRowSistemasWebServices.cells[2].innerText;

    modal.style.display = "flex";
}

function openModalWebSistemas(button) {
    currentRowWebSistemas = button.parentNode.parentNode;
    const modal = document.getElementById('modal-web-sistemas');
    
    modal.querySelector('input[name="nombre"]').value = currentRowWebSistemas.cells[1].innerText;
    modal.querySelector('input[name="nombre2"]').value = currentRowWebSistemas.cells[2].innerText;

    modal.style.display = "flex";
}

// Funciones para cerrar el modal

function closeModalActualizaciones() {
    document.getElementById('modal-actualizaciones').style.display = "none";
}

function closeModalAreas() {
    document.getElementById('modal-areas').style.display = "none";
}

function closeModalAutenticacion() {
    document.getElementById('modal-autenticacion').style.display = "none";
}
function closeModalRelaciones() {
    document.getElementById('modal-relaciones').style.display = "none";
}
function closeModalSistemas() {
    document.getElementById('modal-sistemas').style.display = "none";
}
function closeModalSistemasWebServices() {
    document.getElementById('modal-sistemas-web-services').style.display = "none";
}
function closeModalWebSistemas() {
    document.getElementById('modal-web-sistemas').style.display = "none";
}

// Otras funciones (deleteRow, openModal, closeModal) se mantienen igual
function confirmDeleteRow(button) {
    const row = button.closest('tr');
    const confirmDelete = confirm('¿Estás seguro de eliminar esta fila?');
    
    if (confirmDelete) {
        deleteRow(row);
    }
}
