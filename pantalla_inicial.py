import tkinter as tk
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageTk
from tkinter import messagebox
from pantalla_mapa import abrir_pantalla_mapa

def abrir_pantalla_inicial():
    #Ventana de pantalla inicial
    pantalla_inicial = tk.Tk()
    pantalla_inicial.title("Heroes Epic Adventure")
    pantalla_inicial.geometry("800x700")

    #Título en pantalla inicial
    titulo = tk.Label(pantalla_inicial, text = "Heroes Epic Adventure", font=("Arial", 24, "bold"))
    titulo.pack(pady=20)

    #Label para entrada de nombre del usuario
    label_nombre = tk.Label(pantalla_inicial, text= "Ingresa tu nombre: ", font=("Arial", 14))
    label_nombre.pack(pady=10)
    entrada_nombre = tk.Entry(pantalla_inicial, width=30, font=("Arial", 12))
    entrada_nombre.pack(pady=5)

    #Lista de personajes del juego
    personajes = ["Omni-Man", "Invencible", "Homelander", "Harley Quinn", "Joker",
    "Riddler", "Spiderman", "Black Cat", "Robin", "Hiedra Venenosa",
    "Duende Verde", "Atom Eve", "Peacemaker", "Wonder Woman", "Deadpool"]

    #Titulo de sección de personajes
    tk.Label(pantalla_inicial, text="Elige 3 personajes:", font=("Arial", 14)).pack(pady=10)

    # Frame para organizar en cuadrícula
    frame_personajes = tk.Frame(pantalla_inicial) #Crea contenedor en cuadrícula
    frame_personajes.pack() #Lo coloca en la ventana


    variables = [] #Lista para guardar True/False de cada personaje
    

    #Funcion que valida las tres elecciones de personajes
    def validar_seleccion(index=0, conteo=0):
        if index == len(variables):        # Caso base: revisó todas las variables
            return
    
        if variables[index].get():         # Si este personaje está seleccionado
            conteo += 1                    # Aumenta el conteo
    
        if conteo > 3:                     # Si hay más de 3 seleccionados
            variables[index].set(False)    # Desmarca  personaje
            return                         # Para la recursividad
    
        validar_seleccion(index + 1, conteo)  # Revisa el siguiente personaje

    #Define la función recursiva que crea los checkbutton
    def crear_checkbuttons(lista, index=0): #Función recursiva, empieza en índice 0
        if index == len(lista):  # caso base: ya procesó todos
            return
        var = tk.BooleanVar() #Variable True/False para este personaje
        variables.append(var) ## La guarda en la lista
        fila = index // 5 #Fila: cambia cada 5 personajes
        columna = index % 5 #Columna: va del 0 al 4
        #Crea el Checkbutton con el nombre del personaje y lo ubica en su fila y columna
        tk.Checkbutton(frame_personajes, text=lista[index], variable=var, command=validar_seleccion).grid(row=fila, column=columna, padx=10, pady=5)
        crear_checkbuttons(lista, index + 1)  # llamada recursiva, que llama al siguiente personaje
    crear_checkbuttons(personajes) #Llama a la función, arrancando desde el personaje 0


    #Lista de avatares
    avatares = ["Heroe", "Antiheroe", "Villain"]
    #Título de sección
    tk.Label(pantalla_inicial, text='Elige tu avatar:', font=("Arial",14)).pack(pady=10)

    #Variable que guarda el avatar seleccionado
    avatar_seleccionado = tk.StringVar()
    avatar_seleccionado.set(avatares[0]) #Selecciona el primer avatar por defecto

    #Frame para los avatares 
    frame_avatares = tk.Frame(pantalla_inicial)
    frame_avatares.pack()

    # Carga las imágenes de los avatares
    imagenes_avatares = {}
    rutas_avatares = {
        "Heroe": "avatares-pantalla-inicial/heroe.png",
        "Antiheroe": "avatares-pantalla-inicial/antiheroe.png",
        "Villain": "avatares-pantalla-inicial/villain.png"
    }

    # Crea botones con imagen para cada avatar
    def crear_botones_avatares(lista, index=0):
        if index == len(lista):                              # Caso base
            return
        nombre = lista[index]
        img = Image.open(rutas_avatares[nombre]).resize((80, 80))  # Carga y redimensiona
        foto = ImageTk.PhotoImage(img)
        imagenes_avatares[nombre] = foto                     # Guarda referencia

        def seleccionar_avatar(n=nombre):
            avatar_seleccionado.set(n)                       # Actualiza el avatar seleccionado
            for btn in botones_avatares.values():
                btn.config(relief="flat", bg="SystemButtonFace")  # Resetea todos
            botones_avatares[n].config(relief="sunken", bg="lightblue")  # Resalta el elegido

        btn = tk.Button(frame_avatares, image=foto, command=seleccionar_avatar, relief="flat")
        btn.pack(side="left", padx=20)
        tk.Label(frame_avatares, text=nombre, font=("Arial", 10)).pack(side="left", padx=5)
        botones_avatares[nombre] = btn
        crear_botones_avatares(lista, index + 1)             # Llamada recursiva

    botones_avatares = {}
    crear_botones_avatares(avatares)
        
    #Frame para botones
    frame_botones = tk.Frame(pantalla_inicial)
    frame_botones.pack(pady=20)

    #Función del boton Inciar
    def iniciar_juego():
        nombre = entrada_nombre.get() #Obtiene el nombre del jugador
        elegidos = [personajes[i] for i in range(len(personajes)) if variables[i].get()] # Obtiene los personajes seleccionados
        #Validaciones
        if nombre == "":
            messagebox.showwarning("Aviso", "Por Favor, Ingresa tu nombre") # Muestra advertencia si no se ingresa el nombre
            return
        if len(elegidos) != 3:
            messagebox.showwarning("Aviso", "Por Favor, Seleccione tres personajes") #Muestra advertencia si no se eligen tres personajes
            return
        pantalla_inicial.destroy() #Cierra la pantalla de inicio
        abrir_pantalla_mapa(nombre, elegidos, avatar_seleccionado.get()) #Abre la pantalla del mapa

    #Función del botón About, este muestra información general del proyecto
    def about():
        messagebox.showinfo("About", 
        " Heroes Epic Adventure\n\n"
        "En un universo donde los Huecos han fragmentado los mundos y capturado "
        "a los personajes más poderosos, tú eres el único Guardián capaz de "
        "restaurar el orden. Este juego fue desarrollado por Manfred Jiménez Núñez como "
        "parte del Proyecto del curso CE-1101 Introducción a la Programación "
        "de la carrera de Ingeniería en Computadores.\n\n"
        "El juego simula dinámicas de batalla por turnos donde el jugador debe "
        "seleccionar su equipo de 3 personajes y enfrentarse a 5 Huecos en "
        "distintas tierras. Al derrotar a un enemigo, su personaje se une a tu "
        "equipo. El objetivo es derrotar a todos los Huecos y restaurar "
        "la narrativa original de las historias.\n\n"
        "Curso: CE-1101 Introducción a la Programación\n"
        "Instituto Tecnológico de Costa Rica\n"
        "I Semestre 2026"
        )

    #Botones
    tk.Button(frame_botones, text="INICIAR", font=("Arial", 14), command=iniciar_juego).grid(row=0, column = 0, padx=20) #Al presionar boton llama a la funcion de iniciar_juego
    tk.Button(frame_botones, text="ABOUT", font=("Arial", 14), command=about).grid(row=0, column = 1, padx=20)

    pantalla_inicial.mainloop()

