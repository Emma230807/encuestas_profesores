
function validarProfesor(event) {
    event.preventDefault();

    const formulario = document.getElementById("profesorFormulario");

    if (!formulario.checkValidity()) {
        formulario.reportValidity();
        return;
    }

    const clave = document.getElementById("clave").value.trim();
    const nombre = document.getElementById("nombre").value.trim();
    const apellidoPaterno = document.getElementById("apellidoPaterno").value.trim();
    const apellidoMaterno = document.getElementById("apellidoMaterno").value.trim();
    const correo = document.getElementById("correo").value.trim();

    const patronNombre = /^[A-Za-zÁÉÍÓÚáéíóúÑñÜü]+([ '-][A-Za-zÁÉÍÓÚáéíóúÑñÜü]+)*$/;

   if (!/^\d{1,20}$/.test(clave)) {
    alert("El código de profesor solo puede contener números.");
    return;
}

    if (!patronNombre.test(nombre)) {
        alert("Ingrese un nombre válido.");
        return;
    }

    if (!patronNombre.test(apellidoPaterno)) {
        alert("Ingrese un apellido paterno válido.");
        return;
    }

    if (!patronNombre.test(apellidoMaterno)) {
        alert("Ingrese un apellido materno válido.");
        return;
    }

    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(correo)) {
        alert("Ingrese un correo electrónico válido.");
        return;
    }

    alert("Datos validados correctamente.");

    formulario.reset();
}
function editarProfesor(boton){
    let fila = boton.closest("tr");
    let inputs = fila.querySelectorAll(".profesor");

    for(let i = 0; i < inputs.length; i++){
        inputs[i].dataset.original = inputs[i].value;
        inputs[i].readOnly = false;
    }

    boton.hidden = true;
    fila.querySelector(".btnGuardar").hidden = false;
    fila.querySelector(".btnCancelar").hidden = false;
}
function cancelarProfesor(boton){
    let fila = boton.closest("tr");
    let inputs = fila.querySelectorAll(".profesor");

    for(let i = 0; i < inputs.length; i++){
        inputs[i].value = inputs[i].dataset.original;
        inputs[i].readOnly = true;
    }

    fila.querySelector(".btnGuardar").hidden = true;
    fila.querySelector(".btnEditar").hidden = false;
    boton.hidden = true;
}
