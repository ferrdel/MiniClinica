from clases import lista_pacientes, lista_doctores, lista_turnos, Paciente, Doctor, Turno

def cargar_paciente():
    print("\nCargar pacientes\n")
    dni = input("Ingrese el DNI: ")
    if dni in lista_pacientes.keys():
        print("Ese paciente ya está cargado:")
        print(f"{lista_pacientes[dni].getDNI()}. {lista_pacientes[dni].getNombre()}")
    else:
        nombre = input("Ingresar Nombre: ")
        nuevo_paciente = Paciente(dni, nombre)
        lista_pacientes[dni] = nuevo_paciente
        print(" " * 27 + "*** Paciente registrado.")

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

def cargar_doctor():
    print("\nCargar doctores\n")
    drid = "D" + str(len(lista_doctores) + 1)
    nombre = input("Ingresar nombre: ")
    especialidad = input("Ingresar especialidad: ")
    nuevo_dr = Doctor(drid, nombre, especialidad)
    lista_doctores[drid] = nuevo_dr
    print(" " * 27 + "*** Doctor registrado.")

def getDr(drid=None):
    if drid == None:
        print("Doctores cargados: ")
        print("ID dr.                  Nombre            Especialidad")
        for d in lista_doctores.keys():
            nombredr = lista_doctores[d].getNombre()
            especialidad = lista_doctores[d].getEspecialidad()
            print(f"{d}" + " " * (21 - len(nombredr)) + nombredr + " " * 12 + especialidad)
    elif drid in lista_doctores.keys():
        nombre_dr = lista_doctores[drid].getNombre()
        pacientes_dr = lista_doctores[drid].getPacientesdr()
        return drid, nombre_dr, pacientes_dr
    else:
        drid = False
        nombre_dr = False
        pacientes_dr = None
        print("Ese doctor no se encuentra registrado en el sistema.")
        return drid, nombre_dr, pacientes_dr

def cargar_turnos():
    print("Cargar turnos")
    # print(ht)
    getPacientes()
    este_paciente = input("\nIngrese el DNI del paciente: ")
    dni_pac, nombre_pac, turnos_pac = getPacientes(este_paciente) # devuelve dni_pac, nombre_pac y turnos_pac
    
    if dni_pac != False:
        print("\nReservar turno para: ")
        getDr()
        este_dr = "D" + input("Ingrese el ID del doctor: D")
        drid, nombre_dr, pacientes_dr = getDr(este_dr) # devuelve variables drid, nombre_dr y pacientes_dr
        #print(drid)
        #print(nombre_dr)
        #print(pacientes_dr)

        if nombre_pac in pacientes_dr:
            print("\n               !!! No puede reservar dos turnos con el mismo doctor.")
            
        else:
            # registro unico de turno
            historia_turnos = 0
            for k in lista_turnos.keys():
                if k > historia_turnos:
                    historia_turnos = k
            historia_turnos += 1
            #historia_turnos = 0 + len(lista_turnos)
            #for k in lista_turnos.keys():
            #    if k == historia_turnos:
            #        historia_turnos += 1

            nuevo_turno = Turno(historia_turnos, nombre_pac, nombre_dr)
            lista_turnos[historia_turnos] = nuevo_turno
            #print(lista_turnos)

            #print(drid)
            #print(lista_doctores)
            #print(nombre_pac)

            # registro de paciente en objeto doctores
            lista_doctores[drid].setPaciente(nombre_pac)

            # registro de dr en objeto pacientes
            lista_pacientes[dni_pac].setTurno(nombre_dr)
            
            #print(f"pacientes del dr: {pacientes_dr}")
            #print(f"turnos del paciente: {lista_pacientes[dni_pac].getTurnos()}")
            
            # confirmación
            print("                 *** Turno reservado")


