import os
import tkinter as tk
from tkinter import Image, ttk
from BackClinica.funciones import *
from PIL import Image, ImageTk


def Lista_Pacientes():
    
    limpiar_ventana(ventana)
    Ver_Menu()
    tk.Label(ventana, text="Pacientes Registrados",font=("Helvetica", 18, "bold"),bg="lightgreen").pack(pady=50)

    #Lista de pacientes
    columna_paciente=("dni","nombre","edad")
    #crear treeviwe vacio
    tree_paciente= ttk.Treeview(ventana,columns=columna_paciente, show='headings')
    tree_paciente.pack(fill="both", expand=True,pady=50,padx=40)

    #definir encabezado
    tree_paciente.heading("dni",text="DNI")
    tree_paciente.heading("nombre",text="Nombre")
    tree_paciente.heading("edad",text="Edad")

    tree_paciente.column("dni",width=200,anchor="center")
    tree_paciente.column("nombre",width=200,anchor="center")
    tree_paciente.column("edad",width=200,anchor="center")

    for row in listado_pacientes():
        tree_paciente.insert("","end",values=row)
            


def Listar_Doctores():
    limpiar_ventana(ventana)
    
    Ver_Menu()

    tk.Label(ventana, text="¡Doctores Disponibles!",font=("Helvetica", 18, "bold"),bg="lightgreen").pack(pady=50)

    #Lista de pacientes
    columna_doctor=("Matricula","Nombre","Especialidad")
    #crear treeviwe vacio
    treeDoc= ttk.Treeview(ventana,columns=columna_doctor)
    treeDoc.pack(fill="both",pady=50,padx=60)

    #definir encabezado
    treeDoc.heading("Matricula",text="Matricula")
    treeDoc.heading("Nombre",text="Nombre")
    treeDoc.heading("Especialidad",text="Especialidad")

    treeDoc.column("Matricula",width=100,anchor="center")
    treeDoc.column("Nombre",width=100,anchor="center")
    treeDoc.column("Especialidad",width=100,anchor="center")
    
    for row in listar_doctores():
        treeDoc.insert("","end",values=row)

def Listar_Turnos():
    limpiar_ventana(ventana)
    
    Ver_Menu()

    tk.Label(ventana, text="Turnos Registrados",font=("Helvetica", 18, "bold"),bg="lightgreen").pack(pady=50)


    #Lista de pacientes
    columna_Turno=("Nro Turno","Fecha Turno","Paciente","Doctor")
    #crear treeviwe vacio
    treeTurno= ttk.Treeview(ventana,columns=columna_Turno)
    treeTurno.pack(fill="both",pady=30,padx=50)

    
    filas_antiguas = treeTurno.get_children()
    
    # 1.2 Iterar sobre esos identificadores y eliminarlos
    for fila in filas_antiguas:
        treeTurno.delete(fila)

    #definir encabezado    
    treeTurno.heading("Nro Turno",text="Nro Turno")
    treeTurno.heading("Fecha Turno",text="Fecha Turno")
    treeTurno.heading("Paciente",text="Paciente")
    treeTurno.heading("Doctor",text="Doctor")

    treeTurno.column("Nro Turno",width=100,anchor="center")
    treeTurno.column("Fecha Turno",width=100,anchor="center")
    treeTurno.column("Paciente",width=100,anchor="center")
    treeTurno.column("Doctor",width=100,anchor="center")
    
    for row in listado_turnos():
        treeTurno.insert("","end",values=row)

    # Botón que llama a la función de eliminación
    tk.Button(ventana,text="Cancelar Turno", command=lambda: Click_EliminarTurno(treeTurno),bg="salmon").pack(pady=10)


def limpiar_ventana(contenedor):
    """
    Elimina y destruye todos los widgets hijos de un contenedor dado.
    """
    # 1. Obtener la lista de todos los widgets hijos del contenedor
    lista_de_widgets = contenedor.winfo_children()
    
    # 2. Iterar sobre la lista y destruir cada widget
    for widget in lista_de_widgets:
        widget.destroy()
    
    print(f"Ventana/Contenedor '{contenedor}' limpiado completamente.")



