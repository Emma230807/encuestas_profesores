function Validacion(event) {
    event.preventDefault();

    const input = document.getElementById("materia");
    const materia = input.value.trim();

    
    const patron = /^[A-ZÁÉÍÓÚÑ](?:[' -]?[A-ZÁÉÍÓÚÑa-záéíóúñ]+)*$/;

    if (materia === "") {
        alert("Ingrese el nombre de la materia.");
        input.focus();
        return;
    }

    if (!patron.test(materia)) {
        
        alert("El nombre debe comenzar con mayúscula y solo puede contener letras, espacios, apóstrofes y guiones.");
        input.focus();
        return;
    }

    alert("Datos validados correctamente.");
    document.getElementById("materiaFormulario").reset();
}
function editarMateria(boton){
    let fila= boton.closest("tr");
    let input= fila.querySelector(".nomMateria");
    input.dataset.original= input.value;
    input.readOnly=false;

    boton.hidden=true; 
    fila.querySelector(".btnGuardar").hidden= false; 
    fila.querySelector(".btnCancelar").hidden= false; 
}
function cancelarMateria(boton){
    let fila= boton.closest("tr");
    let input= fila.querySelector(".nomMateria");
    input.value=input.dataset.original;
    input.readOnly=true;
    fila.querySelector(".btnGuardar").hidden= true; 
    fila.querySelector(".btnEditar").hidden= false;
    boton.hidden=true;  
}
