# =====================================================
# Programa 1: Programación Tradicional
# =====================================================
# Este programa gestiona la información de una mascota
# utilizando funciones y variables, SIN usar clases ni objetos
# Alumno: Karina Natividad Saltos Estrada

# ---------------------------
# Función para registrar los datos de la mascota
# ---------------------------
def registrar_mascota():
    """Solicita los datos de la mascota por teclado y los retorna"""
    print("\n--- Registro de Mascota ---")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie (ej. perro, gato, ave): ")
    edad = input("Ingrese la edad: ")
    
    # Devolvemos los datos como una tupla
    return nombre, especie, edad

# ---------------------------
# Función para mostrar la información registrada
# ---------------------------
def mostrar_informacion(nombre, especie, edad):
    """Recibe los datos y los muestra de forma organizada"""
    print("\n" + "=" * 30)
    print("       DATOS DE LA MASCOTA")
    print("=" * 30)
    print(f" Nombre:  {nombre}")
    print(f" Especie: {especie}")
    print(f" Edad:    {edad} años")
    print("=" *30)

# ---------------------------
# Función principal del programa
# ---------------------------
def main():
    """Función que coordina el registro y muestra de información"""
    print("=== SISTEMA DE GESTIÓN DE MASCOTAS ===")
    print("        Programación Tradicional")
    
    # Llamamos a la función para registrar
    nombre, especie, edad = registrar_mascota()
    
    # Llamamos a la función para mostrar los datos
    mostrar_informacion(nombre, especie, edad)

# Ejecutamos el programa
if __name__ == "__main__":
    main()