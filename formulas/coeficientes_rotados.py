from formulas.funciones_trigonometricas import sin, cos

def Ar(Ac, Bc, Cc, Theta):
    return Ac * (cos(Theta) ** 2) + Bc * sin(Theta) * cos(Theta) + Cc * (sin(Theta) ** 2)

def Br( Ac, Bc, Cc, Theta):
    val = -2 * Ac * sin(Theta) * cos(Theta) + Bc * (cos(Theta) ** 2 - sin(Theta) ** 2) + 2 * Cc * sin(Theta) * cos(Theta)
    return  val 

def Cr(Ac, Bc, Cc, Theta):
    return Ac * (sin(Theta) ** 2) - Bc * sin(Theta) * cos(Theta) + Cc * (cos(Theta) ** 2)
