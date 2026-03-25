from formulas import *

def calculos_despues_de_casos(Ac, Bc, Cc, Theta, Fc):
    # Calcular coeficientes rotados
    Ar_val = Ar(Ac, Bc, Cc, Theta)
    Br_val = Br(Ac, Bc, Cc, Theta)
    Cr_val = Cr(Ac, Bc, Cc, Theta)
    Fr_val = Fc

    # Calcular semiejes
    semieje_SH, semieje_SV = calcular_SH_SV(Fc, Ar_val, Cr_val)

    # Calcular vértices rotados
    vertices_rotados = {
        "V1_rotado": {"x": semieje_SH,  "y": 0},
        "V2_rotado": {"x": 0,           "y": semieje_SV},
        "V3_rotado": {"x": -semieje_SH, "y": 0},
        "V4_rotado": {"x": 0,           "y": -semieje_SV}
    }

    # Calcular vértices cartesianos
    vertices_cartesianos = rotar_vectores(vertices_rotados, Theta)
    '''print(vertices_rotados)
    print(vertices_cartesianos)
    print(vertices_cartesianos["V1_cartesiano"]["x"])'''
    # Calcular focos rotados
    focox_rotado, focoy_rotado = calcular_foco(semieje_SH, semieje_SV)
    focos_rotados = {
        "F1_rotado": {"x": focox_rotado, "y": focoy_rotado},
        "F2_rotado": {"x": -focox_rotado, "y": -focoy_rotado}
    }
    # Calcular focos en coordenadas cartesianas
    focos_cartesianos = rotar_vectores(focos_rotados, Theta)
    '''print(focos_rotados)
    print(focos_cartesianos)'''
    LR = lado_recto(semieje_SH, semieje_SV)
    
    if semieje_SV == semieje_SH:
        caso_semieje = "semieje_SV = semieje_SH"
        lado_recto_coordenadas = coordenadas_segmentos(Ac=Ac, Bc=Bc, Cc=Cc, Fc=Fc, 
                                V1x=vertices_cartesianos["V1_cartesiano"]["x"], 
                                V1y=vertices_cartesianos["V1_cartesiano"]["y"], 
                                V3x=vertices_cartesianos["V3_cartesiano"]["x"],
                                V3y=vertices_cartesianos["V3_cartesiano"]["y"],
                                fx=focos_cartesianos["F1_cartesiano"]["x"], 
                                fy=focos_cartesianos["F1_cartesiano"]["y"])
    elif semieje_SV > semieje_SH:
        caso_semieje = "semieje_SV > semieje_SH"
        lado_recto_coordenadas = coordenadas_segmentos(Ac=Ac, Bc=Bc, Cc=Cc, Fc=Fc, 
                                V1x=vertices_cartesianos["V1_cartesiano"]["x"], 
                                V1y=vertices_cartesianos["V1_cartesiano"]["y"], 
                                V3x=vertices_cartesianos["V3_cartesiano"]["x"],
                                V3y=vertices_cartesianos["V3_cartesiano"]["y"],
                                fx=focos_cartesianos["F1_cartesiano"]["x"], 
                                fy=focos_cartesianos["F1_cartesiano"]["y"])
    elif semieje_SH > semieje_SV:
        caso_semieje = "semieje_SH > semieje_SV"
        lado_recto_coordenadas = coordenadas_segmentos(Ac=Ac, Bc=Bc, Cc=Cc, Fc=Fc, 
                                V1x=vertices_cartesianos["V2_cartesiano"]["x"], 
                                V1y=vertices_cartesianos["V2_cartesiano"]["y"], 
                                V3x=vertices_cartesianos["V4_cartesiano"]["x"],
                                V3y=vertices_cartesianos["V4_cartesiano"]["y"],
                                fx=focos_cartesianos["F1_cartesiano"]["x"], 
                                fy=focos_cartesianos["F1_cartesiano"]["y"])
    #print("segmentos: ",segmentos)
    
    # Devolver todos los valores calculados en un diccionario
    return (
        Ar_val, Br_val, Cr_val,
        semieje_SH, semieje_SV,
        vertices_rotados, vertices_cartesianos,
        focox_rotado, focoy_rotado,
        focos_rotados, focos_cartesianos,
        lado_recto_coordenadas,LR,
        caso_semieje
    )