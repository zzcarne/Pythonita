class Usuario:
    def __init__(self, nombre, apellido, edad, email):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.email = email

    def describir_usuario(self):
        print(self.nombre)
        print(self.apellido)

    def saludar_usuario(self):
        print(self.nombre)

class Privilegios:
    def __init__(self, privilegios):
        self.privilegios = privilegios
    
    def mostrar_privilegios(self):
        for priv in self.privilegios:
            print(priv)

class Admin(Usuario):
    def __init__(self, nombre, apellido, edad, email, privilegios):
        super().__init__(nombre, apellido, edad, email)
        self.privilegios = Privilegios(privilegios)

admin2 = Admin("Carla", "Manager", 32, "carla@mail.com", ["puede editar", "puede crear contenido"])

print("\n--- EJERCICIO 8 ---")
admin2.describir_usuario()
admin2.privilegios.mostrar_privilegios()