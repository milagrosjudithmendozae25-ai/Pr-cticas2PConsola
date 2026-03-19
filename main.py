if __name__ == "__main__":
   from holaMundo import Mensaje
   from operacionesMatematicas import OperacionesMatematicas
   from cuadrado import Cuadrado
   from rectangulo import Rectangulo
   from triangulo import Triangulo
   from persona import Persona

   print("este es el programa principal")
   print("Elige la opción que deseas ejecutar:")
   print("1.hola mundo de programacion en clases ")
   print("2.realizar operaciones matematicas")
   print("3.calcular la edad de una persona")
   print("4.calcular el area y perimetro de figuras geometricas")
   opcion=input("Ingrese el número de la opción que desea ejecutar: ")

   if opcion=="1":
    saludo = Mensaje("Hola Mundo desde la clase Mensaje")
    saludo.mostrar()
   elif opcion=="2":   
    a = float(input("Ingrese el primer número: "))
    b = float(input("Ingrese el segundo número: "))
    operaciones = OperacionesMatematicas(a, b)
    print(f"suma: {operaciones.sumar()}")
    print(f"resta: {operaciones.restar()}")
    print(f"multiplicación: {operaciones.multiplicar()}")
    print(f"división: {operaciones.dividir()}")
   elif opcion == "3":
    nombre = input("Ingrese el nombre de la persona: ")
    anio_nacimiento = int(input("Ingrese el año de nacimiento de la persona: "))
    persona = Persona(nombre, anio_nacimiento)
    edad_calculada = persona.edad
    print(f"Nombre: {persona.nombre} tiene {edad_calculada} años.")
   elif opcion == "4":
    print("Escribe el número segun la figura geometrica que deseas calcular")
    print("1. Cuadrado")
    print("2. Rectangulo")
    print("3. Triangulo")
    figura = input("Ingrese el número de la figura que desea calcular: ")
    if figura == "1":
        lado = float(input("Ingrese el lado del cuadrado: "))
        cuadrado = Cuadrado(lado)
        print(f"Área del cuadrado: {cuadrado.area()}")
        print(f"Perímetro del cuadrado: {cuadrado.perimetro()}")
    elif figura == "2":
        base = float(input("Ingrese la base del rectángulo: "))
        altura = float(input("Ingrese la altura del rectángulo: "))
        rectangulo = Rectangulo(base, altura)
        print(f"Área del rectángulo: {rectangulo.area()}")
        print(f"Perímetro del rectángulo: {rectangulo.perimetro()}")
    elif figura == "3":
        base = float(input("Ingrese la base del triángulo: "))
        altura = float(input("Ingrese la altura del triángulo: "))
        triangulo = Triangulo(base, altura)
        print(f"Área del triángulo: {triangulo.area()}")
        print(f"Perímetro del triángulo: {triangulo.perimetro()}")
    else:
        print("Opción de figura no es válida")

   else:
        print("Opción no válida")