def consultar_turnos(consulta=None):
    if consulta == None:
        print("Consultar turnos")
        print("1. De un paciente")
        print("2. De un doctor")
        comando = input("")
        if comando != "1" and comando != "2":
            print("Por favor ingrese una opción válida")
        elif comando == "1":
            consultar_turnos("paciente")
        elif comando == "2":
            consultar_turnos("dr")
    
    # consulta turno pacientes
    elif consulta == "paciente":
        print("\nPacientes registrados: ")
        for p in lista_pacientes.keys():
            print(f"   * {lista_pacientes[p].getNombre()}, DNI: {p}")
        turno_dni = input("Ingrese el DNI del paciente: ")
        
        # DNI correcto?
        if turno_dni not in lista_pacientes.keys():
            print("\n               !!!DNI incorrecto")
        
        else:
            #print(lista_pacientes[turno_dni].getTurnos())
            turnos = lista_pacientes[turno_dni].getTurnos()
            paciente = lista_pacientes[turno_dni].getNombre()
            # turnos reservados?
            if len(turnos) == 0:
                print("\nEste paciente no tiene turnos reservados.")
            else:
                # listar turnos reservados
                print(f'\n{paciente} tiene turnos pendientes con: ')
                for d in turnos:
                    print(f"   * {d}")
    
    # consulta turno doctor
    elif consulta == "dr":
        print("\nDoctores registrados: ")
        print("   Dr.                  ID")
        for p in lista_doctores.keys():
            nombre_dr = lista_doctores[p].getNombre()
            print(f"   * {nombre_dr}" + " " * (19 - len(nombre_dr)) + p)
        turno_dr = "D"+input("Ingrese el ID del doctor: D")

        if turno_dr not in lista_doctores.keys():
            print("\n               !!!ID incorrecto")
        
        else:
            pacientes = lista_doctores[turno_dr].getPacientesdr()
            nombredr = lista_doctores[turno_dr].getNombre()
            if len(pacientes) == 0:
                print("\nEste doctor no tiene turnos pendientes.")
            else:
                print(f"\n{nombredr} tiene turnos reservados para: \n")
                for p in pacientes:
                    print(f"   * {p}")
    else:
        print("Por favor ingrese una opción válida")


def listar_doctores():
    print("\nDoctores:" + " " * 15 + "Sus pacientes:\n")
    for d in lista_doctores.keys():
        nombredr = lista_doctores[d].getNombre()
        pacientes = lista_doctores[d].getPacientesdr()
        print(nombredr + "-" * (42-int(len(nombredr))))
        if len(pacientes) == 0:
            print(" " * 24 + "No tiene pacientes")
        for p in pacientes:
            print(" " * 24 + p)

    
def cancelar_turno():
    if len(lista_turnos) == 0:
        print(" " * 27 + "No hay turnos reservados.")
        
    else:
        print("\nCancelar un turno:\n")
        print("Nro. de Turno" + " " * 6 + "Paciente" + " " * 12 + "Doctor\n")
        for t in lista_turnos.keys():
            paciente = lista_turnos[t].getPaciente()
            dr = lista_turnos[t].getDr()
            print("      " + str(t) + " " * 12 + paciente + " " * (21-len(paciente)) + dr)
        cancelar_turno = int(input("\nIngrese el número del turno que desea cancelar: "))
        
        if cancelar_turno not in lista_turnos.keys():
            print("Ese turno no se encuentra registrado")
        
        else:
            # identificar paciente y dr en objeto turnos
            paciente = lista_turnos[cancelar_turno].getPaciente()
            dr = lista_turnos[cancelar_turno].getDr()
            
            # identificar nombre dr en dicc doctores
            for d in lista_doctores.keys():
                if lista_doctores[d].getNombre() == dr:
                    lista_doctores[d].discardPaciente(paciente)
            
            # Identificar nombre paciente
            # en dicc pacientes
            for p in lista_pacientes.keys():
                if lista_pacientes[p].getNombre() == paciente:
                    lista_pacientes[p].discardTurno(dr)
            
            # Borrar turno de dicc turnos
            del(lista_turnos[cancelar_turno])
            
            # confirmación
            print(" " * 27 + "*** Turno cancelado.")