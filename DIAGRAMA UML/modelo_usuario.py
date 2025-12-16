class Usuario():
    def __init__(self, nombre, apellido, nro_documento, direccion, login, password):
        self.nombre = nombre
        self.apellido = apellido
        self.nro_documento = nro_documento
        self.direccion = direccion
        self.login = login
        self.password = password
        
    def enviar_sugerencia(self):
        sugerencia = input("Escriba su sugerencia: ")
        print(f"El usuario {self.nombre} {self.apellido} envia una sugerencia")
  

    def leer(self):
        print(f"El usuario {self.nombre} {self.apellido} ha leido el libro")
    
    def comprar(self):
        print(f"El usuario {self.nombre} {self.apellido} ha comprado un articulo ")
    
    def vender (self):
        print(f"El usuario {self.nombre} {self.apellido} ha recibido el producto ")
    
    def realizar_reclamacion (self):
        print(f"El usuario {self.nombre} {self.apellido} realizo una reclamacion")
    
    
    
  