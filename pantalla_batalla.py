import tkinter as tk
from tkinter import messagebox
from batalla import Batalla
from personajes import leer_personajes
from hollow import Hollow
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))  # Cambia al directorio del script
from PIL import Image, ImageTk

def abrir_batalla(ciudad, nombre, elegidos, avatar):
    # Carga los personajes del jugador con sus estadísticas
    todos = leer_personajes()
    jugador_personajes = [p for p in todos if p.nombre in elegidos]  # Filtra los elegidos
    
    # Crea la batalla
    batalla = Batalla(ciudad, jugador_personajes)
    
    # Crea la ventana de batalla
    pantalla_batalla = tk.Tk()
    pantalla_batalla.title(f"Batalla en {ciudad}")
    pantalla_batalla.geometry("800x700")
    
    # Muestra el avatar del jugador en la esquina superior izquierda
    img_avatar = Image.open(f"avatares-pantalla-inicial/{avatar.lower()}.png").resize((60, 60))
    foto_avatar = ImageTk.PhotoImage(img_avatar)
    label_avatar = tk.Label(pantalla_batalla, image=foto_avatar)
    label_avatar.image = foto_avatar
    label_avatar.place(x=10, y=10)  # Esquina superior izquierda
    
    # Título de la batalla
    tk.Label(pantalla_batalla, text=f"Batalla en {ciudad}", font=("Arial", 24, "bold")).pack(pady=20)
    
    # Label de puntaje
    label_puntaje = tk.Label(pantalla_batalla, 
    text=f"Puntaje - {nombre}: {batalla.puntaje_jugador}  |  Hollow: {batalla.puntaje_hollow}", 
    font=("Arial", 12))
    label_puntaje.pack()
    
    # Frame principal que contiene info de jugador y hollow
    frame_principal = tk.Frame(pantalla_batalla)
    frame_principal.pack(pady=20)
    
    # Frame con información del jugador
    frame_jugador = tk.Frame(frame_principal)
    frame_jugador.grid(row=0, column=0, padx=50)
    
    # Labels que muestran la información del personaje activo del jugador
    tk.Label(frame_jugador, text=f"Jugador: {nombre}", font=("Arial", 14, "bold")).pack()
    label_personaje_jugador = tk.Label(frame_jugador, text=batalla.personaje_jugador.nombre, font=("Arial", 12))
    label_personaje_jugador.pack()
    label_hp_jugador = tk.Label(frame_jugador, text=f"HP: {batalla.personaje_jugador.hp}/{batalla.personaje_jugador.hp_max}", font=("Arial", 12))
    label_hp_jugador.pack()

    # Imagen del personaje del jugador
    img_jugador = Image.open(batalla.personaje_jugador.avatar).resize((100, 100))
    imagen_jugador = ImageTk.PhotoImage(img_jugador)
    label_imagen_jugador = tk.Label(frame_jugador, image=imagen_jugador)
    label_imagen_jugador.image = imagen_jugador  # Evita que el garbage collector elimine la imagen
    label_imagen_jugador.pack() 
    
    # Frame con información del hollow
    frame_hollow = tk.Frame(frame_principal)
    frame_hollow.grid(row=0, column=1, padx=50)
    
    # Labels que muestran la información del personaje activo del Hollow
    tk.Label(frame_hollow, text=f"Hollow: {ciudad}", font=("Arial", 14, "bold")).pack()
    label_personaje_hollow = tk.Label(frame_hollow, text=batalla.hollow.personaje_actual.nombre, font=("Arial", 12))
    label_personaje_hollow.pack()
    label_hp_hollow = tk.Label(frame_hollow, text=f"HP: {batalla.hollow.personaje_actual.hp}/{batalla.hollow.personaje_actual.hp_max}", font=("Arial", 12))
    label_hp_hollow.pack()

    # Imagen del personaje del hollow
    img_hollow = Image.open(batalla.hollow.personaje_actual.avatar).resize((100, 100))
    imagen_hollow = ImageTk.PhotoImage(img_hollow)
    label_imagen_hollow = tk.Label(frame_hollow, image=imagen_hollow)
    label_imagen_hollow.image = imagen_hollow  # Evita que el garbage collector elimine la imagen
    label_imagen_hollow.pack()

    # Funcion que actualiza los labels de HP y personaje activo
    def actualizar_labels():
        label_personaje_jugador.config(text=batalla.personaje_jugador.nombre)
        label_hp_jugador.config(text=f"HP: {batalla.personaje_jugador.hp}/{batalla.personaje_jugador.hp_max}")
        label_personaje_hollow.config(text=batalla.hollow.personaje_actual.nombre)
        label_hp_hollow.config(text=f"HP: {batalla.hollow.personaje_actual.hp}/{batalla.hollow.personaje_actual.hp_max}")
        label_puntaje.config(text=f"Puntaje - {nombre}: {batalla.puntaje_jugador}  |  Hollow: {batalla.puntaje_hollow}")
        # Actualiza imagen del jugador
        img_j = Image.open(batalla.personaje_jugador.avatar).resize((100, 100))
        nueva_imagen_jugador = ImageTk.PhotoImage(img_j)
        label_imagen_jugador.config(image=nueva_imagen_jugador)
        label_imagen_jugador.image = nueva_imagen_jugador
        # Actualiza imagen del hollow
        img_h = Image.open(batalla.hollow.personaje_actual.avatar).resize((100, 100))
        nueva_imagen_hollow = ImageTk.PhotoImage(img_h)
        label_imagen_hollow.config(image=nueva_imagen_hollow)
        label_imagen_hollow.image = nueva_imagen_hollow

    # Funcion que selecciona el personaje elegido
    def seleccionar_personaje(personaje, ventana):
        if personaje.capturado:                # Si el personaje fue capturado del hollow
            personaje.restaurar()              # Restaura su vida al máximo
            personaje.capturado = False        # Ya no es capturado, es del jugador
        batalla.personaje_jugador = personaje  # Cambia el personaje activo
        actualizar_labels()                    # Actualiza los labels
        ventana.destroy()                      # Cierra la ventana de cambio

    # Funcion que muestra la ventana de cambio de personaje
    def cambiar_personaje():
        ventana_cambio = tk.Toplevel(pantalla_batalla) # Ventana emergente
        ventana_cambio.title("Cambiar Personaje")
        ventana_cambio.geometry("300x300")
        
        tk.Label(ventana_cambio, text="Elige un personaje:", font=("Arial", 14)).pack(pady=10)
        
        # Función que muestra los personajes disponibles recursivamente
        def mostrar_personajes(lista, index=0, nombres_vistos=None):
            if nombres_vistos is None:
                nombres_vistos = []                    # Inicializa la lista de nombres vistos
            if index == len(lista):                    # Caso base
                return
            personaje = lista[index]
            if (not personaje.ko or personaje.capturado) and personaje.nombre not in nombres_vistos:  # Muestra vivos y capturados sin repetir
                nombres_vistos.append(personaje.nombre)                       # Registra el nombre
                if not personaje.ko:                                          # Si está vivo
                    tk.Button(ventana_cambio,
                        text=f"{personaje.nombre} HP:{personaje.hp}/{personaje.hp_max}",
                        font=("Arial", 12),
                        command=lambda p=personaje: seleccionar_personaje(p, ventana_cambio)
                    ).pack(pady=5)
                else:                                                         # Si está en KO
                    tk.Button(ventana_cambio,
                        text=f"{personaje.nombre} HP:{personaje.hp}/{personaje.hp_max} (KO)",
                        font=("Arial", 12),
                        command=lambda p=personaje: seleccionar_personaje(p, ventana_cambio)
                    ).pack(pady=5)
            mostrar_personajes(lista, index + 1, nombres_vistos)            # Llamada recursiva
        mostrar_personajes(batalla.jugador_personajes)

    # Funcion que maneja el turno de ataque
    def atacar_turno():
        daño_jugador = batalla.atacar()         # Jugador ataca al hollow y calcula el daño

        # Verifica si el personaje del hollow fue noqueado tras el ataque
        if batalla.hollow.personaje_actual.ko:
            personaje_capturado = batalla.hollow.personaje_actual          # Guarda referencia
            nombre_noqueado = personaje_capturado.nombre                   # Guarda el nombre
            batalla.puntaje_jugador += 1                                   # Suma un punto al jugador
            personaje_capturado.capturado = True                           # Marca como capturado
            if personaje_capturado in batalla.hollow.personajes:           # Verifica que esté en la lista
                batalla.hollow.personajes.remove(personaje_capturado)      # Lo elimina del hollow
            batalla.jugador_personajes.append(personaje_capturado)         # Lo agrega al jugador
            batalla.hollow.cambiar_personaje_aleatorio()                   # El hollow cambia

            # Verifica si el hollow se quedó sin personajes ANTES de restaurar
            if batalla.hollow_sin_personajes():          
                actualizar_labels()
                messagebox.showinfo("¡Ganaste!", f"¡Derrotaste al Hollow!\nPuntaje: {batalla.puntaje_jugador}")
                pantalla_batalla.destroy()          # Cierra la ventana de batalla
                return                                                  # Termina el turno
            messagebox.showinfo("¡KO!", f"¡Noqueaste a {nombre_noqueado}!\n{nombre_noqueado} se une a tu equipo!")

        accion_hollow = batalla.hollow.elegir_accion()  # El hollow decide aleatoriamente

        if accion_hollow == "atacar":
            daño_hollow = batalla.atacar_hollow()       # El hollow ataca al jugador
            if batalla.personaje_jugador.ko:
                batalla.puntaje_hollow += 1             # Suma un punto al hollow
                personaje_perdido = batalla.personaje_jugador                        # Guarda referencia al personaje perdido
                if personaje_perdido in batalla.jugador_personajes:      # Verifica que esté en la lista
                    batalla.jugador_personajes.remove(personaje_perdido) # Lo elimina del equipo del jugador
                personaje_perdido.restaurar()                            # Restaura su vida al máximo
                personaje_perdido.capturado = False                      # Ya no es capturado
                batalla.hollow.personajes.append(personaje_perdido)      # Lo agrega al equipo del hollow
                messagebox.showwarning("¡KO!", "¡Tu personaje fue noqueado! Elige otro.")
                for p in batalla.jugador_personajes:    # Busca el primer personaje vivo
                    if not p.ko:
                        batalla.personaje_jugador = p   # Asigna el personaje vivo como activo
                        break
        else:
            personaje_anterior = batalla.hollow.personaje_actual.nombre  # Guarda el actual
            batalla.hollow.cambiar_personaje_aleatorio()                  # Cambia aleatoriamente
            if batalla.hollow.personaje_actual.nombre != personaje_anterior:  # Si realmente cambió
                messagebox.showinfo("Hollow", f"¡El Hollow cambió a {batalla.hollow.personaje_actual.nombre}!")

        actualizar_labels()                     # Refresca la información visual en pantalla

        ganador = batalla.hay_ganador()         # Verifica si alguno se quedó sin personajes
        if ganador == "hollow":
            messagebox.showinfo("Perdiste", f"El Hollow te ha derrotado\nPuntaje: {batalla.puntaje_jugador}")
            pantalla_batalla.destroy()          # Cierra la ventana de batalla
    
    # Frame para los botones de acción
    frame_botones = tk.Frame(pantalla_batalla)
    frame_botones.pack(pady=20)
    
    # Botones de acción
    tk.Button(frame_botones, text="ATACAR", font=("Arial", 14), width=15,
        command=atacar_turno).grid(row=0, column=0, padx=20)
    tk.Button(frame_botones, text="CAMBIAR PERSONAJE", font=("Arial", 14),
        width=20, command=cambiar_personaje).grid(row=0, column=1, padx=20)
    
    pantalla_batalla.mainloop()                # Mantiene la ventana abierta