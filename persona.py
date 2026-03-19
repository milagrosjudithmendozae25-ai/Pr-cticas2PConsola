class Persona:
    def __init__(self, nombre, anio_nacimiento):
        self.nombre = nombre
        self.edad =2026 - anio_nacimiento
if __name__ == "__main__":
    
        Nombre = input("Ingrese el nombre de la persona: ")
        Anio_nacimiento = int(input("Ingrese el año de nacimiento de la persona: "))
        persona = Persona(Nombre, Anio_nacimiento)
        print(f"Nombre: {persona.nombre}, Edad: {persona.edad}")
    