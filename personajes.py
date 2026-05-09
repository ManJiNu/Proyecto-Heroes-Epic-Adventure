from personaje import Personaje

#Por medio de esta funcion se obtiene todos los datos relacionados a los personajes que estan almacenados en un archivo tipo txt
def leer_personajes():
    personajes = []                              # Lista vacía para guardar los personajes
    with open("personajes.txt", "r") as archivo: # Abre el archivo
        lineas = archivo.readlines()             # Lee todas las líneas
        lineas = lineas[1:]                      # Ignora la primera línea (encabezado)
        for linea in lineas:                     # Recorre cada línea
            datos = linea.strip().split(",")     # Separa por comas y limpia las cadenas
            personaje = Personaje(               # Crea un objeto Personaje
                datos[0],                        # Nombre del personaje
                datos[1],                        # Pelicula
                datos[2],                        # Rol
                int(datos[3]),                   # Puntos de vida
                int(datos[4]),                   # Ataque
                int(datos[5]),                   # Defensa
                datos[6].strip()                  # Avatar
            )
            personajes.append(personaje)         # Lo agrega a la lista
    return personajes