def Click_EliminarTurno(treeview):
    # 1. Obtener la fila seleccionada
    seleccion = treeview.selection()
    
    if not seleccion:
        messagebox.showwarning("Advertencia", "Debe seleccionar un turno para eliminar.")
        return

    # 2. Obtener el ID del turno (El iid es el ID_Turno de la BD que guardamos)
    # selection() devuelve una tupla, tomamos el primer elemento [0]
    id_turno_ = seleccion[0]

    # 2. OBTENER LOS VALORES VISIBLES DE LA FILA SELECCIONADA
    # .item() devuelve un diccionario con los datos de la fila
    datos_fila = treeview.item(id_turno_)
    nro_turno = datos_fila['values'][0]
    
    # 3. Confirmación de seguridad
    confirmar = messagebox.askyesno(
        "Confirmar Eliminación", 
        f"¿Está seguro de que desea eliminar el turno ID {nro_turno}?"
    )
    
    if confirmar:
        # 4. Llamar a la función de base de datos
        Eliminar_turno(nro_turno)
        limpiar_ventana(ventana)
        Listar_Turnos()

def Turnos_Doctor():
    #Lista de pacientes
    columna_paciente=("nombre","dni","edad")
    #crear treeviwe vacio
    tree= ttk.Treeview(ventana,columns=columna_paciente)
    tree.pack(fill="both", expand=True,pady=50,padx=40)

    #definir imagen logo
    imagen= Image.open("logo.png")
    imagen= imagen.resize((500,100))
   # logo = ImageTK.PhotoImagen(imagen)

    #definir encabezado
    tree.heading("nombre",text="Nombre")
    tree.heading("dni",text="DNI")
    tree.heading("edad",text="Edad")

    tree.column("nombre",width=200,anchor="center")
    tree.column("dni",width=200,anchor="center")
    tree.column("edad",width=200,anchor="center")

    #Agregar Fila
    tree.insert("",tk.END, values=("",0,0))

def agregar_paciente():
    ventana.destroy()
    os.system("python cargaPacientes.py")

def agregar_doctor():
    ventana.destroy()
    os.system("python cargaDoctor.py")

def agregar_turno():
    ventana.destroy()
    os.system("python cargaTurno.py")

def turnos_paciente():
    ventana.destroy()
    os.system("python turnosPacientes.py")

def turnos_doctores():
    ventana.destroy()
    os.system("python turnosDoctorPaciente.py")

def Tareas_Paciente():
    tk.Button(ventana, text="Cargar Paciente", bg="#A4C979",fg="white",height=2).grid(row=1,column=2,pady=3)

def Ver_Menu():

    # Menu principal
    barra_menu= tk.Menu(ventana, tearoff=0)
    ventana.config(menu=barra_menu)

    Paciente_menu= tk.Menu(barra_menu,tearoff=0)
    barra_menu.add_cascade(label="Pacientes", menu=Paciente_menu)
    Doctor_menu= tk.Menu(barra_menu,tearoff=0)
    barra_menu.add_cascade(label="Doctores",menu= Doctor_menu)
    Turnos_menu= tk.Menu(barra_menu,tearoff=0)
    barra_menu.add_cascade(label="Turnos", menu=Turnos_menu)

    #Menu Pacientes
    Paciente_menu.add_command(label="Cargar Paciente", command=agregar_paciente)
    Paciente_menu.add_command(label="Ver Pacientes",command=Lista_Pacientes)
    Paciente_menu.add_command(label="Consultar Turno",command=turnos_paciente)

    #Menu Doctores
    Doctor_menu.add_command(label="Cargar Doctor",command=agregar_doctor)
    Doctor_menu.add_command(label="Ver Doctores",command=Listar_Doctores)
    Doctor_menu.add_command(label="Consultar Turnos",command=turnos_doctores)

    #Menu Turnos
    Turnos_menu.add_command(label="Cargar Turno",command=agregar_turno)
    Turnos_menu.add_command(label="Consultar Turnos",command=Listar_Turnos)
    Turnos_menu.add_command(label="Cancelar Turno",command=Listar_Turnos)



ventana= tk.Tk()

ventana.title("MiClinica")

ventana.geometry("850x600+225+20")
ventana.configure(bg="lightgreen")
ventana.resizable(False,False)

tk.Label(ventana, text="¡Bienvenido a Mi Clinica!",font=("Helvetica", 18, "bold"),bg="lightgreen").pack(pady=50)

Ver_Menu()

imagen = Image.open("icono.png") #Abrir imagen, esta en la misma carpeta que menu.py en mismo nivel del archivo
imagen = imagen.resize((575, 225)) #Redimensionar imagen
logo = ImageTk.PhotoImage(imagen) #Crear objeto PhotoImage para usar en Tkinter

#Mostrar logo en Label

label_logo = tk.Label(ventana, image=logo, bg="#92D48C")#Crear label para mostrar el logo con fondo igual al de la ventana
label_logo.pack(side=tk.TOP, fill=tk.X, pady=(0, 30))# grid para organizar el logo en fila 0 columna 0, ocupa todo el ancho con sticky west east, y con un padding vertical de 10 pixeles

ventana.mainloop()