from formulas.funciones_trigonometricas import sin, cos, tan, asin, acos, atan
import math

# --- Cálculo de φA cuando es desconocido ---

def phiA_desde_theta(Ac, Cc, Theta, A, B, phiB):

    if Theta == 0:
        # Sin rotación: los ángulos φA y φB coinciden
        phiA_pos = phiB
        phiA_neg = phiB
        resultado = (phiA_pos, phiA_neg)
        return resultado

    elif Theta == 90:
        # Rotación de 90°: los ejes se intercambian
        phiA_pos = phiB + 90
        phiA_neg = phiB - phiA_pos
        resultado = (phiA_pos, phiA_neg)
        return resultado
    
    if 0 < Theta < 45:
        term = (-1 * A * B * (Ac - Cc) * tan((2 * Theta ))) / 2
        term = max(min(term, 1), -1)  # limitar el dominio de acos
        phiA_pos = acos(term) + phiB
        phiA_neg = -acos(term) + phiB
        resultado = (phiA_pos, phiA_neg)
        return resultado
        
    elif 45 <= Theta < 90:
        term = (-1 * A * B * (Ac - Cc) * tan((2 * Theta - 180))) / 2
        term = max(min(term, 1), -1)  # limitar el dominio de acos
        phiA_pos = acos(term) + phiB
        phiA_neg = -acos(term) + phiB
        resultado = (phiA_pos, phiA_neg)
        return resultado
                    
    # Caso 1: φA_pos dentro de [0,360] y φA_neg dentro de [-360,0)
    if (0 < phiA_pos <= 360) and (-360 <= phiA_neg < 0):
        resultado = (phiA_pos, phiA_neg + 360)
        return resultado

    # Caso 2: φA_pos dentro de [0,360] y φA_neg menor que -360
    elif (0 < phiA_pos <= 360) and (phiA_neg < -360):
        resultado = (phiA_pos, phiA_neg + 2*360)
        return resultado

    # Caso 3: φA_pos mayor que 360 y φA_neg dentro de [-360,0)
    elif (phiA_pos > 360) and (-360 <= phiA_neg < 0):
        resultado = (phiA_pos - 360, phiA_neg + 360)
        return resultado

    # Caso 4: φA_pos mayor que 360 y φA_neg menor que -360
    elif (phiA_pos > 360) and (phiA_neg < -360):
        resultado = (phiA_pos - 360, phiA_neg + 2*360)
        return resultado

    # Caso 5: φA_pos dentro de [0,360] y φA_neg >= 0 (ambos positivos)
    elif (0 < phiA_pos <= 360) and (0 <= phiA_neg <= 360):
        resultado = (phiA_pos, phiA_neg)
        return resultado

    # Caso 6: φA_pos > 360 y φA_neg >= 0
    elif (phiA_pos > 360) and (0 <= phiA_neg <= 360):
        resultado = (phiA_pos - 360, phiA_neg)
        return resultado

    # Caso 7: φA_pos < 0 y φA_neg dentro de [-360,0)
    elif (phiA_pos < 0) and (-360 <= phiA_neg < 0):
        resultado = (phiA_pos + 360, phiA_neg + 360)
        return resultado

    # Caso 8: φA_pos < 0 y φA_neg < -360
    elif (phiA_pos < 0) and (phiA_neg < -360):
        resultado = (phiA_pos + 360, phiA_neg + 2*360)
        return resultado

    # Caso 9: φA_pos > 720 o φA_neg < -720 (valores fuera de todo rango)
    elif (phiA_pos > 720) or (phiA_neg < -720):
        resultado = (phiA_pos % 360, phiA_neg % 360)
        return resultado

    # Caso 10: Ninguno coincide — fuera del rango esperado
    else:
        return ("Fuera de rango", phiA_pos, phiA_neg)

        
# --- Cálculo de φB cuando es desconocido ---

