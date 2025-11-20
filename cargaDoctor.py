import os
import tkinter as tk
from tkinter import messagebox,ttk
from BackClinica.funciones import cargar_doctor
from BackClinica.conectar import *


def Click_GuardarDoc():
    matricula = NMatricula.get().strip()
    nombre = NombreDoc.get().strip()
    especialidad = Especialidad.get().strip()

    # Validaciones
    if not matricula.isdigit() or len(matricula) < 4:
        messagebox.showerror("Error", "Matricula debe ser un número válido de al menos 4 dígitos.")
        return
    
    if not nombre:
        messagebox.showerror("Error", "El campo 'Nombre' es obligatorio.")
        return
    
    if not especialidad:
        messagebox.showerror("Error", "La especialidad debe ser seleccionada.")
        return
   
    cargar_doctor(nombre,especialidad,matricula)
    Limpiar_Form()

def Click_CancelarDoc():
    respuesta = messagebox.askyesno("Confirmar cancelación", "¿Deseás cancelar la carga del Doctor?")
    if respuesta:
        Limpiar_Form()
        formDoctor.destroy()

def Limpiar_Form():    
    # Limpiar campos
    NMatricula.set("")
    NombreDoc.set("")
    Especialidad.set("")

def Click_Volver():
    formDoctor.destroy()
    os.system("python index.py")

formDoctor= tk.Tk()

NMatricula=tk.StringVar()
NombreDoc=tk.StringVar()
Especialidad=tk.StringVar()

formDoctor.title("Carga Doctor")
formDoctor.geometry("500x350+225+20")


tk.Label(formDoctor, text="Numero Matricula").pack(pady=10)
tk.Entry(formDoctor, textvariable=NMatricula,width=30).pack(pady=5)
tk.Label(formDoctor, text="Nombre Doctor").pack(pady=10)
tk.Entry(formDoctor, textvariable=NombreDoc,width=30).pack(pady=5)
tk.Label(formDoctor, text="Especialidad:").pack(pady=10)
ttk.Combobox(formDoctor,values=["Clinica","Ginecologia","Pediatra","Traumatologia"],textvariable=Especialidad,width=30).pack(pady=5)
Especialidad.set("Seleccione Especialidad")

tk.Button(formDoctor, text="Guardar", command=Click_GuardarDoc, bg="lightgreen").pack(pady=10)
tk.Button(formDoctor, text="Cancelar", command=Click_CancelarDoc, bg="#EE2C2C").pack(pady=2)

formDoctor.mainloop()