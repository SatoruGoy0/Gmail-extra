import random
import string
import os

# Función universal para limpiar pantalla
def limpiar_pantalla():
    # En Termux y Linux es 'clear', en Windows 'cls'
    os.system('clear' if os.name != 'nt' else 'cls')

def generar_correos():
    dominios = ["@gmail.com", "@outlook.com", "@hotmail.com", "@yahoo.com"]
    try:
        cant = int(input("\n[?] ¿Cuántos correos generar?: "))
        resultados = []
        for i in range(cant):
            usuario = "".join(random.choices(string.ascii_lowercase + string.digits, k=10))
            correo = usuario + random.choice(dominios)
            print(f"[{i+1}] {correo}")
            resultados.append(correo)
        
        # Opción para guardar (Muy útil en Termux)
        guardar = input("\n¿Guardar en lista_correos.txt? (s/n): ").lower()
        if guardar == 's':
            with open("lista_correos.txt", "a") as f:
                for c in resultados: f.write(c + "\n")
            print("[!] Guardado exitosamente.")
    except ValueError:
        print("\n[!] Error: Ingresa un número válido.")

def extrapolar_correo():
    print("\n--- EXTRAPOLACIÓN ---")
    correo_base = input("Ingresa el correo base: ")
    if "@" not in correo_base:
        print("[!] Formato inválido.")
        return
    
    usuario, dominio = correo_base.split("@")
    print(f"\nVariaciones generadas:")
    for i in range(10):
        # Diferentes métodos: puntos, números o guiones
        metodo = random.choice([
            f"{usuario}{random.randint(1,99)}@{dominio}",
            f"{usuario}.{random.choice(string.ascii_lowercase)}@{dominio}",
            f"{usuario}_{random.randint(2000,2025)}@{dominio}"
        ])
        print(f"[{i+1}] {metodo}")

def nombres_mixtos():
    nombres = ["Alex", "Maria", "Chris", "Jordan", "Taylor", "Sasha", "René", "Dante", "Zero"]
    apellidos = ["Garcia", "Smith", "Lee", "Lopez", "Wang", "Müller", "Strike", "Shadow"]
    
    try:
        cant = int(input("\n[?] ¿Cuántos nombres generar?: "))
        for i in range(cant):
            n = random.choice(nombres)
            a = random.choice(apellidos)
            # Mezcla estilo 'Username'
            mixto = f"{n}{random.choice(['_', '.'])}{a}{random.randint(10, 999)}"
            print(f"[{i+1}] {mixto}")
    except ValueError:
        print("\n[!] Error: Ingresa un número válido.")

def menu():
    while True:
        limpiar_pantalla()
        print("="*35)
        print("      TOOL MULTI-USO BY: YUSEI")
        print("      (Compatible con Termux)")
        print("="*35)
        print(" [1] Generar correos aleatorios")
        print(" [2] Extrapolar un correo")
        print(" [3] Crear nombres mixtos / Users")
        print(" [4] Salir")
        print("="*35)
        
        opcion = input("Selecciona una opción >> ")
        
        if opcion == "1":
            generar_correos()
        elif opcion == "2":
            extrapolar_correo()
        elif opcion == "3":
            nombres_mixtos()
        elif opcion == "4":
            print("\nCerrando herramienta... ¡Suerte!")
            break
        else:
            print("\n[!] Opción no válida.")
        
        input("\nPresiona Enter para volver al menú...")

if __name__ == "__main__":
    menu()