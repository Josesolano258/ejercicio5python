📒 Agenda de Contactos en Python
📌 Descripción General

Este proyecto implementa una agenda digital en Python que permite registrar, editar, mostrar y guardar contactos usando un archivo JSON para persistencia de datos.

El programa funciona completamente desde consola y utiliza estructuras básicas que suelen salir en examen.

🎯 Objetivo del Programa

Permitir al usuario:

Guardar contactos de forma persistente

Modificar información existente

Consultar todos los datos almacenados

Manejar errores comunes de archivos

🧠 Conceptos Clave que Evalúan en Examen

Listas

Diccionarios

while True

try-except

with open()

json.load() y json.dump()

Búsqueda dentro de listas

⚙️ Requerimientos Funcionales

1️⃣ Cargar contactos desde contactos.json
2️⃣ Agregar un nuevo contacto
3️⃣ Editar el teléfono de un contacto existente
4️⃣ Mostrar todos los contactos
5️⃣ Guardar los cambios y salir

🗂️ Estructura de Datos Principal
📌 Lista de Diccionarios
contactos = [
    {
        "nombre": "Juan Perez",
        "telefono": "3001234567",
        "email": "juan@email.com"
    }
]


👉 Esto es CLAVE

La lista guarda muchos contactos

Cada diccionario es un contacto

🔁 Estructura del Menú (while True)
while True:
    print("1. Agregar contacto")
    print("2. Editar contacto")
    print("3. Mostrar contactos")
    print("4. Guardar y salir")

    opcion = input("Seleccione una opción: ")


📌 ¿Por qué while True?
Porque el programa debe ejecutarse hasta que el usuario decida salir.

📥 Cargar Archivo JSON
try:
    with open("contactos.json", "r") as archivo:
        contactos = json.load(archivo)
except FileNotFoundError:
    contactos = []


📌 Esto siempre cae en examen

Si el archivo no existe → lista vacía

El programa NO se rompe

➕ Agregar Contacto
contacto = {
    "nombre": nombre,
    "telefono": telefono,
    "email": email
}

contactos.append(contacto)


📌 Patrón importante:

Crear diccionario

Agregarlo a la lista

🔍 Buscar y Editar un Contacto
encontrado = False

for contacto in contactos:
    if contacto["nombre"] == nombre_buscar:
        contacto["telefono"] = nuevo_telefono
        encontrado = True
        break


📌 ESTRUCTURA DE ORO PARA EXAMEN

Recorrer lista

Comparar por clave

Modificar valor

Usar break

📃 Mostrar Contactos
for contacto in contactos:
    print(contacto["nombre"])
    print(contacto["telefono"])
    print(contacto["email"])


📌 Siempre con for
📌 Acceso con ["clave"]

💾 Guardar Información en JSON
with open("contactos.json", "w") as archivo:
    json.dump(contactos, archivo, indent=4)


📌 indent=4 = bonito + puntos extra visuales 😎

🚨 Errores Comunes que Debes Evitar

❌ Usar and cuando debe ser or
❌ No usar break al encontrar el dato
❌ Olvidar guardar antes de salir
❌ Comparar strings con números

🧠 Plantillas Mentales para el Examen
🔑 Plantilla JSON Base
try:
    with open("archivo.json") as f:
        datos = json.load(f)
except FileNotFoundError:
    datos = []

🔑 Plantilla Menú
while True:
    opcion = input()
    if opcion == "1":
        pass
    elif opcion == "2":
        pass
    elif opcion == "4":
        break

🔑 Plantilla Buscar + Modificar
for item in lista:
    if item["clave"] == valor:
        item["otra"] = nuevo
        break