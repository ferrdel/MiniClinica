import os
import tkinter as tk
from tkinter import messagebox,ttk
from BackClinica.funciones import cargar_turno
from BackClinica.funciones import *

# Variables globales o de clase
MAPEO_DOCTORES= {}
# Lista de nombres para el Combobox
NOMBRES_DOCTORES= []


def Click_GuardarTurno(pacient_var,fecha_v):
    """Función llamada al guardar el turno."""
    
    # 1. Obtener el texto (Nombre) que el usuario seleccionó
    pac_elegido = pacient_var.get()
    
    # 2. Usar el diccionario de mapeo para obtener el ID
    # Si el nombre existe como clave, devuelve el ID. Si no, devuelve None.
    id_paciente = MAPEO_DOCTORES.get(pac_elegido) 

    #nroturno =1
    fecha_t= fecha_v.get_date()
    
    print(f"La fecha 1 es: {fecha_t.strftime('%d-%m-%Y')}")
    

    # Validaciones
    #if not nroturno.isdigit() or len(nroturno) < 0:
     #   messagebox.showerror("Error", "El numero de turno debe ser un número válido.")
        #return
    
    if not id_paciente:
        messagebox.showerror("Error", "El campo 'Paciente' es obligatorio.")
        return
    
    
    cargar_turno(id_paciente,fecha_t)

def Click_Volver():
    f_DocPaciente.destroy()
    os.system("python index.py")


def cargaDatos_Doct():
    """Obtiene los datos de la BD y crea el mapeo."""
    global MAPEO_DOCTORES, NOMBRES_DOCTORES
    
    # Suponiendo que esta función devuelve [(ID, Nombre), ...]
    datos_doctores = obtener_doctores() 
    
    for id_doctor, nombre in datos_doctores:
        # 1. Creamos la relación inversa (Nombre es la clave, ID es el valor)
        MAPEO_DOCTORES[nombre] = id_doctor 
        # 2. Agregamos solo el nombre a la lista visible
        NOMBRES_DOCTORES.append(nombre)


def config_combDoc():
    # Asegúrate de que cargar_datos_doctores se haya llamado primero
    cargaDatos_Doct()
    
    # Variable de control de Tkinter para la selección
    paciente_selecc_var = tk.StringVar() 
    
    combo_pac = ttk.Combobox(
        f_DocPaciente, 
        textvariable=paciente_selecc_var,
        state='readonly',
        values=NOMBRES_DOCTORES # Solo mostramos los nombres
    )
    
    # Establecer una opción por defecto
    if NOMBRES_DOCTORES:
        combo_pac.set(NOMBRES_DOCTORES[0])
        
    combo_pac.pack(pady=5)
    
    return paciente_selecc_var



def limpiar_ventana(contenedor):
    """
    Elimina y destruye todos los widgets hijos de un contenedor dado.
    """
    # 1. Obtener la lista de todos los widgets hijos del contenedor
    lista_de_widgets = contenedor.winfo_children()
    
    # 2. Iterar sobre la lista y destruir cada widget
    for widget in lista_de_widgets:
        widget.destroy()


def Click_BuscarPacientes(doct_var):

    doc_elegido = doct_var.get()
    
    id_doc = MAPEO_DOCTORES.get(doc_elegido) 

    limpiar_ventana(f_DocPaciente)

    #Combo Pacientes
    tk.Label(f_DocPaciente, text="Doctores").pack(pady=5)
    _doctor_var = config_combDoc()
    # Botón que llama a la función de eliminación
    tk.Button(f_DocPaciente,text="Buscar Pacientes", command=lambda: Click_BuscarPacientes(_doctor_var),bg="salmon").pack(pady=3)
    
    #Lista de pacientes
    columna_Turno=("Especialidad","Paciente","Fecha Turno")
    #crear treeviwe vacio
    _treeTurno= ttk.Treeview(f_DocPaciente,columns=columna_Turno)
    _treeTurno.pack(fill="both",pady=35,padx=15)
    
    filas_antiguas = _treeTurno.get_children()
    
    # 1.2 Iterar sobre esos identificadores y eliminarlos
    for fila in filas_antiguas:
        _treeTurno.delete(fila)

    #definir encabezado    
    _treeTurno.heading("Especialidad",text="Especialidad")
    _treeTurno.heading("Paciente",text="Paciente")
    _treeTurno.heading("Fecha Turno",text="Fecha Turno")

    _treeTurno.column("Especialidad",width=100,anchor="center")
    _treeTurno.column("Paciente",width=100,anchor="center")
    _treeTurno.column("Fecha Turno",width=100,anchor="center")
    
    for row in lista_DoctorPaciente(id_doc):
        _treeTurno.insert("","end",values=row)
    
    tk.Button(f_DocPaciente, text="Volver", command=Click_Volver, bg="#EE2C2C").pack(pady=2)



def Mostrar_Lista():
    #Lista de pacientes
    columna_Turno=("Especialidad","Paciente","Fecha Turno")
    #crear treeviwe vacio
    treeTurno= ttk.Treeview(f_DocPaciente,columns=columna_Turno)
    treeTurno.pack(fill="both",pady=35,padx=15)
    
    filas_antiguas = treeTurno.get_children()
    
    # 1.2 Iterar sobre esos identificadores y eliminarlos
    for fila in filas_antiguas:
        treeTurno.delete(fila)

    #definir encabezado    
    treeTurno.heading("Especialidad",text="Especialidad")
    treeTurno.heading("Paciente",text="Paciente")
    treeTurno.heading("Fecha Turno",text="Fecha Turno")

    treeTurno.column("Especialidad",width=100,anchor="center")
    treeTurno.column("Paciente",width=100,anchor="center")
    treeTurno.column("Fecha Turno",width=100,anchor="center")

    

def Lista_Turno():
    limpiar_ventana(f_DocPaciente)
    
    #Combo Pacientes
    tk.Label(f_DocPaciente, text="Doctor").pack(pady=5)
    doctor_var = config_combDoc()
    # Botón que llama a la función de eliminación
    tk.Button(f_DocPaciente,text="Buscar Pacientes", command=lambda: Click_BuscarPacientes(doctor_var),bg="salmon").pack(pady=3)
    

#inicio del formulario

f_DocPaciente= tk.Tk()

f_DocPaciente.title("Turnos Doctores por Pacientes")
f_DocPaciente.geometry("650x450+225+20")


Doctor=tk.StringVar()
SeleccDoc=tk.StringVar()
opcValues=[f"{row[1]}" for row in obtener_doctores()]

Lista_Turno()

tk.Button(f_DocPaciente, text="Volver", command=Click_Volver, bg="#EE2C2C").pack(pady=2)

f_DocPaciente.mainloop()