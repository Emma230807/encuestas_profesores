
function validarSesion(event) {
    event.preventDefault();

    const formulario = document.getElementById("sesionFormulario");

    if (!formulario.checkValidity()) {
        formulario.reportValidity();
        return;
    }

    const grupo = document.getElementById("grupo").value;
    const fecha = document.getElementById("fecha").value;
    const horaInicio = document.getElementById("horaInicio").value;
    const horaFin = document.getElementById("horaFin").value;

    const hoy = new Date();
    const anio = hoy.getFullYear();
    const mes = String(hoy.getMonth() + 1).padStart(2, "0");
    const dia = String(hoy.getDate()).padStart(2, "0");
    const fechaActual = `${anio}-${mes}-${dia}`;

    if (!grupo) {
        alert("Seleccione un grupo.");
        return;
    }

    if (fecha < fechaActual) {
        alert("La fecha no puede ser anterior a la fecha actual.");
        return;
    }

    if (horaFin <= horaInicio) {
        alert("La hora de fin debe ser posterior a la hora de inicio.");
        return;
    }

    alert("Datos validados correctamente.");

    formulario.reset();
}
function editarSesion(boton){
    let fila = boton.closest("tr");
    let inputs = fila.querySelectorAll(".sesiones");
    let select = fila.querySelector(".grupoSesion");

    // Guardar los valores originales y habilitar los inputs
    for(let i = 0; i < inputs.length; i++){
        inputs[i].dataset.original = inputs[i].value;
        inputs[i].readOnly = false;
    }

    // Guardar el grupo original y habilitar el select
    select.dataset.original = select.value;
    select.disabled = false;

    // Ocultar Editar y mostrar Guardar y Cancelar
    boton.hidden = true;
    fila.querySelector(".btnGuardar").hidden = false;
    fila.querySelector(".btnCancelar").hidden = false;
}

function cancelarSesion(boton){
    let fila = boton.closest("tr");
    let inputs = fila.querySelectorAll(".sesiones");
    let select = fila.querySelector(".grupoSesion");

    // Recuperar los valores originales y bloquear los inputs
    for(let i = 0; i < inputs.length; i++){
        inputs[i].value = inputs[i].dataset.original;
        inputs[i].readOnly = true;
    }

    // Recuperar el grupo original y bloquear el select
    select.value = select.dataset.original;
    select.disabled = true;

    // Ocultar Guardar y Cancelar y mostrar Editar
    fila.querySelector(".btnGuardar").hidden = true;
    fila.querySelector(".btnEditar").hidden = false;
    boton.hidden = true;
}
