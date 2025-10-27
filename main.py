# calculadora.py

class Calculadora:
    def __init__(self):
        """Inicializa la calculadora"""
        self.resultado = 0

    def sumar(self, a, b):
        """Suma dos números"""
        self.resultado = a + b
        return self.resultado

    def restar(self, a, b):
        """Resta dos números"""
        self.resultado = a - b
        return self.resultado

    def multiplicar(self, a, b):
        """Multiplica dos números"""
        self.resultado = a * b
        return self.resultado

    def dividir(self, a, b):
        """Divide dos números, manejando división por cero"""
        try:
            self.resultado = a / b
        except ZeroDivisionError:
            print("Error: División por cero no permitida.")
            self.resultado = None
        return self.resultado

    def mostrar_resultado(self):
        """Muestra el resultado actual"""
        print(f"Resultado: {self.resultado}")


def main():
    calc = Calculadora()

    while True:
        print("\nOpciones:")
        print("1. Sumar")
        print("2. Restar")
        print("3. Multiplicar")
        print("4. Dividir")
        print("5. Salir")

        opcion = input("Selecciona una opción: ")

        if opcion == "5":
            print("Saliendo de la calculadora.")
            break

        try:
            num1 = float(input("Ingresa el primer número: "))
            num2 = float(input("Ingresa el segundo número: "))
        except ValueError:
            print("Error: Debes ingresar un número válido.")
            continue

        if opcion == "1":
            calc.sumar(num1, num2)
        elif opcion == "2":
            calc.restar(num1, num2)
        elif opcion == "3":
            calc.multiplicar(num1, num2)
        elif opcion == "4":
            calc.dividir(num1, num2)
        else:
            print("Opción no válida.")
            continue

        calc.mostrar_resultado()


if __name__ == "__main__":
    main()
