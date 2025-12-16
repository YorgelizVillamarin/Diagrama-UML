from modelo_producto import Producto
class Revista(Producto):
    def __init__(self, precio, titulo, autor, editorial, anio, preferencias, categoria):
        super().__init__(precio, titulo, autor, editorial, anio, preferencias)
        self.categoria = categoria

print("Usando modelo_revista")