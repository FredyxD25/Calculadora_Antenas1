import math
import sys, os, re
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from formatos import *
def calcular_tiempo_vertices(x, y, A, B, phiA, phiB, k, z, w, posicion_index=0):
    # Convertir grados a radianes si es necesario

    kz = k * z

    # Calcular el ángulo completo
    anguloA = math.radians(phiA)-kz
    anguloB = math.radians(phiB)-kz

    numerador   = x * B * math.cos(anguloB) - y * A * math.cos(anguloA)
    denominador = x * B * math.sin(anguloB) - y * A * math.sin(anguloA)

    if denominador == 0:
        raise ValueError("El denominador es cero, no se puede calcular atan.")
    
    # Lista de posiciones angulares
    posiciones = [0, math.radians(90), math.radians(180), math.radians(270)]
    
    if posicion_index < 0 or posicion_index >= len(posiciones):
        raise IndexError("posicion_index fuera de rango (debe ser 0-3).")
    
    t = (1 / w) * math.atan(numerador / denominador) + (posiciones[posicion_index]/w)
    return t

if __name__ == "__main__":
    
    vertices_cartesianos_phi_neg = {
        "V1_cartesiano": {"x": 1.747,  "y": 3.498},
        "V2_cartesiano": {"x": -4.395, "y": 2.195},
        "V3_cartesiano": {"x": -1.747, "y": -3.498},
        "V4_cartesiano": {"x": 4.395,  "y": -2.195}
    }

    # Orden específico de vértices y posiciones
    orden_vertices = ["V2_cartesiano", "V3_cartesiano", "V4_cartesiano", "V1_cartesiano"]
    posiciones_indices = [0,1,2,3]

    for vertice, posicion in zip(orden_vertices, posiciones_indices):
        coords = vertices_cartesianos_phi_neg[vertice]
        resultados = calcular_tiempo_vertices(
            x = -4.395, y = 2.195,
            A = 4.73, B = 4.11,
            phiA = 291.297, phiB = 31.75,
            k = 1.4891, z = 4.2076 /3, w = 446.7345e6,
            posicion_index = posicion
        )
        #print(f"x: {coords["x"]}, y:{coords["y"]}")
        print(f"{vertice} → {formato_ingenieria(resultados)} → indice: {posicion}")