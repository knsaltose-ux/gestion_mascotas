from mascota import Mascota

def main():
    print("\n" + "=" * 40)
    print("    SISTEMA DE GESTIÓN DE MASCOTAS")
    print("         Programación Orientada a Objetos")
    print("=" * 40)
    
    # Mascota 1
    print("\n--- Mascota 1 ---")
    mascota1 = Mascota("mimi", "Perro", 5)
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()
    
    # Mascota 2
    print("\n--- Mascota 2 ---")
    mascota2 = Mascota("kira", "Gato", 3)
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()
    
    print("\n Información registrada correctamente.")

if __name__ == "__main__":
    main()