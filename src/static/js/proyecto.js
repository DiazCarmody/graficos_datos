// Importar la biblioteca de Python
const python = require('python');

// Conectar a la base de datos
const db = python.connect('database.db');

// Crear una función para obtener los usuarios
function getUsers() {
    const users = db.execute('SELECT * FROM users');
    const usersList = document.getElementById('users-list');

    users.forEach((user) => {
        const userListItem = document.createElement('li');
        userListItem.textContent = user.name + ' - ' + user.email;
        usersList.appendChild(userListItem);
    });
}

// Llamar a la función para obtener los usuarios cuando se cargue la página
getUsers();