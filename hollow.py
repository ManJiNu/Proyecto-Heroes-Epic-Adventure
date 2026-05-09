import random
from personaje import Personaje
from personajes import leer_personajes

class Hollow:
    def __init__(self, ciudad):
        self.ciudad = ciudad                         # Ciudad donde vive
        self.personajes = self.asignar_personajes()  # Personajes aleatorios
        self.personaje_actual = self.personajes[0]   # Primer personaje

    def asignar_personajes(self):
        todos = leer_personajes()                    # Carga todos los personajes
        return random.sample(todos, 3)               # Elige 3 aleatorios

    def elegir_accion(self):
        return random.choice(["atacar", "cambiar"])  # Decisión aleatoria
    
    def cambiar_personaje_aleatorio(self):
        # Filtra los personajes disponibles: que no estén en KO, que no sean el actual y sin repetir nombres
        vistos = []
        disponibles = []
        for p in self.personajes:
            if not p.ko and p != self.personaje_actual and p.nombre not in vistos:
                vistos.append(p.nombre)      # Registra el nombre para no repetir
                disponibles.append(p)        # Agrega el personaje a disponibles
        if disponibles:                                          # Si hay personajes disponibles
            self.personaje_actual = random.choice(disponibles)  # Elige uno al azar

