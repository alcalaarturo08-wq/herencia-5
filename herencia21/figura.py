class Figura (object):
    def __init__(self,nombre):
        self.nombre=nombre
    def __str__(self):
        return self.nombre
    def Dibujar(self):
        print("dibujando")
    def EstablecerColor(self):
        print("seleccionando color")
    def ObteniendoColor(self):
        print("en busqueda del color")