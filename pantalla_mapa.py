import tkinter as tk
from pantalla_batalla import abrir_batalla

# Funcion para crear pantalla de mapa
def abrir_pantalla_mapa(nombre, elegidos, avatar):
    # Crea la ventana de inicio
    pantalla_mapa = tk.Tk()
    pantalla_mapa.title("Mapa de Tierras")
    pantalla_mapa.geometry("800x700")
    #Título
    tk.Label(pantalla_mapa, text ="Mapa de Tierras", font=("Arial", 24, "bold")).pack(pady=20)
    #Muestra el nombre del jugador
    tk.Label(pantalla_mapa, text=f"Jugador: {nombre}", font =("Arial", 14)).pack()

    # Lista de ciudades del Juego
    ciudades = ["Gotham City", "Nueva York", "Metropolis", "Ciudad Viltrumita", "Themyscira"]

    # Frame para los botones
    frame_ciudades = tk.Frame(pantalla_mapa)
    frame_ciudades.pack(pady=20)

    # Crea los botones de cada ciudad por medio de recursividad
    def crear_botones_ciudades(lista, index=0):
        if index == len(lista):        # Caso base
            return
        tk.Button(frame_ciudades, text=lista[index], font=("Arial", 16), width=20, command= lambda c=lista[index]: ir_a_batalla(c, nombre, elegidos, avatar)).pack(pady=10)
        crear_botones_ciudades(lista, index + 1)  # Llamada recursiva, donde se suma una unidad la parámetro index
    crear_botones_ciudades(ciudades)

    def ir_a_batalla(ciudad, nombre, elegidos, avatar):
        pantalla_mapa.destroy()
        abrir_batalla(ciudad, nombre, elegidos, avatar)
    pantalla_mapa.mainloop()