def phiB_desde_theta(Ac, Cc, Theta, A, B, phiA):
    
    
    if Theta == 0:
        # Sin rotación: los ángulos φA y φB coinciden
        phiB_pos = phiA
        phiB_neg = phiA
        resultado = (phiB_pos, phiB_neg)
        return resultado

    elif Theta == 90:
        # Rotación de 90°: los ejes se intercambian
        phiB_pos = phiA + 90
        phiB_neg = phiA + 90
        resultado = (phiB_pos, phiB_neg)
        return resultado
    
    elif 0 < Theta < 45:
        term = (-A * B * (Ac - Cc) * tan((2 * Theta ))) / 2
        term = max(min(term, 1), -1)
        phiB_pos = acos(term) + phiA
        phiB_neg = -acos(term) + phiA
        resultado = (phiB_pos, phiB_neg)
        return resultado
        
    elif 45 <= Theta < 90:
        term = (-A * B * (Ac - Cc) * tan((2 * Theta - 180))) / 2
        term = max(min(term, 1), -1)
        phiB_pos = acos(term) + phiA
        phiB_neg = -acos(term) + phiA
        resultado = (phiB_pos, phiB_neg)
        return resultado

    # Caso 1: φB_pos dentro de [0,360] y φB_neg dentro de [-360,0)
    if (0 <= phiB_pos <= 360) and (-360 <= phiB_neg < 0):
        resultado = (phiB_pos, phiB_neg + 360)
        return resultado

    # Caso 2: φB_pos dentro de [0,360] y φB_neg menor que -360
    elif (0 <= phiB_pos <= 360) and (phiB_neg < -360):
        resultado = (phiB_pos, phiB_neg + 2*360)
        return resultado

    # Caso 3: φB_pos mayor que 360 y φB_neg dentro de [-360,0)
    elif (phiB_pos > 360) and (-360 <= phiB_neg < 0):
        resultado = (phiB_pos - 360, phiB_neg + 360)
        return resultado

    # Caso 4: φB_pos mayor que 360 y φB_neg menor que -360
    elif (phiB_pos > 360) and (phiB_neg < -360):
        resultado = (phiB_pos - 360, phiB_neg + 2*360)
        return resultado

    # Caso 5: φB_pos dentro de [0,360] y φB_neg >= 0 (ambos en rango positivo)
    elif (0 <= phiB_pos <= 360) and (0 <= phiB_neg <= 360):
        resultado = (phiB_pos, phiB_neg)
        return resultado

    # Caso 6: φB_pos > 360 y φB_neg >= 0
    elif (phiB_pos > 360) and (0 <= phiB_neg <= 360):
        resultado = (phiB_pos - 360, phiB_neg)
        return resultado

    # Caso 7: φB_pos < 0 y φB_neg dentro de [-360,0)
    elif (phiB_pos < 0) and (-360 <= phiB_neg < 0):
        resultado = (phiB_pos + 360, phiB_neg + 360)
        return resultado

    # Caso 8: φB_pos < 0 y φB_neg < -360
    elif (phiB_pos < 0) and (phiB_neg < -360):
        resultado = (phiB_pos + 360, phiB_neg + 2*360)
        return resultado

    # Caso 9: φB_pos > 720 o φB_neg < -720 (valores fuera de todo rango)
    elif (phiB_pos > 720) or (phiB_neg < -720):
        resultado = (phiB_pos % 360, phiB_neg % 360)
        return resultado

    # Caso 10: ninguno coincide
    else:
        return ("Fuera de rango", phiB_pos, phiB_neg)


# --- Cálculo de theta cuando es desconocido ---
def calcular_theta(Ac, Bc, Cc):
    relacion = Bc / (Ac - Cc)
    if Ac == Cc:
        return 45.0, "Caso 3: Ac = Cc", "0° < θ < 45°"
    if relacion > 0:
        return 0.5 * math.degrees(math.atan(relacion)), "Caso 1: Bc/(Ac-Cc) > 0", "0° < θ < 45°"
    elif relacion < 0:
        return 0.5 * (180 + math.degrees(math.atan(relacion))), "Caso 2: Bc/(Ac-Cc) < 0", "45° < θ < 90°"
    else:
        return 0.0, "Caso indefinido", "—"