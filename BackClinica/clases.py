
# paciente
lista_pacientes = {}
lista_doctores = {}
lista_turnos = {}

class Paciente:
    def __init__(self, dni_alta, nombre_alta,edad_alta, turnos = None):
        self.dni = dni_alta
        self.nombre = nombre_alta
        self.edad = edad_alta
        if turnos != None:
            self.turnos = turnos
        else:
            self.turnos = set()
    
    def getDNI(self):
        return self.dni
    def getNombre(self):
        return self.nombre
    def getEdad(self):
        return self.edad
    def getTurnos(self):
        return self.turnos

    def setTurno(self,nombredr):
        self.turnos.add(nombredr)
    def discardTurno(self,nombredr):
        self.turnos.discard(nombredr)

class Doctor:
    def __init__(self, id_alta, nombre_alta, especialidad_alta, pacientesdr = None):
        self.id_ = id_alta
        self.nombre = nombre_alta
        self.especialidad = especialidad_alta
        if pacientesdr != None:
            self.pacientesdr = Turno
        else:
            self.pacientesdr = set()
    
    def getNombre(self):
        return self.nombre
    def getEspecialidad(self):
        return self.especialidad
    def getPacientesdr(self):
        return self.pacientesdr

    def setPaciente(self, nombre):
        self.pacientesdr.add(nombre)
    def discardPaciente(self,nombre):
        self.pacientesdr.discard(nombre)

class Turno:
    def __init__(self, id_turno, nombre_paciente, nombre_dr):
        self.idturno = id_turno
        self.paciente = nombre_paciente
        self.dr = nombre_dr

    def getPaciente(self):
        return self.paciente
    def getDr(self):
        return self.dr


##############################################
#
# pacientes y doctores de ejemplo
#
##############################################

#nuevo_paciente = Paciente("34513705", "Pepe")
#lista_pacientes["34513705"] = nuevo_paciente
#nuevo_paciente = Paciente("40123456", "Lucho")
#lista_pacientes["40123456"] = nuevo_paciente
#nuevo_paciente = Paciente("16123456", "Mario")
#lista_pacientes["16123456"] = nuevo_paciente
#nuevo_paciente = Paciente("20123456", "Raquel")
#lista_pacientes["20123456"] = nuevo_paciente
nuevodr = Doctor("D1", "Mónica", "Corazón")
lista_doctores["D1"] = nuevodr
nuevodr = Doctor("D2", "Ramiro", "Intestino")
lista_doctores["D2"] = nuevodr
nuevodr = Doctor("D3", "María", "Cabeza")
lista_doctores["D3"] = nuevodr