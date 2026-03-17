from herencia21.figura import Figura
class Rectangulo(Figura):
    def __init__(self,nombre,punto1,punto2):
        super().__init__(nombre)
        self.punto1=punto1
        self.punto2=punto2
    def __str__(self):
        return super().__str__()+" punto 1: "+str(self.punto1)+" punto 2: "+str(self.punto2)
