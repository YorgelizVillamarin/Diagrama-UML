from modelo_articulo_online import Articulo_online
from modelo_articulo_segunda_mano import Articulo_segunda_mano
from modelo_editorial import Editorial
from modelo_hilo import Hilo
from modelo_novedades import Novedades
from modelo_producto import Producto
from modelo_recolector import Recolector
from modelo_libro import Libro
from modelo_revista import Revista
from modelo_usuario import Usuario 
from modelo_servidor import Servidor
from modelo_procesador import Procesador 
from modelo_indexador import Indexador

#------------------------------------ CODIGO PRINCIPAL ----------------------------------

print("---------Productos---------\n")

producto = Producto(42.90, "Relatos Cortos","Ana Torres","Editorial Luna", 2019, ["Ficción"])
producto.ver_catalogo()

libro = Libro(68.50, "La  Voragine", "Jose Eustasio Rivera", "Editorial Andes", 1924, ["Clasico","Literatura Colombiana"], "Novela")
libro.comprar()

revista = Revista(9.99, "Ciencia Hoy", "Revista Cientifica", "Editorial Saber", 2024, ["Ciencia"], "Educativa")
revista.vender()

articulo_segunda_mano = Articulo_segunda_mano(18.75,"Manual de Python Usado", "Varios", "TechBooks", 2016, ["Programacion"], "Muy bueno", "Tecnologia", "Carlos Perez")

articulo_online = Articulo_online(12.00, "Electricidad Basica", "circuitos Simples", "Autoaprendizaje", 2021, ["Educacion"], "Instructor Virtual")
articulo_online.publicar()

novedad = Novedades(95.00, "Avances en Robotica", "Dra. Laura Gomez", "TechFuture", 2025, ["Innovacion"], "Destacado","Robotica")
novedad.cambiar_clasificacion("Tendencias")

print()

#-------------------------------- ACTORES Y SISTEMAS----------------------------------------

usuario = Usuario("Maria", "Ruiz", "156782", "Avenida 4", "Maria", "15432")

print("Usuario: Maria Ruiz ")
print("Login: Maria \n")   

editorial = Editorial("Editorial Saber", "Avenida 7 #15-60", "3136304486")

procesador = Procesador()
servidor = Servidor()
indexador = Indexador()
recolector = Recolector()
hilo = Hilo()

print("-------COMPRA------")

usuario.comprar()
servidor.mostrar_datos_de_compra()
procesador.realizar_cobro()

print()
#-------------------- VENTAS -----------------
print("-----VENTAS------\n")

editorial.vender()
servidor.enviar_datos_venta()
procesador.mandar_datos_venta()
procesador.realizar_pago()
revista.vender()
print()

#---------------------SUGERENCIASS--------------------------
print("-----------SUGERENCIAS--------\n")

usuario.enviar_sugerencia()
servidor.mostrar_sugerencia()
procesador.enviar_sugerencia_administrador()

print()

#---------------------MANTENIMIENTO Y BUSQUEDA-------------

print("-------MANTENIMIENTO Y BUSQUEDA---------")

servidor.mostrar_pagina()
hilo.buscar_novedades()
recolector.enviar_novedades()

indexador.actualizar_almacen()
procesador.modificar_stock()
procesador.actualizar_catalago()

procesador.realizar_busqueda()
indexador.enviar_resultado_busqueda








    
    
    