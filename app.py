from flask import Flask, request, redirect, url_for
from flask import render_template
app = Flask(__name__)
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
    cursor.execute("Select cvePro, CONCAT(nomPro, ' ', apPaterno, ' ', apMaterno) AS nombreCompleto, correo from Profesor")
    profesores=cursor.fetchall()
    cursor.close()
    conexion.close()
    return render_template("Profesor/gestionProfesores.html",profesores=profesores)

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

@app.route("/seap/actualizarMateria")
def actualizarMateria():
    cveMat=request.form.get('cveMat')
    nomMat=request.form.get('nomMateria')
    conexion=get_conexion()
    cursor=conexion.cursor()
    cursor.execute("Update Materia set(nomMat=?)")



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
    cursor.execute("SELECT cveSesion,cveGru, CONVERT(VARCHAR(10), fecha, 103) AS fecha, CONVERT(VARCHAR(5), horaInicio, 108) AS horaInicio,CONVERT(VARCHAR(5), horaFin, 108) AS horaFin FROM Sesiones;")
    sesiones=cursor.fetchall()
    cursor.close()
    conexion.close()   
    return render_template("Sesion/gestionSesion.html",sesiones=sesiones)

#---------------Reporte
@app.route("/seap/generarReporte")
def generarReporte():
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
    return render_template("Reporte/generarReporte.html",grupos=grupos,profesores=profesores,materias=materias)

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