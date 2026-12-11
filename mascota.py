# Clase Mascota — Programación Orientada a Objetos

class Mascota:
    """Clase que representa una mascota con sus atributos y comportamientos"""

    # Constructor: método que crea el objeto
    def __init__(self, nombre, especie, edad):
        # Atributos del objeto
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Método: mostrar información de la mascota
    def mostrar_informacion(self):
        """Muestra los datos de la mascota de forma organizada"""
        print("-" * 30)
        print(f"  Nombre:  {self.nombre}")
        print(f"  Especie: {self.especie}")
        print(f"  Edad:    {self.edad} años")
        print("-" * 30)

    # Método: hacer sonido
    def hacer_sonido(self):
        """Muestra un mensaje indicando que la mascota emite un sonido"""
        print(f"🔊 {self.nombre} hace un sonido alegre!")