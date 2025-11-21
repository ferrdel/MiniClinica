import os
import tkinter as tk
from tkinter import messagebox,ttk
from BackClinica.funciones import obtener_pacientes,cargar_turno
from BackClinica.funciones import *

# Variables globales o de clase
MAPEO_PACIENTES= {}
# Lista de nombres para el Combobox
NOMBRES_PACIENTES= []


def Click_GuardarTurno(pacient_var,fecha_v):
    """Función llamada al guardar el turno."""
    
    # 1. Obtener el texto (Nombre) que el usuario seleccionó
    pac_elegido = pacient_var.get()
    
    # 2. Usar el diccionario de mapeo para obtener el ID
    # Si el nombre existe como clave, devuelve el ID. Si no, devuelve None.
    id_paciente = MAPEO_PACIENTES.get(pac_elegido) 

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
    f_ListTurno.destroy()
    os.system("python index.py")


def cargaDatos_Pacientes():
    """Obtiene los datos de la BD y crea el mapeo."""
    global MAPEO_PACIENTES
    global NOMBRES_PACIENTES
    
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
        f_ListTurno, 
        textvariable=paciente_selecc_var,
        state='readonly',
        values=NOMBRES_PACIENTES # Solo mostramos los nombres
    )
    
    # Establecer una opción por defecto
    if NOMBRES_PACIENTES:
        combo_pac.set(NOMBRES_PACIENTES[0])
        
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


def Click_BuscarTurno(pacient_var):

    pac_elegido = pacient_var.get()
    
    # 2. Usar el diccionario de mapeo para obtener el ID
    id_paciente = MAPEO_PACIENTES.get(pac_elegido)

    limpiar_ventana(f_ListTurno)

    #Combo Pacientes
    tk.Label(f_ListTurno, text="Paciente").pack(pady=5)
    paciente_var = config_combPac()
    # Botón que llama a la función de eliminación
    tk.Button(f_ListTurno,text="Buscar Turno", command=lambda: Click_BuscarTurno(paciente_var),bg="salmon").pack(pady=3)
    
    #Lista de pacientes
    columna_Turno=("Nro Turno","Fecha Turno","Doctor")
    #crear treeviwe vacio
    _treeTurno= ttk.Treeview(f_ListTurno,columns=columna_Turno)
    _treeTurno.pack(fill="both",pady=30,padx=50)

    
    filas_antiguas = _treeTurno.get_children()
    
    # 1.2 Iterar sobre esos identificadores y eliminarlos
    for fila in filas_antiguas:
        _treeTurno.delete(fila)

    #definir encabezado    
    _treeTurno.heading("Nro Turno",text="Nro Turno")
    _treeTurno.heading("Fecha Turno",text="Fecha Turno")
    _treeTurno.heading("Doctor",text="Doctor")

    _treeTurno.column("Nro Turno",width=100,anchor="center")
    _treeTurno.column("Fecha Turno",width=100,anchor="center")
    _treeTurno.column("Doctor",width=100,anchor="center")
    
    for row in lista_turnosPaciente(id_paciente):
        _treeTurno.insert("","end",values=row)


def Mostrar_Lista():
    #Lista de pacientes
    columna_Turno=("Nro Turno","Fecha Turno","Doctor")
    #crear treeviwe vacio
    treeTurno= ttk.Treeview(f_ListTurno,columns=columna_Turno)
    treeTurno.pack(fill="both",pady=35,padx=15)
    
    filas_antiguas = treeTurno.get_children()
    
    # 1.2 Iterar sobre esos identificadores y eliminarlos
    for fila in filas_antiguas:
        treeTurno.delete(fila)

    #definir encabezado    
    treeTurno.heading("Nro Turno",text="Nro Turno")
    treeTurno.heading("Fecha Turno",text="Fecha Turno")
    treeTurno.heading("Doctor",text="Doctor")

    treeTurno.column("Nro Turno",width=100,anchor="center")
    treeTurno.column("Fecha Turno",width=100,anchor="center")
    treeTurno.column("Doctor",width=100,anchor="center")
    
    tk.Button(f_ListTurno, text="Volver", command=Click_Volver, bg="#EE2C2C").pack(pady=2)

    

def Lista_Turno():
    limpiar_ventana(f_ListTurno)
    
    #Combo Pacientes
    tk.Label(f_ListTurno, text="Paciente").pack(pady=5)
    paciente_var = config_combPac()
    # Botón que llama a la función de eliminación
    tk.Button(f_ListTurno,text="Buscar Turno", command=lambda: Click_BuscarTurno(paciente_var),bg="salmon").pack(pady=3)
    Mostrar_Lista()
    
    

#inicio del formulario

f_ListTurno= tk.Tk()

f_ListTurno.title("Turnos Pacientes")
f_ListTurno.geometry("650x450+225+20")


Paciente=tk.StringVar()
Doctor=tk.StringVar()
SeleccDoc=tk.StringVar()
opcValues=[f"{row[1]}" for row in obtener_pacientes()]

Lista_Turno()

f_ListTurno.mainloop()