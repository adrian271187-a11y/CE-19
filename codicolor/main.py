import flet as ft
from services.app_config_service import AppConfigService
from services.app_paths import AppPaths
from ui.tema import PURPURA_IOS, SUPERFICIE_PERLADA
from vistas.analizador_colores import AnalizadorColoresView


class RouterMinimal:
    def __init__(self, page):
        self.page = page
        self._vista = None
        self._root = None

    def refrescar(self):
        if self._vista is None or self._root is None:
            return
        self._root.content = self._vista.obtener_vista()
        try:
            self._root.update()
        except Exception:
            pass

    def navegar(self, _ruta):
        self.refrescar()


def main(page: ft.Page):
    page.title = "Codicolor"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = SUPERFICIE_PERLADA
    page.padding = 0
    page.window.min_width = 360
    page.window.min_height = 500

    router = RouterMinimal(page)
    vista = AnalizadorColoresView(page, router)
    router._vista = vista

    root = ft.Container(
        expand=True,
        clip_behavior=ft.ClipBehavior.HARD_EDGE,
        content=vista.obtener_vista(),
    )
    router._root = root
    page.add(root)


if __name__ == "__main__":
    ft.run(main, assets_dir="assets", name="Codicolor")
