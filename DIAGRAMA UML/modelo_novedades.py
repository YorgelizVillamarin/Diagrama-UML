from modelo_producto import Producto

class Novedades(Producto):
    def __init__(self, precio, titulo, autor, editorial, anio, preferencias, clasificacion, tema):
        super().__init__(precio, titulo, autor, editorial, anio, preferencias)
        self.clasificacion = clasificacion
        self.tema = tema

    def cambiar_clasificacion(self, nueva_clasificacion):
        self.clasificacion = nueva_clasificacion
        print(f"La clasificacion fue cambiada a: {self.clasificacion}")