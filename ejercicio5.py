import json

# 1️⃣ Cargar contactos desde contactos.json
try:
    with open("contactos.json", "r") as archivo:
        contactos = json.load(archivo)
except FileNotFoundError:
    contactos = []
    print("Archivo no encontrado, se creó una agenda vacía.")

# Menú principal
while True:
    print("\n--- AGENDA DE CONTACTOS ---")
    print("1. Agregar contacto")
    print("2. Editar teléfono por nombre")
    print("3. Mostrar todos los contactos")
    print("4. Guardar y salir")

    opcion = input("Seleccione una opción: ")

    # 2️⃣ Agregar contacto
    if opcion == "1":
        nombre = input("Ingrese el nombre: ")
        telefono = input("Ingrese el teléfono: ")
        email = input("Ingrese el email: ")

        contacto = {
            "nombre": nombre,
            "telefono": telefono,
            "email": email
        }

        contactos.append(contacto)
        print("Contacto agregado correctamente ✅")

    # 3️⃣ Editar teléfono buscando por nombre
    elif opcion == "2":
        nombre_buscar = input("Ingrese el nombre del contacto: ")
        encontrado = False

        for contacto in contactos:
            if contacto["nombre"] == nombre_buscar:
                nuevo_telefono = input("Ingrese el nuevo teléfono: ")
                contacto["telefono"] = nuevo_telefono
                print("Teléfono actualizado correctamente 📞")
                encontrado = True
                break

        if not encontrado:
            print("Contacto no encontrado ❌")

    # 4️⃣ Mostrar todos los contactos
    elif opcion == "3":
        if not contactos:
            print("No hay contactos registrados.")
        else:
            print("\n--- LISTA DE CONTACTOS ---")
            for contacto in contactos:
                print(f"Nombre: {contacto['nombre']}")
                print(f"Teléfono: {contacto['telefono']}")
                print(f"Email: {contacto['email']}")
                print("-" * 30)

    # 5️⃣ Guardar y salir
    elif opcion == "4":
        with open("contactos.json", "w") as archivo:
            json.dump(contactos, archivo, indent=4)
        print("Contactos guardados correctamente. Hasta luego 👋")
        break

    else:
        print("Opción inválida.")
