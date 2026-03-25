import math
try:
    from formulas.funciones_trigonometricas import sin, cos, tan, asin, acos, atan
except:
    from funciones_trigonometricas import sin, cos, tan, asin, acos, atan

def calcular_amplitud_A(B, phiA, phiB, theta):

    a = 1
    b = B * (-2 * cos(phiA - phiB)) / (tan(2 * theta - 180))
    c = -B**2

    # Fórmula general
    discriminante = b**2 - 4*a*c
    if discriminante < 0:
        return None  # No hay solución real

    A1 = (-b + math.sqrt(discriminante)) / (2*a)
    A2 = (-b - math.sqrt(discriminante)) / (2*a)

    resultado = (A1, "Acerca al observador | Derecha",
                 A2, "Aleja del observador | Izquierda")
    return resultado

def calcular_amplitud_B(A, phiA, phiB, theta):
    a = -1
    b = A * (-2 * cos(phiA - phiB)) / (tan(2 * theta - 180))
    c = A**2

    discriminante = b**2 - 4*a*c
    if discriminante < 0:
        return None  # No hay solución real

    B1 = (-b + math.sqrt(discriminante)) / (2*a)
    B2 = (-b - math.sqrt(discriminante)) / (2*a)

    return (B1, "Acerca al observador | Derecha",
            B2, "Aleja del observador | Izquierda")

if __name__ == "__main__":
    # Ejemplo de uso
    A = 4.73
    B = 4.13
    phiA = 291.297
    phiB = 31.73
    Theta = 63.46

    (A1, condicion_A1, A2, condicion_A2) = calcular_amplitud_A(B=B, phiA=phiA, phiB=phiB, theta=Theta)
    (B1, condicion_B1, B2, condicion_B2) = calcular_amplitud_B(A=A, phiA=phiA, phiB=phiB, theta=Theta)

    print(f"Soluciones para A:")
    print(f"  A1 = {A1:.4f}  |  Condición A1: {condicion_A1}")
    print(f"  A2 = {A2:.4f}  |  Condición A2: {condicion_A2}")

    print(f"Soluciones para B:")
    print(f"  B1 = {B1:.4f}  |  Condición B1: {condicion_B1}")
    print(f"  B2 = {B2:.4f}  |  Condición B2: {condicion_B2}")
