function editarGrupo(boton){
    let fila=boton.closest("tr");
    let input= fila.querySelector(".grupo");
    input.dataset.original= input.value;
    input.readOnly=false;
    boton.hidden=true; 
    fila.querySelector(".btnGuardar").hidden= false; 
    fila.querySelector(".btnCancelar").hidden= false; 
}
function cancelarGrupo(boton){
    let fila= boton.closest("tr");
    let input= fila.querySelector(".grupo");
    input.value=input.dataset.original;
    input.readOnly=true;
    fila.querySelector(".btnGuardar").hidden= true; 
    fila.querySelector(".btnEditar").hidden= false;
    boton.hidden=true;  
}