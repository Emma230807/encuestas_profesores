function validarAsignacion(event) {
    event.preventDefault();

    const formulario = document.getElementById("asignacionFormulario");

    if (!formulario.checkValidity()) {
        formulario.reportValidity();
        return;
    }

    const profesor = document.getElementById("profesor").value;
    const grupo = document.getElementById("grupo").value;
    const materia = document.getElementById("materia").value;

    if (!profesor || !grupo || !materia) {
        alert("Seleccione un profesor, un grupo y una materia.");
        return;
    }



    alert("Profesor asignado");

    formulario.reset();

}
function editarAsignacion(boton) {

    const fila = boton.closest("tr");

    const grupo = fila.querySelector(".grupoAsig");
    const profesor = fila.querySelector(".profesorAsig");
    const materia = fila.querySelector(".materiaAsig");

    // Guardar los valores originales
    grupo.dataset.original = grupo.value;
    profesor.dataset.original = profesor.value;
    materia.dataset.original = materia.value;

    // Habilitar los campos
    grupo.disabled = false;
    profesor.disabled = false;
    materia.disabled = false;

    // Mostrar y ocultar botones
    fila.querySelector(".btnEditar").hidden = true;
    fila.querySelector(".btnGuardar").hidden = false;
    fila.querySelector(".btnCancelar").hidden = false;
}


function cancelarAsignacion(boton) {

    const fila = boton.closest("tr");

    const grupo = fila.querySelector(".grupoAsig");
    const profesor = fila.querySelector(".profesorAsig");
    const materia = fila.querySelector(".materiaAsig");

    // Recuperar los valores originales
    grupo.value = grupo.dataset.original;
    profesor.value = profesor.dataset.original;
    materia.value = materia.dataset.original;

    // Deshabilitar los campos
    grupo.disabled = true;
    profesor.disabled = true;
    materia.disabled = true;

    // Mostrar y ocultar botones
    fila.querySelector(".btnEditar").hidden = false;
    fila.querySelector(".btnGuardar").hidden = true;
    fila.querySelector(".btnCancelar").hidden = true;
}
