from tkinter import messagebox
from .clases import lista_pacientes
from BackClinica.conectar import *

def cargar_paciente(DNI,Nombre,Edad):
    try:
        cone= CConexion.ConexcionBaseDatos()
        cursor= cone.cursor()
        sql= "INSERT INTO pacientes VALUES(%s,%s,%s);"
        valores=(DNI,Nombre,Edad)
        cursor.execute(sql,valores)
        cone.commit() #manda la modificacion a produccion
        print(cursor.rowcount,"Registro Ingresado")
        messagebox.showinfo("Éxito", f"Paciente {Nombre} guardado correctamente")
        cone.close()
    except mysql.connector.Error as error:
        print("Error al conectar a la base {}".format(error))


def listado_pacientes():
    try:
        cone= CConexion.ConexcionBaseDatos()
        cursor= cone.cursor()
        cursor.execute("SELECT * FROM pacientes;")
        resultado= cursor.fetchall()
        cone.commit() #manda la modificacion a produccion
        cone.close()
        return resultado
    except mysql.connector.Error as error:
        print("Error al mostrar datos de la base {}".format(error))

          

def getPacientes(dni=None):
    if dni == None:
        print("Pacientes cargados: ")
        i = 1
        for p in lista_pacientes.keys():
            print(f"{i}. DNI: {p}; Nombre: {lista_pacientes[p].getNombre()}")
            i = i+1
    elif dni in lista_pacientes.keys():
        dni_pac = dni
        nombre_pac = lista_pacientes[dni].getNombre()
        turnos_pac = lista_pacientes[dni].getTurnos()
        return dni_pac, nombre_pac, turnos_pac
    else:
        print("Ese DNI no se encuentra registrado en el sistema.")
        dni_pac = False
        nombre_pac = False
        turnos_pac = None
        return dni_pac, nombre_pac, turnos_pac

def cargar_doctor(nombredr,especialidadr,matriculadr):
    try:
        cone= CConexion.ConexcionBaseDatos()
        cursor= cone.cursor()
        sql= "INSERT INTO doctores VALUES(NULL,%s,%s,%s);"
        valores=(nombredr,especialidadr,matriculadr)
        cursor.execute(sql,valores)
        cone.commit() #manda la modificacion a produccion
        print(cursor.rowcount,"Registro Ingresado")
        messagebox.showinfo("Éxito", f"Doctor {nombredr} guardado correctamente")
        cone.close()
    except mysql.connector.Error as error:
        print("Error al conectar a la base {}".format(error))


def listar_doctores():
    try:
        cone= CConexion.ConexcionBaseDatos()
        cursor= cone.cursor()
        cursor.execute("SELECT Matricula, Nombre, Especialidad FROM doctores;")
        resultado= cursor.fetchall()
        cone.commit() #manda la modificacion a produccion
        cone.close()
        return resultado
    except mysql.connector.Error as error:
        print("Error al mostrar datos de la base {}".format(error))


def obtener_doctores():
    try:
        cone= CConexion.ConexcionBaseDatos()
        cursor= cone.cursor()
        cursor.execute("SELECT ID_Doctor, Nombre FROM doctores;")
        resultado= cursor.fetchall()
        cone.commit() #manda la modificacion a produccion
        cone.close()
        return resultado
    except mysql.connector.Error as error:
        print("Error al mostrar datos de la base {}".format(error))


def obtener_pacientes():
    try:
        cone= CConexion.ConexcionBaseDatos()
        cursor= cone.cursor()
        cursor.execute("SELECT DNI,Nombre FROM pacientes;")
        resultado= cursor.fetchall()
        cone.commit() #manda la modificacion a produccion
        cone.close()
        return resultado
    except mysql.connector.Error as error:
        print("Error al mostrar datos de la base {}".format(error))



def cargar_turno(paciente_p,doc_p,fecha_p):
    try:
        cone= CConexion.ConexcionBaseDatos()
        cursor= cone.cursor()
        sql= "INSERT INTO turnos VALUES(NULL,%s,%s,%s);"
        valores=(paciente_p,doc_p,fecha_p)
        cursor.execute(sql,valores)
        cone.commit() #manda la modificacion a produccion
        print(cursor.rowcount,"Registro Ingresado")
        messagebox.showinfo("Éxito", f"Turno registrado correctamente")
        cone.close()
    except mysql.connector.Error as error:
        print("Error al conectar a la base {}".format(error))


def listado_turnos():
    try:
        cone= CConexion.ConexcionBaseDatos()
        cursor= cone.cursor()
        cursor.execute("select t.id_turno,t.fecha_hora,p.nombre,d.nombre from turnos as t " \
                        +"inner join pacientes as p on p.dni=t.paciente_dni " \
                        +"inner join doctores as d on d.id_doctor = t.doctor_id;")
        resultado= cursor.fetchall()
        cone.commit() #manda la modificacion a produccion
        cone.close()
        return resultado
    except mysql.connector.Error as error:
        print("Error al mostrar datos de la base {}".format(error))

def Eliminar_turno(id_turno):
    try:
        cone= CConexion.ConexcionBaseDatos()
        cursor= cone.cursor()
        sql= "DELETE FROM Turnos WHERE ID_Turno = %s;"
        valores=(id_turno,)
        cursor.execute(sql,valores)
        cone.commit() #manda la modificacion a produccion
        print(cursor.rowcount,"Registro Ingresado")
        messagebox.showinfo("Éxito", f"Turno {id_turno} fue Cancelado")
        cone.close()
    except mysql.connector.Error as error:
        print("Error al conectar a la base {}".format(error))


def lista_turnosPaciente(paciente_id):
    try:
        cone= CConexion.ConexcionBaseDatos()
        cursor= cone.cursor()
        sql= "select t.id_turno,t.fecha_hora,d.nombre from turnos as t " \
            +"inner join doctores as d on d.id_doctor = t.doctor_id where t.Paciente_DNI = %s;"
        valores=(paciente_id,)
        cursor.execute(sql,valores)
        resultado= cursor.fetchall()
        cone.commit() #manda la modificacion a produccion
        cone.close()
        return resultado
    except mysql.connector.Error as error:
        print("Error al mostrar datos de la base {}".format(error))

def lista_DoctorPaciente(doct_id):
    try:
        cone= CConexion.ConexcionBaseDatos()
        cursor= cone.cursor()
        sql= """ SELECT P.DNI, P.Nombre AS NombrePaciente, T.Fecha_Hora FROM TURNOS T INNER JOIN PACIENTES P ON T.Paciente_DNI = P.DNI WHERE T.Doctor_ID = %s"""
        valores = (doct_id,)
        cursor.execute(sql,valores)
        resultado= cursor.fetchall()
        cone.commit() #manda la modificacion a produccion
        cone.close()
        return resultado
    except mysql.connector.Error as error:
        print("Error al mostrar datos de la base {}".format(error))


def obtener_ultimo_turno():
    try:
        cone= CConexion.ConexcionBaseDatos()
        cursor = cone.cursor()
        query = "SELECT MAX(ID_Turno) FROM TURNOS"
        cursor.execute(query)
        # fetchone() devuelve una tupla, tomamos el primer elemento [0]
        ultimo_id = cursor.fetchone()[0]
        
        # Si la tabla está vacía, MAX() devuelve None, en ese caso devolvemos 0
        if ultimo_id is None:
            return 0
        
        # Devolvemos el último ID + 1 (para obtener el siguiente a registrar)
        cursor.close()
        return int(ultimo_id) + 1
        
    except Exception as e:
        print(f"Error al obtener último turno: {e}")
        return 0
        