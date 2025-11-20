import os
import tkinter as tk
from tkinter import messagebox,ttk
from BackClinica.funciones import obtener_doctores,obtener_pacientes,cargar_turno,obtener_ultimo_turno
from BackClinica.conectar import *
from tkcalendar import DateEntry

# Variables globales o de clase
MAPEO_DOCTORES = {} # Diccionario: {'Nombre': ID_Doctor}
MAPEO_PACIENTES= {}
NOMBRES_DOCTORES = [] # Lista de nombres para el Combobox
NOMBRES_PACIENTES= []

def Click_GuardarTurno(doct_var,pacient_var,fecha_v):
    """Función llamada al guardar el turno."""
    
    # 1. Obtener el texto (Nombre) que el usuario seleccionó
    doc_elegido = doct_var.get()
    pac_elegido = pacient_var.get()
    
    # 2. Usar el diccionario de mapeo para obtener el ID
    # Si el nombre existe como clave, devuelve el ID. Si no, devuelve None.
    id_doctor = MAPEO_DOCTORES.get(doc_elegido)
    id_paciente = MAPEO_PACIENTES.get(pac_elegido) 

    #nroturno =1
    fecha_t= fecha_v.get_date()
    
    # Validaciones
    #if not nroturno.isdigit() or len(nroturno) < 0:
     #   messagebox.showerror("Error", "El numero de turno debe ser un número válido.")
        #return
    
    if not id_paciente:
        messagebox.showerror("Error", "El campo 'Paciente' es obligatorio.")
        return
    
    if not id_doctor:
        messagebox.showerror("Error", "El doctor debe ser seleccionado.")
        return
    
    cargar_turno(id_paciente,id_doctor,fecha_t)

    # Limpiar campos
    Limpiar_Form()

def Click_CancelarDoc():
    respuesta = messagebox.askyesno("Confirmar cancelación", "¿Deseás cancelar la carga de Turno?")
    if respuesta:
        Limpiar_Form()
        formTurno.destroy()

def Limpiar_Form():    
    # Limpiar campos
    NroTurno.set("")
    Paciente.set("")
    Doctor.set("")

def Click_Volver():
    formTurno.destroy()
    os.system("python index.py")


def cargar_datos_doctores():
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
    cargar_datos_doctores()
    
    # Variable de control de Tkinter para la selección
    doctor_seleccionado_var = tk.StringVar() 
    
    combo_doctor = ttk.Combobox(
        formTurno, 
        textvariable=doctor_seleccionado_var,
        state='readonly',
        values=NOMBRES_DOCTORES # Solo mostramos los nombres
    )
    
    # Establecer una opción por defecto
    if NOMBRES_DOCTORES:
        combo_doctor.set(NOMBRES_DOCTORES[0])
        
    combo_doctor.pack(pady=10)
    
    return doctor_seleccionado_var


def cargaDatos_Pacientes():
    """Obtiene los datos de la BD y crea el mapeo."""
    global MAPEO_PACIENTES, NOMBRES_PACIENTES
    
    # Suponiendo que esta función devuelve [(ID, Nombre), ...]
    datos_pacientes = obtener_pacientes() 
    
    for DNI, Nombre in datos_pacientes:
        # 1. Creamos la relación inversa (Nombre es la clave, ID es el valor)
        MAPEO_PACIENTES[Nombre] = DNI 
        # 2. Agregamos solo el nombre a la lista visible
        NOMBRES_PACIENTES.append(Nombre)

def config_combPac():
    # Asegúrate de que cargar_datos_doctores se haya llamado primero
    cargaDatos_Pacientes()
    
    # Variable de control de Tkinter para la selección
    paciente_selecc_var = tk.StringVar() 
    
    combo_pac = ttk.Combobox(
        formTurno, 
        textvariable=paciente_selecc_var,
        state='readonly',
        values=NOMBRES_PACIENTES # Solo mostramos los nombres
    )
    
    # Establecer una opción por defecto
    if NOMBRES_PACIENTES:
        combo_pac.set(NOMBRES_PACIENTES[0])
        
    combo_pac.pack(pady=10)
    
    return paciente_selecc_var


def actualizar_nro_turno():
    
    # --- 1. Obtener el valor desde la BD ---
    # Asume que esta función devuelve el Nro_Turno (por ejemplo, el número 5)
    nuevo_nro = obtener_ultimo_turno() 
    
    entry_NroTurno = tk.Entry(formTurno, textvariable=NroTurno,width=30) #.pack(pady=5) 

    entry_NroTurno.insert(0, str(nuevo_nro)) 
    
    entry_NroTurno.config(state='disabled')
    entry_NroTurno.pack() 
   
  



formTurno= tk.Tk()

formTurno.title("Turnos")
formTurno.geometry("300x400+225+20")

NroTurno=tk.StringVar()
Paciente=tk.StringVar()
Doctor=tk.StringVar()
SeleccDoc=tk.StringVar()
opcValues=[f"{row[1]}" for row in obtener_doctores()]

Fecha_var = tk.StringVar()


###lista de pacientes


tk.Label(formTurno, text="Numero Turno").pack(pady=5)     
actualizar_nro_turno()

#Combo Pacientes
tk.Label(formTurno, text="Paciente").pack(pady=5)
paciente_var = config_combPac()

#Combo Doctores
tk.Label(formTurno, text="Doctores").pack(pady=5)
doctor_var = config_combDoc()

# Etiqueta y Entrada para Fecha
tk.Label(formTurno, text="Fecha (DD-MM-YYYY):").pack(pady=(5, 0))
Fecha_var=DateEntry(formTurno,selectmode='day',date_pattern='dd-mm-y')
Fecha_var.pack(padx=5)


tk.Button(formTurno, text="Guardar", command=lambda:Click_GuardarTurno(doctor_var,paciente_var,Fecha_var), bg="lightgreen").pack(pady=5)
tk.Button(formTurno, text="Cancelar", command=Click_CancelarDoc, bg="#EE2C2C").pack(pady=3)
tk.Button(formTurno, text="Volver", command=Click_Volver, bg="#EE2C2C").pack(pady=3)

formTurno.mainloop()