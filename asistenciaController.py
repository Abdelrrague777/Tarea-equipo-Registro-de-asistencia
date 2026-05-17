from modelo.alumno import Alumno

class AsistenciaController:
    def __init__(self, vista):
        self.vista = vista
        self.lista_alumnos = []

    def registrarAsistencia(self, e):
        nombre = self.vista.txt_nombre.value.strip()
        grupo = self.vista.txt_grupo.value.strip()
        materia = self.vista.txt_materia.value.strip()
        presente = self.vista.chk_presente.value

        if nombre == "" or grupo == "" or materia == "":
            self.vista.lbl_mensaje.value = "Error: Debe llenar todos los campos (Nombre, Grupo y Materia)"
            self.vista.lbl_mensaje.color = "red"
            self.vista.page.update()
            return
        
        alumno = Alumno(nombre, grupo, materia, presente)
        self.lista_alumnos.append(alumno)

        self.vista.lista_registrados.controls.append(
            self.vista.agregarTexto(str(alumno))
        )
        self.vista.lbl_mensaje.value = "Asistencia registrada exitosamente"
        self.vista.lbl_mensaje.color = "green"
    
        self.limpiarCampos(None)

    def limpiarCampos(self, e):
        self.vista.txt_nombre.value = ""
        self.vista.txt_grupo.value = ""
        self.vista.txt_materia.value = ""
        self.vista.chk_presente.value = False
        
        if e is not None:
            self.vista.lbl_mensaje.value = ""

        self.vista.page.update()
