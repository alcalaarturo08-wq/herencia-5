from herencia22.circulo import Circulo
from herencia22.triangulo import Triangulo
from herencia22.rectangulo import Rectangulo
def main():
    print("*************************")
    cr=Circulo("Circulo", 8)
    cr.Dibujar()
    cr.EstablecerColor()
    cr.ObteniendoColor()
    print(cr)
    print("*************************")
    tr=Triangulo("Triangulo", 33,20 )
    tr.Dibujar()
    tr.EstablecerColor()
    tr.ObteniendoColor()
    print(tr)
    print("*************************")
    re=Rectangulo("Rectangulo", (2,2),(5,7))
    re.Dibujar()
    re.EstablecerColor()
    re.ObteniendoColor()
    print(re)
if __name__=='__main__':
    main()