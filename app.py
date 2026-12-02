from flask import Flask, request, redirect, url_for
from flask import render_template
app = Flask(__name__)
import mssql_python
from datetime import date, time
from flask import redirect, url_for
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
    cveGru=request.form.get('cveGru')
    numAlumnos=int(request.form.get('numAlu'))
    mensaje=""
    conexion=get_conexion()
    cursor=conexion.cursor()
    cursor.execute('Select * from Grupos where cveGru=?',(cveGru,))
    clave=cursor.fetchone()
    if(clave is None):
     cursor.execute("Insert into Grupos(cveGru,numAlumnos)values(?,?)",(cveGru,numAlumnos))
     conexion.commit()
     mensaje="Grupo agregado exitosamente"
     
    else:
        mensaje="Clave repetida intenta otra" 
    cursor.close()
    conexion.close()     
    return render_template('Grupo/agregarGrupo.html',mensaje=mensaje)       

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
    cveGru=request.form.get('cveGru')
    numAlumnos=request.form.get('numAlu')
    conexion=get_conexion()
    cursor=conexion.cursor()
    if numAlumnos=="":
        mensaje="El campo no puede estar vacio"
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
    cursor.execute("Delete from Grupos where cveGru=?",(cveGru,))
    conexion.commit()
    mensaje="Grupo elimando correctamente"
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
    cvePro=request.form.get('clave')
    nomPro=request.form.get('nombre')
    apPaterno=request.form.get('apellidoPaterno')
    apMaterno=request.form.get('apellidoMaterno')
    correo=request.form.get('correo')
    mensaje=""
    conexion=get_conexion()
    cursor=conexion.cursor()
    cursor.execute("Select * from Profesor where cvePro=?",(cvePro,))
    clave=cursor.fetchone()
    if(clave is None):
        cursor.execute("Insert into Profesor(cvePro,nomPro,apPaterno,apMaterno,correo)values(?,?,?,?,?)",(cvePro,nomPro,apPaterno,apMaterno,correo))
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
    cvePro=request.form.get('cvePro')
    nomPro=request.form.get('nomPro')
    apPaterno=request.form.get('apPaterno')
    apMaterno=request.form.get('apMaterno')
    correo=request.form.get('correo')
    conexion=get_conexion()
    cursor=conexion.cursor()
    if nomPro=="" or apPaterno=="" or apMaterno=="" or correo=="":
        mensaje="No puede haber campos vacios"
    else:
        cursor.execute("Update Profesor set nomPro=?,apPaterno=?,apMaterno=?,correo=? where cvePro=?",(nomPro,apPaterno,apMaterno,correo,cvePro))  
        conexion.commit()
        mensaje="Profesor actualizado"  
    cursor.execute("Select cvePro,nomPro,apPaterno,apMaterno, correo from Profesor")
    profesores=cursor.fetchall()
    cursor.close()
    conexion.close()
    return render_template("Profesor/gestionProfesores.html",profesores=profesores,mensaje=mensaje)

@app.route("/seap/eliminarPro", methods=['POST'])
def eliminarPro():
    cvePro=request.form.get('cvePro')
    conexion=get_conexion()
    cursor=conexion.cursor()
    cursor.execute("Delete from Profesor where cvePro=?",(cvePro,))
    conexion.commit()
    mensaje="Profesor eliminado"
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
    nomMat=request.form.get('materia')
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
    cursor.execute("DELETE FROM Materia WHERE cveMat=?", (cveMat,))
    conexion.commit()
    mensaje = "Materia eliminada correctamente"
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
    cursor.execute("Insert into Asigna(cveGru,cveMat,cvePro) values(?,?,?)",(cveGru,cveMat,cvePro,))
    conexion.commit()
    mensaje="Datos guardados correctamente"
    cursor.close()
    conexion.close()
    return render_template("Asignacion/agregarAsignacion.html",mensaje=mensaje,profesores=profesores,grupos=grupos,materias=materias)

@app.route("/seap/gestionAsignacion")
def gestionAsignacion():
    conexion=get_conexion()
    cursor=conexion.cursor()
    cursor.execute("select  a.cveAsignacion, CONCAT(p.nomPro,' ',p.apPaterno,' ',p.apMaterno,' ') as nombreCompleto, a.cveGru, m.nomMat from Asigna as a inner join Profesor as p on a.cvePro=p.cvePro inner join Materia as m on a.cveMat=m.cveMat")
    asignasiones=cursor.fetchall()
    cursor.close()
    conexion.close()
    return render_template("Asignacion/gestionAsignacion.html",asignasiones=asignasiones)
#---------------Pregunta
@app.route("/seap/agregarPregunta")
def agregarPregunta():
    return render_template("Pregunta/agregarPregunta.html")
