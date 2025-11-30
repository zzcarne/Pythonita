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

class Admin(Usuario):
    def __init__(self, nombre, apellido, edad, email, privilegios):
        super().__init__(nombre, apellido, edad, email)
        self.privilegios = privilegios

    def mostrar_privilegios(self):
        for priv in self.privilegios:
            print(priv)

admin1 = Admin("Javier", "Lider", 45, "jefe@mail.com", ["puede postear en el foro", "puede banear usuario"])
print("\n--- EJERCICIO 7 ---")
admin1.describir_usuario()
admin1.mostrar_privilegios()