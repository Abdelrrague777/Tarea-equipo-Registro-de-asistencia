import flet as ft
from vista.asistenciaView import AsistenciaView
from asistenciaController import AsistenciaController

def main(page: ft.Page):
    vista = AsistenciaView(page)
    controller = AsistenciaController(vista)

    vista.btn_registrar.on_click = controller.registrarAsistencia
    vista.btn_limpiar.on_click = controller.limpiarCampos

    page.add(
        vista.construirIntefaz()
    )

ft.app(target=main)