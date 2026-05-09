#En esta sección se utilizó programación orientada a objetos para organizar el código en una clase Personaje
class Personaje:
    def __init__(self, nombre, pelicula, rol, hp, atk, defensa, avatar):
        self.nombre = nombre        # Nombre del personaje
        self.pelicula = pelicula    # Película o serie
        self.rol = rol              # Atacante, Defensor, Balanceado
        self.hp_max = hp            # HP máximo
        self.hp = hp                # HP actual
        self.atk = atk              # Ataque
        self.defensa = defensa      # Defensa
        self.avatar = avatar        #avatar
        self.ko = False             # Si está eliminado
        self.capturado = False      # Si fue capturado del hollow

    # Aplica el daño recibido al personaje y lo marca como KO si su HP llega a cero
    def recibir_daño(self, daño):
        self.hp -= daño             # Resta el daño al HP
        if self.hp <= 0:            # Si el HP llega a 0
            self.hp = 0             # No puede ser negativo
            self.ko = True          # Marca como KO

    # Calcula el daño que este personaje le hace al enemigo usando la fórmula ATK - DEF
    def calcular_daño(self, enemigo):
        daño = self.atk - enemigo.defensa   # Fórmula del proyecto
        if daño < 1:                         # Daño mínimo es 1
            daño = 1
        return daño
    
    # Restaura el HP del personaje a su máximo y elimina el estado de KO
    def restaurar(self):
        self.hp = self.hp_max       # Restaura el HP al máximo
        self.ko = False             # Ya no está en KO