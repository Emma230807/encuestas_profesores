from flask import Flask, request, redirect, url_for,flash,session
from flask import render_template
import smtplib
import ssl
from email.message import EmailMessage
import correo_config

app = Flask(__name__)

app.secret_key = "clave_encuestas"

import mssql_python
from datetime import date, time
from flask import redirect, url_for

import io
from xml.sax.saxutils import escape
from flask import send_file, abort
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.graphics.shapes import Drawing, String
from reportlab.graphics.charts.barcharts import VerticalBarChart


cadenaConexion=(
    "Server=localhost;"
    "Database=BD_Encuestas;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)
def get_conexion():
    return mssql_python.connect(cadenaConexion)

@app.route("/seap")
def Inicio():
    return render_template("index.html")

@app.route("/inicioS1")
def inicioS1():
    return render_template("bienvenido.html")

#---------------Grupos
@app.route("/seap/agregarGrupo")
def agregarGrupo():
    return render_template("Grupo/agregarGrupo.html")
@app.route("/seap/guardarGrupo",methods=['POST'])
def guardarGrupo():
    cveGru=request.form.get('cveGru','')
    numAlumnos=request.form.get('numAlu','')
    mensaje=""
    conexion=get_conexion()
    cursor=conexion.cursor()
    cursor.execute("Select * from Grupos where cveGru=?",(cveGru,))
    clave=cursor.fetchone()
    if cveGru=="" or numAlumnos=="":
        mensaje="No debe de haber campos vacios"
    elif len(cveGru)!=7:
        mensaje="La clave debe tener 7 caracteres"
    elif not numAlumnos.isdigit():
        mensaje="La cantidad de alumnos solo debe contener numeros"
    elif int(numAlumnos)<1 or int(numAlumnos)>99:
        mensaje="La cantidad de alumnos debe estar entre 1 y 99"
    elif clave is None:
        cursor.execute("Insert into Grupos(cveGru,numAlumnos) values(?,?)",(cveGru,int(numAlumnos)))
        conexion.commit()
        mensaje="Grupo agregado exitosamente"
    else:
        mensaje="Clave repetida intenta otra"
    cursor.close()
    conexion.close()
    return render_template("Grupo/agregarGrupo.html",mensaje=mensaje)   

@app.route("/seap/gestionGrupos")
def gestionGrupos():
    conexion=get_conexion()
    cursor=conexion.cursor()
    cursor.execute("Select * from Grupos")
    grupos=cursor.fetchall()
    cursor.close()
    conexion.close()
    return render_template("Grupo/gestionGrupos.html",grupos=grupos)
@app.route("/seap/actualizarGrupo", methods=['POST'])
def actualizarGrupo():
    cveGru=request.form.get('cveGru','')
    numAlumnos=request.form.get('numAlu','')

    conexion=get_conexion()
    cursor=conexion.cursor()

    if cveGru=="" or numAlumnos=="":
        mensaje="El campo no puede estar vacio"

    elif not numAlumnos.isdigit():
        mensaje="El campo solo debe contener numeros"

    elif int(numAlumnos)<1 or int(numAlumnos)>99:
        mensaje="La cantidad de alumnos debe estar entre 1 y 99"

    else:
        numAlumnos=int(numAlumnos)
        cursor.execute("Update Grupos set numAlumnos=? where cveGru=?",(numAlumnos,cveGru,))
        conexion.commit()
        mensaje="Grupo actualizado correctamente"

    cursor.execute("Select * from Grupos")
    grupos=cursor.fetchall()

    cursor.close()
    conexion.close()

    return render_template("Grupo/gestionGrupos.html",grupos=grupos,mensaje=mensaje) 

@app.route("/seap/eliminarGrupo", methods=['POST'])
def eliminarGrupo():
    cveGru=request.form.get('cveGru')
    conexion=get_conexion()
    cursor=conexion.cursor()
    cursor.execute("Select cveGru from Sesiones where cveGru=?",(cveGru,))
    existeS=cursor.fetchone()
    cursor.execute("Select cveGru from Asigna where cveGru=?",(cveGru,))
    existeA=cursor.fetchone()
    if(existeS is None and existeA is None):
        cursor.execute("Delete from Grupos where cveGru=?",(cveGru,))
        conexion.commit()
        mensaje="Grupo elimando correctamente"
    elif existeS is not None:
        mensaje="Existe una relacion del grupo con una sesion, Elimina esa sesion para poder eliminar este grupo"
    else:
         mensaje="Existe una relacion del grupo con una asignacion, Elimina esa asignacion para poder eliminar este grupo"   

    cursor.execute("Select * from Grupos")
    grupos=cursor.fetchall()
    cursor.close()
    conexion.close()
    return render_template("Grupo/gestionGrupos.html",grupos=grupos,mensaje=mensaje)



#---------------Profesor
@app.route("/seap/agregarProfesor")
def agregarProfesor():
    return render_template("Profesor/agregarProfesor.html")


@app.route("/seap/guardarPro",methods=['POST'])
def guardarPro():
    cvePro=request.form.get('clave','')
    nomPro=request.form.get('nombre','')
    apPaterno=request.form.get('apellidoPaterno','')
    apMaterno=request.form.get('apellidoMaterno','')
    correo=request.form.get('correo','')
    mensaje=""

    if cvePro=="" or nomPro=="" or apPaterno=="" or apMaterno=="" or correo=="":
        mensaje="No puede haber campos vacios"
    elif  not cvePro.isdigit():
        mensaje="La clave solo debe contener numeros"
    else:
        conexion=get_conexion()
        cursor=conexion.cursor()

        cursor.execute("Select * from Profesor where cvePro=?",(cvePro,))
        clave=cursor.fetchone()

        if clave is None:
            cursor.execute("Insert into Profesor(cvePro,nomPro,apPaterno,apMaterno,correo) values(?,?,?,?,?)",(cvePro,nomPro,apPaterno,apMaterno,correo))
            conexion.commit()
            mensaje="Profesor agregado correctamente"
        else:
            mensaje="Clave repetida intenta otra"

        cursor.close()
        conexion.close()

    return render_template("Profesor/agregarProfesor.html",mensaje=mensaje)  


@app.route("/seap/gestionProfesores")
def gestionProfesores():
    conexion=get_conexion()
    cursor=conexion.cursor()
    cursor.execute("Select cvePro,nomPro,apPaterno,apMaterno, correo from Profesor")
    profesores=cursor.fetchall()
    cursor.close()
    conexion.close()
    return render_template("Profesor/gestionProfesores.html",profesores=profesores)

@app.route("/seap/actualizarPro",methods=['POST'])
def actualizarPro():
    cvePro=request.form.get('cvePro','')
    nomPro=request.form.get('nomPro','')
    apPaterno=request.form.get('apPaterno','')
    apMaterno=request.form.get('apMaterno','')
    correo=request.form.get('correo','')

    conexion=get_conexion()
    cursor=conexion.cursor()

    if nomPro=="" or apPaterno=="" or apMaterno=="" or correo=="":
        mensaje="No puede haber campos vacios"

    elif not cvePro.isdigit():
        mensaje="La clave solo debe contener numeros"

    else:
        cursor.execute("Update Profesor set nomPro=?,apPaterno=?,apMaterno=?,correo=? where cvePro=?",(nomPro,apPaterno,apMaterno,correo,cvePro))
        conexion.commit()
        mensaje="Profesor actualizado correctamente"

    cursor.execute("Select cvePro,nomPro,apPaterno,apMaterno,correo from Profesor")
    profesores=cursor.fetchall()

    cursor.close()
    conexion.close()

    return render_template("Profesor/gestionProfesores.html",profesores=profesores,mensaje=mensaje)
@app.route("/seap/eliminarPro", methods=['POST'])
def eliminarPro():
    cvePro=request.form.get('cvePro')
    conexion=get_conexion()
    cursor=conexion.cursor()
    cursor.execute("Select cvePro from Asigna where cvePro=?",(cvePro,))
    existeA=cursor.fetchone()
    if existeA is None:
        cursor.execute("Delete from Profesor where cvePro=?",(cvePro,))
        conexion.commit()
        mensaje="Profesor eliminado" 
    else: 
        mensaje="Existe una relacion del Profesor con asignacion, elimina esa asignacion para poder eliminar al profesor"
    cursor.execute("Select cvePro,nomPro,apPaterno,apMaterno,correo from Profesor")
    profesores=cursor.fetchall()
    cursor.close()
    conexion.close()
    return render_template("Profesor/gestionProfesores.html",profesores=profesores,mensaje=mensaje)

    
#---------------Materia
@app.route("/seap/agregarMateria")
def agregarMateria():
    return render_template("Materia/agregarMateria.html")
@app.route("/seap/guardarMat",methods=['POST'])
def guardarMat():
    nomMat=request.form.get('materia','')

    if nomMat=="":
        mensaje="El nombre no puede estar vacio"
    else:
        conexion=get_conexion()
        cursor=conexion.cursor()

        cursor.execute("Insert into Materia(nomMat) values(?)",(nomMat,))
        conexion.commit()
        mensaje="Materia agregada correctamente"

        cursor.close()
        conexion.close()

    return render_template("Materia/agregarMateria.html",mensaje=mensaje)

@app.route("/seap/gestionMaterias")
def gestionMaterias():
    conexion=get_conexion()
    cursor=conexion.cursor()
    cursor.execute("Select * from Materia")
    materias=cursor.fetchall()
    cursor.close()
    conexion.close()
    return render_template("Materia/gestionMaterias.html",materias=materias)

@app.route("/seap/actualizarMateria",methods=['POST'])
def actualizarMateria():
    cveMat=request.form.get('cveMat')
    nomMat=request.form.get('nomMateria')
    conexion=get_conexion()
    cursor=conexion.cursor()
    if nomMat=="":
        mensaje = "El nombre de la materia no puede estar vacio"
    else:
        cursor.execute("Update Materia set nomMat=? where cveMat=?",(nomMat,cveMat,))
        conexion.commit() 
        mensaje = "Materia actualizada correctamente"   
    cursor.execute("Select * from Materia")
    materias=cursor.fetchall()
    cursor.close()
    conexion.close()
    return render_template("Materia/gestionMaterias.html",materias=materias,mensaje=mensaje)

@app.route("/seap/eliminarMateria", methods=['POST'])
def eliminarMateria():
    cveMat = request.form.get('cveMat')
    conexion = get_conexion()
    cursor = conexion.cursor()
    cursor.execute("Select cveMat from Asigna where cveMat=?",(cveMat,))
    existeA=cursor.fetchone()
    if existeA is None:
        cursor.execute("DELETE FROM Materia WHERE cveMat=?", (cveMat,))
        conexion.commit()
        mensaje = "Materia eliminada correctamente"
    else:
        mensaje="Existe una relacion de la materia con asignacion elimina ese registro para eliminar esta materia "    
    
    cursor.execute("SELECT * FROM Materia")
    materias = cursor.fetchall()
    cursor.close()
    conexion.close()
    return render_template("Materia/gestionMaterias.html",materias=materias, mensaje=mensaje)



#---------------Asignacion
@app.route("/seap/agregarAsignacion")
def agregarAsignacion():
    conexion=get_conexion()
    cursor=conexion.cursor()
    cursor.execute("Select cvePro, CONCAT(nomPro, ' ', apPaterno, ' ', apMaterno) AS nombreCompleto from Profesor")
    profesores=cursor.fetchall()
    cursor.execute("Select cveGru from Grupos")
    grupos=cursor.fetchall()
    cursor.execute("Select * from Materia")
    materias=cursor.fetchall()
    cursor.close()
    conexion.close()
    return render_template("Asignacion/agregarAsignacion.html",profesores=profesores,grupos=grupos,materias=materias)
@app.route("/seap/guardarAsig", methods=['POST'])
def guardarAsig():
    cvePro=request.form.get('profesor')
    cveGru=request.form.get('grupo')
    cveMat=request.form.get('materia')
    conexion=get_conexion()
    cursor=conexion.cursor()
    cursor.execute("Select cvePro, CONCAT(nomPro, ' ', apPaterno, ' ', apMaterno) AS nombreCompleto from Profesor")
    profesores=cursor.fetchall()
    cursor.execute("Select cveGru from Grupos")
    grupos=cursor.fetchall()
    cursor.execute("Select * from Materia")
    materias=cursor.fetchall()


    try:
        cursor.execute("INSERT INTO Asigna(cveGru,cveMat,cvePro) VALUES(?,?,?)",(cveGru, cveMat, cvePro))
        conexion.commit()
        mensaje="Datos guardados correctamente"
    except Exception as e:
        conexion.rollback()
        
        if "UQ_Asigna" in str(e):
            mensaje = "La asignación ya existe"
        else:
            print(e)

    cursor.close()
    conexion.close()
    return render_template("Asignacion/agregarAsignacion.html",mensaje=mensaje,profesores=profesores,grupos=grupos,materias=materias)

@app.route("/seap/gestionAsignacion")
def gestionAsignacion(mensaje=""):
    conexion=get_conexion()
    cursor=conexion.cursor()

    cursor.execute("Select cveGru from Grupos")
    grupos=cursor.fetchall()

    cursor.execute("Select cvePro,nomPro,apPaterno,apMaterno from Profesor")
    profesores=cursor.fetchall()

    cursor.execute("Select cveMat,nomMat from Materia")
    materias=cursor.fetchall()

    cursor.execute("Select cveAsignacion,cveGru,cvePro,cveMat from Asigna")
    asignaciones=cursor.fetchall()

    cursor.close()
    conexion.close()

    return render_template("Asignacion/gestionAsignacion.html",
                           asignaciones=asignaciones,
                           grupos=grupos,
                           profesores=profesores,
                           materias=materias,
                           mensaje=mensaje)

@app.route("/seap/actualizarAsig", methods=['POST'])
def actualizarAsig():
    cveAsignacion=request.form.get('cveAsignacion','')
    cvePro=request.form.get('profesor','')
    cveGru=request.form.get('grupo','')
    cveMat=request.form.get('materia','')

    conexion=get_conexion()
    cursor=conexion.cursor()

    if cveAsignacion=="" or cvePro=="" or cveGru=="" or cveMat=="":
        mensaje="No puede haber campos vacios"
    else:
        cursor.execute("UPDATE Asigna SET cvePro=?, cveGru=?, cveMat=? WHERE cveAsignacion=?",
                       (cvePro,cveGru,cveMat,cveAsignacion))
        conexion.commit()
        mensaje="Asignacion actualizada correctamente"

    cursor.close()
    conexion.close()

    return gestionAsignacion(mensaje)

@app.route("/seap/eliminarAsig", methods=['POST'])
def eliminarAsig():
    cveAsignacion=request.form.get('cveAsignacion')
    conexion=get_conexion()
    cursor=conexion.cursor()

    cursor.execute("Select cveAsignacion from Evaluacion where cveAsignacion=?",(cveAsignacion,))
    existeE=cursor.fetchone()

    if existeE is None:
        cursor.execute("Delete from Asigna where cveAsignacion=?",(cveAsignacion,))
        conexion.commit()
        mensaje="Asignacion eliminada correctamente"
    else:
        mensaje="Existe una relacion de la asignacion con una evaluacion, elimina esa evaluacion para poder eliminar esta asignacion"

    cursor.close()
    conexion.close()

    return gestionAsignacion(mensaje)
#---------------Pregunta
@app.route("/seap/agregarPregunta")
def agregarPregunta():
    return render_template("Pregunta/agregarPregunta.html")
@app.route("/seap/guardarPre", methods=['POST'])
def guardarPre():
    pregunta=request.form.get('pregunta')
    if pregunta=="":
        mensaje="La pregunta no puede estar vacia"
    else:
         conexion=get_conexion()
         cursor=conexion.cursor()
         cursor.execute("Insert into Pregunta(pregunta) values(?)",(pregunta,))
         conexion.commit()
         mensaje="Pregunta agregada correctamente"
         cursor.close()
         conexion.close()
    return render_template("Pregunta/agregarPregunta.html",mensaje=mensaje)

   


@app.route("/seap/gestionPreguntas")
def gestionPreguntas():
    conexion=get_conexion()
    cursor=conexion.cursor()
    cursor.execute("Select * from Pregunta")
    preguntas=cursor.fetchall()
    cursor.close()
    conexion.close()
    return render_template("Pregunta/gestionPreguntas.html",preguntas=preguntas)

@app.route("/seap/actualizarPre",methods=['POST'])
def actualizarPre():
    cvePre=request.form.get('cvePre')
    pregunta=request.form.get('pregunta')
    conexion=get_conexion()
    cursor=conexion.cursor()
    if pregunta=="":
        mensaje="Llena el campo por favor"
    else:
        cursor.execute("Update Pregunta set pregunta=? where cvePre=?",(pregunta,cvePre,))
        conexion.commit()
        mensaje="Datos actualizados correctamente"
    cursor.execute("Select * from Pregunta")
    preguntas=cursor.fetchall()
    cursor.close()
    conexion.close()
    return render_template("Pregunta/gestionPreguntas.html",preguntas=preguntas,mensaje=mensaje)

@app.route("/seap/eliminarPre", methods=['POST'])
def eliminarPre():
    cvePre=request.form.get('cvePre')
    conexion=get_conexion()
    cursor=conexion.cursor()

    cursor.execute("Select cvePre from Detalle_Respuesta where cvePre=?",(cvePre,))
    existeR=cursor.fetchone()

    if existeR is None:
        cursor.execute("Delete from Pregunta where cvePre=?",(cvePre,))
        conexion.commit()
        mensaje="Pregunta eliminada correctamente"
    else:
        mensaje="Existe una relacion de la pregunta con una respuesta, elimina esa respuesta para poder eliminar la pregunta"

    cursor.execute("Select * from Pregunta")
    preguntas=cursor.fetchall()

    cursor.close()
    conexion.close()

    return render_template("Pregunta/gestionPreguntas.html",preguntas=preguntas,mensaje=mensaje)
    


#---------------Sesion
@app.route("/seap/agregarSesion")
def agregarSesion():
    conexion=get_conexion()
    cursor=conexion.cursor()
    cursor.execute("Select * from Grupos")
    grupos=cursor.fetchall()
    cursor.close()
    conexion.close()
    return render_template("Sesion/agregarSesion.html",grupos=grupos)

@app.route("/seap/guardarSesion", methods=['POST'])
def guardarSesion():
    cveGru=request.form.get('grupo','')
    fecha=request.form.get('fecha','')
    horaInicio=request.form.get('horaInicio','')
    horaFin=request.form.get('horaFin','')

    mensaje=""
    conexion=get_conexion()
    cursor=conexion.cursor()

    cursor.execute("Select * from Grupos")
    grupos=cursor.fetchall()

    if cveGru=="" or fecha=="" or horaInicio=="" or horaFin=="":
        mensaje="No puede haber campos vacios"
    else:
        fecha=date.fromisoformat(fecha)
        horaInicio=time.fromisoformat(horaInicio)
        horaFin=time.fromisoformat(horaFin)

        if horaInicio>=horaFin:
            mensaje="La hora de inicio debe ser menor que la hora de fin"
        else:
            cursor.execute("Insert into Sesiones(cveGru,fecha,horaInicio,horaFin) values(?,?,?,?)",(cveGru,fecha,horaInicio,horaFin))
            conexion.commit()
            mensaje="Sesion registrada correctamente"

    cursor.close()
    conexion.close()

    return render_template("Sesion/agregarSesion.html",mensaje=mensaje,grupos=grupos)
        

@app.route("/seap/gestionSesion")
def gestionSesion():
    conexion=get_conexion()
    cursor=conexion.cursor()
    cursor.execute("Select * from Grupos")
    grupos=cursor.fetchall()
    cursor.execute("SELECT cveSesion,cveGru, CONVERT(VARCHAR(10), fecha, 23) AS fecha, CONVERT(VARCHAR(5), horaInicio, 108) AS horaInicio,CONVERT(VARCHAR(5), horaFin, 108) AS horaFin FROM Sesiones;")
    sesiones=cursor.fetchall()
    cursor.close()
    conexion.close()   
    return render_template("Sesion/gestionSesion.html",grupos=grupos,sesiones=sesiones)

@app.route("/seap/actualizarRegistro", methods=['POST'])
def actualizarRegistro():
    cveSesion = request.form.get('cveSesion')
    cveGru = request.form.get('grupo')
    fecha = request.form.get('fecha')
    horaInicio = request.form.get('horaInicio')
    horaFin = request.form.get('horaFin')

    conexion = get_conexion()
    cursor = conexion.cursor()

    if cveSesion == "" or cveGru == "" or fecha == "" or horaInicio == "" or horaFin == "":
        mensaje = "No puede haber campos vacios"
    else:
        fecha = date.fromisoformat(fecha)
        horaInicio = time.fromisoformat(horaInicio)
        horaFin = time.fromisoformat(horaFin)

        if horaInicio >= horaFin:
            mensaje = "La hora de inicio debe ser menor que la hora de fin"
        else:
            cursor.execute("UPDATE Sesiones SET cveGru=?, fecha=?, horaInicio=?, horaFin=? WHERE cveSesion=?",
                           (cveGru, fecha, horaInicio, horaFin, cveSesion))
            conexion.commit()
            mensaje = "Sesion actualizada correctamente"

    cursor.execute("SELECT * FROM Grupos")
    grupos = cursor.fetchall()

    cursor.execute("SELECT cveSesion, cveGru, CONVERT(VARCHAR(10), fecha, 23) AS fecha, CONVERT(VARCHAR(5), horaInicio, 108) AS horaInicio, CONVERT(VARCHAR(5), horaFin, 108) AS horaFin FROM Sesiones")
    sesiones = cursor.fetchall()

    cursor.close()
    conexion.close()

    return render_template("Sesion/gestionSesion.html", grupos=grupos, sesiones=sesiones, mensaje=mensaje)

@app.route("/seap/eliminarSesion", methods=['POST'])
def eliminarSesion():
    cveSesion=request.form.get('cveSesion','')

    conexion=get_conexion()
    cursor=conexion.cursor()

    cursor.execute("Select cveSesion from Evaluacion where cveSesion=?",(cveSesion,))
    existeE=cursor.fetchone()

    if cveSesion=="":
        mensaje="La clave de la sesion no puede estar vacia"

    elif existeE is None:
        cursor.execute("Delete from Sesiones where cveSesion=?",(cveSesion,))
        conexion.commit()
        mensaje="Sesion eliminada correctamente"

    else:
        mensaje="Existe una relacion de la sesion con una evaluacion, elimina esa evaluacion para poder eliminar la sesion"

    cursor.execute("Select * from Grupos")
    grupos=cursor.fetchall()

    cursor.execute("SELECT cveSesion, cveGru, CONVERT(VARCHAR(10), fecha, 23) AS fecha, CONVERT(VARCHAR(5), horaInicio, 108) AS horaInicio, CONVERT(VARCHAR(5), horaFin, 108) AS horaFin FROM Sesiones")
    sesiones=cursor.fetchall()

    cursor.close()
    conexion.close()

    return render_template("Sesion/gestionSesion.html",grupos=grupos,sesiones=sesiones,mensaje=mensaje)

#---------------Reporte
@app.route("/seap/generarReporte")
def generarReporte(mensaje=""):
    conexion=get_conexion()
    cursor=conexion.cursor()
    cursor.execute("Select cveGru from Grupos")
    grupos=cursor.fetchall()
    cursor.execute("Select cvePro, CONCAT(nomPro,' ',apPaterno,' ',apMaterno) as nombreCompleto from Profesor")
    profesores=cursor.fetchall()
    cursor.execute("Select cveMat, nomMat from Materia")
    materias=cursor.fetchall()
    cursor.close()
    conexion.close()
    return render_template("Reporte/generarReporte.html",grupos=grupos,profesores=profesores,materias=materias,mensaje=mensaje)

@app.route("/seap/reportePDF")
def reportePDF():
    grupo=request.args.get('grupo')
    profesor=request.args.get('profesor')
    materia=request.args.get('materia')
    if not (grupo and profesor and materia):
        abort(400)
    datos=obtener_datos_reporte(grupo,profesor,materia)
    pdf=construir_pdf(datos)
    return send_file(pdf,mimetype="application/pdf",download_name="reporte_%s.pdf" % grupo)

def enviar_correo(destino, asunto, cuerpo, pdf_bytes, nombre_pdf):
    msg = EmailMessage()
    msg["From"] = correo_config.REMITENTE
    msg["To"] = destino
    msg["Subject"] = asunto
    msg.set_content(cuerpo)
    msg.add_attachment(pdf_bytes, maintype="application", subtype="pdf", filename=nombre_pdf)

    contexto = ssl.create_default_context()
    with smtplib.SMTP_SSL(correo_config.SERVIDOR, correo_config.PUERTO, context=contexto) as servidor:
        servidor.login(correo_config.REMITENTE, correo_config.CLAVE)
        servidor.send_message(msg)

@app.route("/seap/enviarReporte", methods=['POST'])
def enviarReporte():
    grupo=request.form.get('grupo','')
    profesor=request.form.get('profesor','')
    materia=request.form.get('materia','')

    if grupo=="" or profesor=="" or materia=="":
        return generarReporte("Selecciona grupo, profesor y materia")

    conexion=get_conexion()
    cursor=conexion.cursor()
    cursor.execute("Select correo from Profesor where cvePro=?",(profesor,))
    fila=cursor.fetchone()
    cursor.close()
    conexion.close()

    if fila is None or not fila[0]:
        return generarReporte("El profesor no tiene un correo registrado")

    datos=obtener_datos_reporte(grupo,profesor,materia)
    if not datos["alumnos"]:
        return generarReporte("Todavia no hay evaluaciones registradas para esta asignacion")

    pdf=construir_pdf(datos).getvalue()
    cuerpo=("Estimado(a) %s:\n\n"
            "Se adjunta el reporte de evaluacion de la materia %s del grupo %s.\n\n"
            "Universidad Tecnologica del Norte de Guanajuato"
            % (datos["profesor"],datos["materia"],grupo))

    try:
        enviar_correo(fila[0],"Reporte de evaluacion - %s" % datos["materia"],cuerpo,pdf,"reporte_%s.pdf" % grupo)
        mensaje="Reporte enviado correctamente a %s" % fila[0]
    except smtplib.SMTPAuthenticationError:
        mensaje="No se pudo iniciar sesion con el correo remitente, revisa correo_config.py"
    except Exception as e:
        print(e)
        mensaje="No se pudo enviar el correo"

    return generarReporte(mensaje)
def obtener_datos_reporte(grupo, profesor, materia):
    conexion=get_conexion()
    cursor=conexion.cursor()
    params=(grupo,profesor,materia)
    filtro="a.cveGru=? and a.cvePro=? and a.cveMat=?"

    cursor.execute("Select CONCAT(nomPro,' ',apPaterno,' ',apMaterno) from Profesor where cvePro=?",(profesor,))
    fila=cursor.fetchone()
    nombre_pro=fila[0] if fila else profesor
    cursor.execute("Select nomMat from Materia where cveMat=?",(materia,))
    fila=cursor.fetchone()
    nombre_mat=fila[0] if fila else materia

    cursor.execute("Select cvePre from Pregunta order by cvePre")
    preguntas=[r[0] for r in cursor.fetchall()]

    cursor.execute("""Select e.cveEvaluacion, e.promPA, e.comentario, d.cvePre, d.respuesta
        from Evaluacion e
        inner join Asigna a on a.cveAsignacion=e.cveAsignacion
        left join Detalle_Respuesta d on d.cveEvaluacion=e.cveEvaluacion
        where """+filtro+""" order by e.cveEvaluacion, d.cvePre""",params)
    evals={}
    for ev,prom,com,pre,resp in cursor.fetchall():
        a=evals.setdefault(ev,{"prom":float(prom),"comentario":com or "","resp":{}})
        if pre is not None:
            a["resp"][pre]=resp
    cursor.close()
    conexion.close()

    alumnos=[{"prom":a["prom"],"comentario":a["comentario"],
              "resp":[a["resp"].get(p) for p in preguntas]} for a in evals.values()]
    prom_pregunta=[]
    for i in range(len(preguntas)):
        vals=[x["resp"][i] for x in alumnos if x["resp"][i] is not None]
        prom_pregunta.append(sum(vals)/len(vals) if vals else 0)
    general=sum(x["prom"] for x in alumnos)/len(alumnos) if alumnos else None
    return {"grupo":grupo,"profesor":nombre_pro,"materia":nombre_mat,"preguntas":preguntas,
            "alumnos":alumnos,"prom_pregunta":prom_pregunta,"general":general}

def construir_pdf(d):
    est=getSampleStyleSheet()
    chico=ParagraphStyle("chico",parent=est["Normal"],fontSize=8,leading=9)
    buf=io.BytesIO()
    doc=SimpleDocTemplate(buf,pagesize=landscape(letter),leftMargin=30,rightMargin=30,
                          topMargin=28,bottomMargin=28,title="Reporte de evaluación")
    ancho=732
    cafe=colors.HexColor("#d9c9a3")
    gris=colors.HexColor("#f4f4f4")

    estTitulo=ParagraphStyle("tit",parent=est["Title"],fontSize=16,leading=18)
    titulo=Table([[Paragraph("UNIVERSIDAD TECNOLÓGICA DEL NORTE DE GUANAJUATO",estTitulo),
                   Paragraph(date.today().strftime("%d/%m/%Y"),est["Normal"])]],colWidths=[640,92])
    titulo.setStyle(TableStyle([("BOX",(0,0),(0,0),1,colors.grey),("BACKGROUND",(0,0),(0,0),gris),
                                ("VALIGN",(0,0),(-1,-1),"MIDDLE"),("TOPPADDING",(0,0),(0,0),6),
                                ("BOTTOMPADDING",(0,0),(0,0),6)]))
    el=[titulo,Spacer(1,8)]

    if not d["alumnos"]:
        el.append(Paragraph("Todavía no hay evaluaciones registradas para esta asignación.",est["Normal"]))
        doc.build(el); buf.seek(0); return buf

    n=len(d["preguntas"])

    # gráfica de barras: promedio por pregunta
    g=Drawing(570,150)
    ch=VerticalBarChart()
    ch.x=45; ch.y=32; ch.width=515; ch.height=100
    ch.data=[[max(v,5) for v in d["prom_pregunta"]]]
    ch.valueAxis.valueMin=5; ch.valueAxis.valueMax=10; ch.valueAxis.valueStep=1
    ch.valueAxis.labels.fontSize=8
    ch.categoryAxis.categoryNames=[str(i) for i in range(1,n+1)]
    ch.categoryAxis.labels.fontSize=8
    ch.bars[0].fillColor=colors.HexColor("#8fa8c8")
    ch.barLabelFormat="%0.1f"; ch.barLabels.nudge=7; ch.barLabels.fontSize=7
    g.add(ch)
    g.add(String(300,3,"Preguntas",fontSize=9,textAnchor="middle"))
    g.add(String(4,138,"Puntuación",fontSize=9))

    caja=Table([[Paragraph("<b>Promedio<br/>General</b>",ParagraphStyle("pg",parent=est["Normal"],alignment=1))],
                [Paragraph("<b>%.1f</b>" % d["general"],ParagraphStyle("pv",parent=est["Title"],fontSize=18))]],
               colWidths=[100])
    caja.setStyle(TableStyle([("BOX",(0,1),(0,1),1,colors.grey),("BACKGROUND",(0,1),(0,1),gris)]))
    arriba=Table([[g,caja]],colWidths=[600,132])
    arriba.setStyle(TableStyle([("VALIGN",(0,0),(-1,-1),"MIDDLE")]))
    el+=[arriba,Spacer(1,6)]

    # grupo / profesor / materia
    etq=ParagraphStyle("etq",parent=est["Normal"],fontSize=12,textColor=colors.grey)
    val=ParagraphStyle("val",parent=est["Normal"],fontSize=11,fontName="Helvetica-BoldOblique")
    info=Table([[Paragraph("<b>Grupo</b>",etq),Paragraph("<b>Profesor</b>",etq),Paragraph("<b>Materia</b>",etq)],
                [Paragraph(escape(str(d["grupo"])),val),Paragraph(escape(str(d["profesor"])),val),
                 Paragraph(escape(str(d["materia"])),val)]],colWidths=[130,300,302])
    info.setStyle(TableStyle([("BOX",(0,1),(0,1),1,colors.black),("BOX",(1,1),(1,1),1,colors.black),
                              ("BOX",(2,1),(2,1),1,colors.black)]))
    el+=[info,Spacer(1,10)]

    # tabla por alumno
    qw=28
    anchos=[30]+[qw]*n+[72,ancho-30-qw*n-72]
    filas=[["Alum"]+["P%d"%i for i in range(1,n+1)]+[Paragraph("<b>Promedio<br/>X Alumno</b>",ParagraphStyle("h",parent=est["Normal"],fontSize=8,leading=9,alignment=1)),"Comentarios"]]
    for i,a in enumerate(d["alumnos"],1):
     filas.append([str(i)]+[("" if v is None else str(v)) for v in a["resp"]]
                     +["%.1f" % a["prom"],Paragraph(escape(a["comentario"]),chico)])
    filas.append([""]+[("%.1f" % p if p else "-") for p in d["prom_pregunta"]]+["",Paragraph("<b>Promedio X Pregunta</b>",chico)])
    filas.append([""]*(n+1)+["%.1f" % d["general"],Paragraph("<b>Promedio General</b>",chico)])
    t=Table(filas,colWidths=anchos,repeatRows=1)
    t.setStyle(TableStyle([
        ("FONTSIZE",(0,0),(-1,-1),8),("TOPPADDING",(0,0),(-1,-1),2),("BOTTOMPADDING",(0,0),(-1,-1),2),
        ("BACKGROUND",(0,0),(-1,0),cafe),("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),
        ("GRID",(0,0),(-1,-3),0.25,colors.lightgrey),
        ("ALIGN",(0,0),(-2,-1),"CENTER"),("VALIGN",(0,0),(-1,-1),"MIDDLE"),
        ("BACKGROUND",(0,-2),(-1,-1),gris),("FONTNAME",(0,-2),(-2,-1),"Helvetica-Bold"),
        ("LINEABOVE",(0,-2),(-1,-2),1,colors.grey),("LINEBELOW",(0,-1),(-1,-1),1.2,colors.grey),
    ]))
    el.append(t)
    doc.build(el)
    buf.seek(0)
    return buf
#---------------Encuesta
@app.route("/encuesta", methods = ['GET','POST'])
def encuesta():
    conexion = get_conexion()
    cursor = conexion.cursor()
    cursor.execute('Select * from Grupos')
    grupos = cursor.fetchall()

    cursor.close()
    conexion.close()

    mensaje = request.args.get('mensaje')


    return render_template("Encuesta/acceso.html", grupos = grupos, mensaje= mensaje)

@app.route("/responderEncuesta", methods = ['GET','POST'])
def responderEncuesta():
    conexion = get_conexion()
    cursor = conexion.cursor()
    grupo = session.get('grupo')

    if grupo and session.get('alumno'):
        
        cursor.execute("SELECT a.cveAsignacion, CONCAT(p.nomPro, ' ', p.apPaterno, ' ', p.apMaterno) AS nombreCompleto, a.cveGru, m.nomMat, m.cveMat, p.cvePro FROM Asigna AS a INNER JOIN Profesor AS p ON a.cvePro = p.cvePro INNER JOIN Materia AS m ON a.cveMat = m.cveMat LEFT JOIN Evaluacion AS e ON a.cveAsignacion = e.cveAsignacion AND e.cveAlumno = ? WHERE a.cveGru = ? AND e.cveEvaluacion IS NULL;",(session['alumno'],grupo,))
        asignasiones = cursor.fetchall()
        if not asignasiones:
            cursor.close()
            conexion.close()

            session.clear()

            return render_template(
                "Encuesta/encuesta.html",
                asignasiones=[]
            )
        mensaje = request.args.get('mensaje')
        cursor.execute("select * from Pregunta")
        preguntas = cursor.fetchall()

        cursor.close()
        conexion.close()
        return render_template( "Encuesta/encuesta.html", asignasiones=asignasiones, grupo=session['grupo'], numSesion=session['numSesion'],preguntas = preguntas, mensaje=mensaje)

    cursor.close()
    conexion.close()
    return redirect(url_for('encuesta', mensaje="Acceso denegado"))

@app.route("/validarSesion", methods=['POST'])
def validarSesion():
    conexion = get_conexion()
    cursor = conexion.cursor()

    cveGru = request.form.get('grupo')

    cursor.execute("""
        SELECT cveSesion FROM Sesiones
        WHERE cveGru = ?
        AND fecha = CAST(GETDATE() AS DATE)
        AND horaInicio <= CAST(GETDATE() AS TIME)
        AND horaFin > CAST(GETDATE() AS TIME)
        ORDER BY horaInicio DESC, cveSesion DESC
    """, (cveGru,))

    sesion = cursor.fetchone()
    

    if sesion:
        session['cveSesion'] = sesion[0]
        fechaRegistro = date.today()

        cursor.execute("INSERT INTO Alumno (fechaRegistro, cveGru) OUTPUT INSERTED.cveAlumno VALUES (?, ?)", (fechaRegistro, cveGru))

        session['alumno'] = cursor.fetchone()[0]
        session['grupo'] = cveGru

        cursor.execute("SELECT COUNT(cveAlumno) FROM Alumno WHERE cveGru = ?", (cveGru,))

        session['numSesion'] = cursor.fetchone()[0]

        conexion.commit()
        cursor.close()
        conexion.close()
        print("Sesión creada:", dict(session))
        return redirect(url_for('responderEncuesta'))
    
    else:
        mensaje = "No hay una sesión activa para este grupo"

    cursor.execute('Select * From Grupos')
    grupos = cursor.fetchall()

    cursor.close()
    conexion.close()

    return render_template("Encuesta/acceso.html",grupos=grupos,mensaje= mensaje)   

@app.route("/guardarRespuestas", methods=['POST'])
def guardarRespuestas():

    print("Contenido de la sesión:", dict(session))

    if not all(k in session for k in ['alumno', 'grupo', 'cveSesion']):
        return redirect(url_for('encuesta', mensaje="Acceso denegado"))

    cveAlumno = session['alumno']
    cveSesion = session['cveSesion']
    grupo = session['grupo']

    cveAsignacion = request.form.get('materia')
    cvePro = request.form.get('maestro')
    comentario = request.form.get('comentario', '').strip()

    if not cveAsignacion or not cvePro or len(comentario) > 500:
        return redirect(url_for('responderEncuesta',
                                mensaje="Datos incorrectos"))

    conexion = get_conexion()
    cursor = conexion.cursor()

    try:
        # Validar que la sesión siga activa
        cursor.execute("""
            SELECT cveSesion FROM Sesiones
            WHERE cveSesion = ?
            AND cveGru = ?
            AND fecha = CAST(GETDATE() AS DATE)
            AND horaInicio <= CAST(GETDATE() AS TIME)
            AND horaFin > CAST(GETDATE() AS TIME)
        """, (cveSesion, grupo))

        if cursor.fetchone() is None:
            return redirect(url_for('encuesta',
                                    mensaje="La sesión ha terminado"))

        # Validar la asignación
        cursor.execute("""
            SELECT cveAsignacion FROM Asigna
            WHERE cveAsignacion = ?
            AND cveGru = ?
            AND cvePro = ?
        """, (cveAsignacion, grupo, cvePro))

        if cursor.fetchone() is None:
            return redirect(url_for('responderEncuesta',
                                    mensaje="Asignación incorrecta"))

        # Evitar evaluaciones duplicadas
        cursor.execute("""
            SELECT cveEvaluacion
            FROM Evaluacion WITH (UPDLOCK, HOLDLOCK)
            WHERE cveAsignacion = ?
            AND cveAlumno = ?
        """, (cveAsignacion, cveAlumno))

        if cursor.fetchone():
            return redirect(url_for('responderEncuesta',
                                    mensaje="Esta asignación ya fue evaluada"))

        # Obtener las preguntas
        cursor.execute("SELECT cvePre FROM Pregunta")
        preguntas = cursor.fetchall()

        respuestas = []
        suma = 0

        # Recuperar las respuestas del formulario
        for p in preguntas:

            cvePre = p[0]
            respuesta = request.form.get('p' + str(cvePre))

            if respuesta not in ['5', '6', '7', '8', '9', '10']:
                return redirect(url_for('responderEncuesta',
                                        mensaje="Responde todas las preguntas"))

            respuesta = int(respuesta)

            respuestas.append((cvePre, respuesta))
            suma += respuesta

        # Calcular el promedio
        if not respuestas:
            return redirect(url_for('responderEncuesta',
                                    mensaje="No hay preguntas registradas"))

        promedio = round(suma / len(respuestas), 2)

        # Registrar la evaluación
        cursor.execute("""
            INSERT INTO Evaluacion
            (cveAsignacion, cveSesion, cveAlumno, promPA, comentario)
            OUTPUT INSERTED.cveEvaluacion
            VALUES (?, ?, ?, ?, ?)
        """, (cveAsignacion, cveSesion, cveAlumno, promedio, comentario))

        cveEvaluacion = cursor.fetchone()[0]

        # Registrar el detalle de cada respuesta
        for cvePre, respuesta in respuestas:

            cursor.execute("""
                INSERT INTO Detalle_Respuesta
                (cveEvaluacion, cvePre, respuesta)
                VALUES (?, ?, ?)
            """, (cveEvaluacion, cvePre, respuesta))

        conexion.commit()
        mensaje = "Evaluación guardada correctamente"

    except Exception as e:

        conexion.rollback()
        print(e)
        mensaje = "Error al guardar la evaluación"

    finally:

        cursor.close()
        conexion.close()

    return redirect(url_for('responderEncuesta', mensaje=mensaje))