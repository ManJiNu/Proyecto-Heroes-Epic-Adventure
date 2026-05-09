from personaje import Personaje
from hollow import Hollow

class Batalla:
    def __init__(self, ciudad, jugador_personajes):
        self.hollow = Hollow(ciudad)                      # Crea el Hollow
        self.jugador_personajes = jugador_personajes      # Personajes del jugador
        self.personaje_jugador = jugador_personajes[0]    # Primer personaje del jugador
        self.turno = "jugador"                            # Empieza el jugador
        self.puntaje_jugador = 0                          # Puntaje del jugador
        self.puntaje_hollow = 0                           # Puntaje del Hollow

    def atacar(self):
        atacante = self.personaje_jugador
        defensor = self.hollow.personaje_actual
        daño = atacante.calcular_daño(defensor)           # Calcula el daño
        defensor.recibir_daño(daño)                       # Aplica el daño
        return daño
    
    def atacar_hollow(self):
        atacante = self.hollow.personaje_actual    # el hollow ataca
        defensor = self.personaje_jugador          # el jugador recibe
        daño = atacante.calcular_daño(defensor)    # calcula el daño
        defensor.recibir_daño(daño)                # aplica el daño
        return daño

    def jugador_sin_personajes(self, index=0):     # recursividad
        if index == len(self.jugador_personajes):  # caso base
            return True                            # todos en KO
        if not self.jugador_personajes[index].ko:  # si hay uno vivo
            return False
        return self.jugador_sin_personajes(index + 1)  # revisa el siguiente

    def hollow_sin_personajes(self, index=0):      # recursividad
        if index == len(self.hollow.personajes):   # caso base
            return True                            # todos en KO
        if not self.hollow.personajes[index].ko:   # si hay uno vivo
            return False
        return self.hollow_sin_personajes(index + 1)  # revisa el siguiente

    def hay_ganador(self):
        if self.jugador_sin_personajes():          # si jugador perdió
            return "hollow"
        if self.hollow_sin_personajes():           # si hollow perdió
            return "jugador"
        return None                                # nadie ganó aún
    
    def cambiar_personaje_hollow(self, index=0):       # recursividad
        if index == len(self.hollow.personajes):        # caso base: no hay más personajes
            return
        if not self.hollow.personajes[index].ko:        # si este no está en KO
            self.hollow.personaje_actual = self.hollow.personajes[index]  # lo pone como activo
            return
        self.cambiar_personaje_hollow(index + 1)        # revisa el siguiente
