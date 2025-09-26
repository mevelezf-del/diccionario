# 1. Crear un Diccionario
# Se crea un diccionario con información personal ficticia.
informacion_personal = {
    "nombre": "Esthefania Velez",
    "edad": 30,
    "ciudad": "Santa Rosa"
}

informacion_personal["profesion"] = "Ingeniera en Tecnologías de la Información"

print("Diccionario inicial:", informacion_personal)

# 2. Acceder y Modificar Valores
# Se accede al valor de la clave "ciudad" y se cambia por "Machala".
informacion_personal["ciudad"] = "Machala"

print("Diccionario con ciudad modificada:", informacion_personal)

# 3. Verificar Existencia de Claves
# Se comprueba si la clave "telefono" existe en el diccionario.
# Como no existe, se agrega con un número ficticio.
if "telefono" not in informacion_personal:
    informacion_personal["telefono"] = "0999999999"

print("Diccionario con teléfono añadido:", informacion_personal)

# 4. Eliminar una Clave
# Se elimina el par clave-valor correspondiente a "edad".
del informacion_personal["edad"]

# 5. Imprimir el Diccionario Final
# Se muestra el contenido fina del diccionario después de todas las operaciones.
print("\n--- Diccionario Final ---")
print(informacion_personal)