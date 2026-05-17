class Alumno:
    def __init__(self, nombre, grupo, materia, presente):
        self.nombre = nombre 
        self.grupo = grupo
        self.materia = materia
        self.presente = presente

    def __str__(self):
        estado = "presente" if self.presente else "ausente"
        return f"{self.nombre} ({self.grupo} - {self.materia}) -> {estado}"
    
    