@app.route("/seap/guardarPre", methods=['POST'])
def guardarPre():
    pregunta=request.form.get('pregunta')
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

@app.route("/seap/eliminarPre",methods=['POST'])   
def eliminarPre():
    cvePre=request.form.get('cvePre')
    conexion = get_conexion()
    cursor = conexion.cursor()
    cursor.execute("DELETE FROM Pregunta WHERE cvePre=?", (cvePre,))    
    mensaje="Pregunta eliminada correctamente"
    conexion.commit()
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
    cveGru=request.form.get('grupo')
    fecha = date.fromisoformat(request.form.get('fecha'))
    horaInicio = time.fromisoformat(request.form.get('horaInicio'))
    horaFin = time.fromisoformat(request.form.get('horaFin'))
    mensaje=""
    conexion=get_conexion()
    cursor=conexion.cursor()   
    cursor.execute("Select * from Grupos")
    grupos=cursor.fetchall()

    if(horaInicio>=horaFin):
        mensaje="ERROR; La hora de inicio no puede ser mayor que la hora fin"
    else:
        
        cursor.execute("Insert into Sesiones(cveGru,fecha,horaInicio,horaFin) values(?,?,?,?)",(cveGru,fecha,horaInicio,horaFin))
        conexion.commit()
        mensaje="Sesion registrada correctamnete"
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
    cveSesion = request.form.get('cveSesion', '')
    cveGru = request.form.get('grupo', '')
    fecha = request.form.get('fecha', '')
    horaInicio = request.form.get('horaInicio', '')
    horaFin = request.form.get('horaFin', '')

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
    cveSesion = request.form.get('cveSesion', '')

    conexion = get_conexion()
    cursor = conexion.cursor()

    if cveSesion == "":
        mensaje = "La clave de la sesion no puede estar vacia"
    else:
        cursor.execute("DELETE FROM Sesiones WHERE cveSesion=?", (cveSesion,))
        conexion.commit()
        mensaje = "Sesion eliminada correctamente"

    cursor.execute("SELECT * FROM Grupos")
    grupos = cursor.fetchall()

    cursor.execute("SELECT cveSesion, cveGru, CONVERT(VARCHAR(10), fecha, 23) AS fecha, CONVERT(VARCHAR(5), horaInicio, 108) AS horaInicio, CONVERT(VARCHAR(5), horaFin, 108) AS horaFin FROM Sesiones")
    sesiones = cursor.fetchall()

    cursor.close()
    conexion.close()

    return render_template("Sesion/gestionSesion.html", grupos=grupos, sesiones=sesiones, mensaje=mensaje)

#---------------Reporte
@app.route("/seap/generarReporte")
def generarReporte():
    return render_template("Reporte/generarReporte.html")

#---------------Encuesta
@app.route("/encuesta", methods = ['GET','POST'])
def encuesta():
    conexion = get_conexion()
    cursor = conexion.cursor()
    cursor.execute('Select * from Grupos')
    grupos = cursor.fetchall()

    cursor.close()
    conexion.close()
    return render_template("Encuesta/acceso.html", grupos = grupos)

@app.route("/responderEncuesta", methods = ['GET','POST'])
def responderEncuesta():
    conexion = get_conexion()
    cursor = conexion.cursor()
    cursor.execute("select  a.cveAsignacion, CONCAT(p.nomPro,' ',p.apPaterno,' ',p.apMaterno,' ') as nombreCompleto , a.cveGru, m.nomMat, p.cvePro from Asigna as a inner join Profesor as p on a.cvePro=p.cvePro inner join Materia as m on a.cveMat=m.cveMat where cveGru = 'GTID243'")
    asignasiones = cursor.fetchall()

    cursor.close()
    conexion.close()

    return render_template("Encuesta/encuesta.html", asignasiones = asignasiones)

@app.route("/validarSesion", methods=['POST'])
def validarSesion():
    conexion = get_conexion()
    cursor = conexion.cursor()

    cveGru = request.form.get('grupo')

    cursor.execute("""
        Select * From Sesiones
        Where cveGru = ?
        And fecha = Cast(GetDate() As Date)
        And horaInicio <= Cast(GetDate() As Time)
        And horaFin > Cast(GetDate() As Time)
    """, (cveGru,))

    sesion = cursor.fetchone()

    if sesion:
        cursor.close()
        conexion.close()
        return redirect(url_for('responderEncuesta'))

    cursor.execute('Select * From Grupos')
    grupos = cursor.fetchall()

    cursor.close()
    conexion.close()

    return render_template("Encuesta/acceso.html",
                           grupos=grupos,
                           mensaje="No hay una sesión activa para este grupo")