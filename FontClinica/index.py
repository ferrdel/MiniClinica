import tkinter as tk

ventana= tk.Tk()

ventana.title("MiClinica")

ventana.geometry("900x650+225+20")
ventana.configure(bg="lightgreen")
ventana.resizable(False,False)

# Menu principal
barra_menu= tk.Menu(ventana)
ventana.config(menu=barra_menu)

Paciente_menu= tk.Menu(barra_menu)
barra_menu.add_cascade(label="Pacientes", menu=Paciente_menu)
Doctor_menu= tk.Menu(barra_menu)
barra_menu.add_cascade(label="Doctores",menu= Doctor_menu)
Turnos_menu= tk.Menu(barra_menu)
barra_menu.add_cascade(label="Turnos", menu=Turnos_menu)

#Menu Pacientes
Paciente_menu.add_command(label="Cargar Paciente")
Paciente_menu.add_command(label="Asignar Turno")
Paciente_menu.add_command(label="Consultar Turno")
Paciente_menu.add_command(label="Ver Pacientes")
Paciente_menu.add_command(label="Canccelar Turno")

#Menu Doctores
Doctor_menu.add_command(label="Cargar Doctor")
Doctor_menu.add_command(label="Asignar Turno") # consultart si es aca o en paciente
Doctor_menu.add_command(label="Consultar Turnos")
Doctor_menu.add_command(label="Ver Doctores")
Doctor_menu.add_command(label="Canccelar Turno")

#Menu Turnos
Turnos_menu.add_command(label="Cargar Turno")
Turnos_menu.add_command(label="Consultar Turnos")
Turnos_menu.add_command(label="Canccelar Turno")

ventana.mainloop()