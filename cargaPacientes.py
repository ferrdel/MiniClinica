import os
import tkinter as tk
from tkinter import messagebox
from BackClinica.funciones import cargar_paciente
from BackClinica.conectar import *

formPaciente= tk.Tk()

NombreCl=tk.StringVar()
DNICl=tk.StringVar()
EdadCl=tk.StringVar()
 

def Click_Guardar():
    dni = DNICl.get().strip()
    nombre = NombreCl.get().strip()
    edad = EdadCl.get().strip()

    # Validaciones
    if not nombre:
        messagebox.showerror("Error", "El campo 'Nombre' es obligatorio.")
        return
    
    if not dni.isdigit() or len(dni) < 7:
        messagebox.showerror("Error", "El DNI debe ser un número válido de al menos 7 dígitos.")
        return
    
    if not edad.isdigit() or int(edad) <= 0:
        messagebox.showerror("Error", "La edad debe ser un número positivo.")
        return
    
    cargar_paciente(dni,nombre,edad)
           



def Click_Cancelar():
    respuesta = messagebox.askyesno("Confirmar cancelación", "¿Deseás cancelar la carga paciente?")
    if respuesta:
        Limpiar_Form()
        formPaciente.destroy()

def Limpiar_Form():    
    # Limpiar campos
    NombreCl.set("")
    DNICl.set("")
    EdadCl.set("")


def Click_Volver():
    formPaciente.destroy()
    os.system("python index.py")


formPaciente.title("Carga Pacientes")
formPaciente.geometry("500x350+225+20")

tk.Label(formPaciente, text="Nombre y Apellido").pack(pady=10)
tk.Entry(formPaciente, textvariable=NombreCl,width=30).pack(pady=5)
tk.Label(formPaciente, text="DNI:").pack(pady=10)
tk.Entry(formPaciente, textvariable=DNICl,width=30).pack(pady=5)
tk.Label(formPaciente, text="Edad").pack(pady=10)
tk.Entry(formPaciente, textvariable=EdadCl,width=30).pack(pady=5)

tk.Button(formPaciente, text="Guardar", command=Click_Guardar, bg="lightgreen").pack(pady=10)
tk.Button(formPaciente, text="Cancelar", command=Click_Cancelar, bg="#EE2C2C").pack(pady=2)

tk.Button(formPaciente, text="Volver", command=Click_Volver, bg="#EE2C2C").pack(pady=2)

formPaciente.mainloop()