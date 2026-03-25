import math
import numpy as np
import sympy as sp

try:
    from formatos import *
    from .funciones_trigonometricas import *
except:
    import sys, os
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
    from formatos import *
    from formulas.funciones_trigonometricas import *

def campo_electrico(A, B, phiA=None, phiB=None, w=None, k=None, z=None, t=None,
                    direccion_A="ax", direccion_B="ay"):
    
    # --- Validación de direcciones ---
    direcciones_validas = {"ax", "ay", "az", "-ax", "-ay", "-az"}
    if direccion_A not in direcciones_validas or direccion_B not in direcciones_validas:
        raise ValueError("Las direcciones deben ser 'ax', 'ay', 'az', '-ax', '-ay' o '-az'.")

    base_A = direccion_A.replace("-", "")
    base_B = direccion_B.replace("-", "")
    if base_A == base_B:
        raise ValueError(f"No se pueden usar dos componentes en la misma dirección: '{direccion_A}' y '{direccion_B}'")

    # --- Signos de cada dirección ---
    signo_A = -1 if direccion_A.startswith("-") else 1
    signo_B = -1 if direccion_B.startswith("-") else 1
    
    if phiA < 0:
        phiA += 360
    if phiB < 0:
        phiB += 360

    # --- Variables simbólicas si no se definen ---
    phiA_val = sp.Symbol(str({phiA}), real=True) if w is None else sp.rad(phiA) if isinstance(phiA, (int, float, np.float64)) else phiA or 0
    phiB_val = sp.Symbol(str({phiB}), real=True) if w is None else sp.rad(phiB) if isinstance(phiB, (int, float, np.float64)) else phiB or 0
    w_sym = sp.Symbol('w', real=True) if w is None else w
    t_sym = sp.Symbol('t', real=True) if t is None else t
    k_sym = sp.Symbol('k', real=True) if k is None else k
    z_sym = sp.Symbol('z', real=True) if z is None else z

    # --- Cálculo de componentes ---
    componente_A = signo_A * A * sp.cos(w_sym * t_sym - k_sym * z_sym + phiA_val)
    componente_B = signo_B * B * sp.cos(w_sym * t_sym - k_sym * z_sym + phiB_val)

    # --- Asignación de componentes ---
    Ex, Ey, Ez = 0, 0, 0
    if base_A == "ax": Ex += componente_A
    elif base_A == "ay": Ey += componente_A
    elif base_A == "az": Ez += componente_A

    if base_B == "ax": Ex += componente_B
    elif base_B == "ay": Ey += componente_B
    elif base_B == "az": Ez += componente_B

    # --- Vector resultante ---
    E_cap = sp.Matrix([Ex, Ey, Ez])

    return Ex, Ey, Ez, E_cap

def campo_magnetico_desde_electrico(Ex, Ey, Ez, eta=None):

    # --- Dirección de propagación (por defecto +z) ---
    # Si una componente es cero, se asume que la onda se propaga perpendicular a esa dirección
    if Ex == 0:
        k_hat = sp.Matrix([1, 0, 0])
    elif Ey == 0:
        k_hat = sp.Matrix([0, 1, 0])
    elif Ez == 0:
        k_hat = sp.Matrix([0, 0, 1])
    else:
        # Si no hay ceros, se asume propagación en +z
        k_hat = sp.Matrix([0, 0, 1])

    # --- Impedancia del medio ---
    eta_sym = sp.Symbol('η', real=True) if eta is None else eta

    # --- Campo eléctrico como vector ---
    E = sp.Matrix([Ex, Ey, Ez])

    # --- Campo magnético por producto cruzado ---
    H = k_hat.cross(E) / eta_sym

    # --- Retorno simplificado ---
    return tuple(sp.simplify(H[i]) for i in range(3)) + (sp.simplify(H),)

def campo_magnetico(A, B, phiA=None, phiB=None, w=None, k=None, z=None, t=None,
                    direccion_A="ax", direccion_B="ay"):

    Hx, Hy, Hz = 0, 0, 0

    # --- Validación de direcciones ---
    direcciones_validas = {"ax", "ay", "az", "-ax", "-ay", "-az"}
    if direccion_A not in direcciones_validas or direccion_B not in direcciones_validas:
        raise ValueError("Las direcciones deben ser 'ax', 'ay', 'az', '-ax', '-ay' o '-az'.")

    # --- Quitar el signo para verificar duplicados ---
    base_A = direccion_A.replace("-", "")
    base_B = direccion_B.replace("-", "")
    if base_A == base_B:
        raise ValueError(f"No se pueden usar dos componentes en la misma dirección: '{direccion_A}' y '{direccion_B}'")

    # --- Signos de cada dirección ---
    signo_A = -1 if direccion_A.startswith("-") else 1
    signo_B = -1 if direccion_B.startswith("-") else 1
    
    if phiA < 0:
        phiA += 360
    if phiB < 0:
        phiB += 360

    # --- Variables simbólicas si no se definen ---
    phiA_val = sp.Symbol(str({phiA}), real=True) if w is None else sp.rad(phiA) if isinstance(phiA, (int, float, np.float64)) else phiA or 0
    phiB_val = sp.Symbol(str({phiB}), real=True) if w is None else sp.rad(phiB) if isinstance(phiB, (int, float, np.float64)) else phiB or 0
    w_sym = sp.Symbol('w', real=True) if w is None else w
    t_sym = sp.Symbol('t', real=True) if t is None else t
    k_sym = sp.Symbol('k', real=True) if k is None else k
    z_sym = sp.Symbol('z', real=True) if z is None else z

    # --- Componentes ---
    componente_A = signo_A * A * sp.cos(w_sym * t_sym - k_sym * z_sym + phiA_val)
    componente_B = signo_B * B * sp.cos(w_sym * t_sym - k_sym * z_sym + phiB_val)

    # --- Asignación de componentes ---
    if base_A == "ax":
        Hx = componente_A
    elif base_A == "ay":
        Hy = componente_A
    elif base_A == "az":
        Hz = componente_A

    if base_B == "ax":
        Hx = componente_B
    elif base_B == "ay":
        Hy = componente_B
    elif base_B == "az":
        Hz = componente_B

    # --- Vector resultante ---
    H_cap = sp.Matrix([Hx, Hy, Hz])

    # --- Retorno normal ---
    return Hx, Hy, Hz, H_cap

def campo_electrico_desde_magnetico(Hx, Hy, Hz, eta=None):
    
    # --- Dirección de propagación (por defecto +z) ---
    if Hx == 0:
        k_hat = sp.Matrix([1, 0, 0])
    elif Hy == 0:
        k_hat = sp.Matrix([0, 1, 0])
    elif Hz == 0:
        k_hat = sp.Matrix([0, 0, 1])
    else:
        k_hat = sp.Matrix([0, 0, 1])  # por defecto

    # --- Impedancia del medio ---
    eta_sym = sp.Symbol('η', real=True) if eta is None else eta

    # --- Campo magnético como vector ---
    H = sp.Matrix([Hx, Hy, Hz])

    # --- Campo eléctrico por producto cruzado ---
    E = -1 * eta_sym * k_hat.cross(H)

    # --- Retorno simplificado ---
    return tuple(sp.simplify(E[i]) for i in range(3)) + (sp.simplify(E),)

def vector_poynting(E_vec, H_vec):
    E_vec = sp.Matrix(E_vec) if not isinstance(E_vec, sp.Matrix) else E_vec
    H_vec = sp.Matrix(H_vec) if not isinstance(H_vec, sp.Matrix) else H_vec

    if E_vec.shape != (3, 1) or H_vec.shape != (3, 1):
        raise ValueError("E_vec y H_vec deben ser vectores columna de dimensión 3x1")

    return sp.simplify(E_vec.cross(H_vec))

if __name__ == "__main__":

    A = 4.73
    B = 4.13
    phiA = 291.297
    phiB = 31.73

    # ---- Caso simbólico ----
    Ex_s, Ey_s, Ez_s, E_sym = campo_electrico(A=A, B=B, phiA=phiA, phiB=phiB , w=None, k=None, z=None, t=None,
                                              direccion_A="ax", direccion_B="ay")

    Hx_s, Hy_s, Hz_s, H_sym = campo_magnetico_desde_electrico(E_sym[0].evalf(), E_sym[1].evalf(), E_sym[2].evalf(), eta=120 * math.pi)
    '''
    A = 0.0109551652494921
    B = 0.0125467146804111
    phiB = 291.297
    phiA = 31.73
    
    
    Hx_s, Hy_s, Hz_s, H_sym = campo_magnetico(A=A, B=B, phiA=phiA, phiB=phiB , w=None, k=None, z=None, t=None,
                                              direccion_A="-ax", direccion_B="ay")
    
    Ex_s, Ey_s, Ez_s, E_sym = campo_electrico_desde_magnetico(H_sym[0].evalf(), H_sym[1].evalf(), H_sym[2].evalf(), eta=120 * math.pi)'''
    
    P_sym = vector_poynting(E_sym, H_sym)
    
    print("\nEcuación simbólica E:")
    print(f"Ex(t) = {Ex_s}")
    print(f"Ey(t) = {Ey_s}")
    print(f"Ez(t) = {Ez_s}")
    print("\nEcuación simbólica H:")
    print(f"Hx(t) = {Hx_s}")
    print(f"Hy(t) = {Hy_s}")
    print(f"Hz(t) = {Hz_s}")
    print("\nEcuación simbólica P:")
    print(f"Px(t) = {P_sym[0]}")
    print(f"Py(t) = {P_sym[1]}")
    print(f"Pz(t) = {P_sym[2]}")
    
    '''
    print("Ecuación subdividida")
    print(f"Selecciona amplitud → {Ex_s.args[0]}")
    print(f"Selecciona coseno → {Ex_s.args[1]}")
    print(f"Selecciona fun dentro de cos → {Ex_s.args[1].args[0]}")
    angulo = Ex_s.args[1].args[0].args[0]
    angulo = sp.deg(angulo).evalf()
    print(f"Selecciona angulo → {angulo}")
    '''
    ''''''
    # ---- Caso numérico ----
    
    c = 3e8
    
    f = 71.3e6
    w = 2 * math.pi * f
    k = w / c
    lambda_onda = (2 * math.pi) / k
    direccion_A="ax"
    direccion_B="ay"
    
    #t=0
    #z=0
    
    t= (1/f)/4
    z = lambda_onda / 3
    
    Ex_n, Ey_n, Ez_n, E_num = campo_electrico(A=A, B=B, phiA=phiA, phiB=phiB, w=w, k=k, z=z, t=t,
                                              direccion_A=direccion_A, direccion_B=direccion_B)
    
    Hx_n, Hy_n, Hz_n, H_num = campo_magnetico_desde_electrico(E_num[0], E_num[1], E_num[2], eta=120 * math.pi)
    
    '''Hx_n, Hy_n, Hz_n, H_num =campo_magnetico(A=A, B=B, phiA=phiA, phiB=phiB , w=w, k=k, z=z, t=t,
                                              direccion_A="-ax", direccion_B="ay")
    
    Ex_n, Ey_n, Ez_n, E_num = campo_electrico_desde_magnetico(H_num[0].evalf(), H_num[1].evalf(), H_num[2].evalf(), eta=120 * math.pi)'''
    
    P_num = vector_poynting(E_num, H_num)
    print(Ex_n)
    print(E_num)
    
    print("\nEvaluación numérica:")
    print(f"E = [{formato_ingenieria(E_num[0])}, {formato_ingenieria(E_num[1])}, {formato_ingenieria(E_num[2])}] V/m")
    print(f"H = [{formato_ingenieria(H_num[0])}, {formato_ingenieria(H_num[1])}, {formato_ingenieria(H_num[2])}] A/m")
    print(f"P = [{formato_ingenieria(P_num[0])}, {formato_ingenieria(P_num[1])}, {formato_ingenieria(P_num[2])}] W/m²")
    
    print("\nEvaluación de campo electrico ")
    
    tiempos = [0, (1/f)/4, (1/f)/2, (3*(1/f))/4, 1/f]
    
    z=0
    
    print(f"\n ------- Evaluación: {z} ------- ")
    
    for t_val in tiempos:
        Ex_n, Ey_n, Ez_n, E_num = campo_electrico(A=A, B=B, phiA=phiA, phiB=phiB, w=w, k=k, z=z, t=t_val,
                                                    direccion_A=direccion_A, direccion_B=direccion_B)

        Hx_n, Hy_n, Hz_n, H_num = campo_magnetico_desde_electrico(E_num[0], E_num[1], E_num[2], eta=120 * math.pi)  
        
        P_num = vector_poynting(E_num, H_num)
        
        print(f"\nTiempo: {formato_ingenieria(t_val)}\n" )
              
        print(f"E = [{E_num[0].evalf()}, {E_num[1].evalf()}, {E_num[2].evalf()}] V/m")
        print(f"H = [{H_num[0].evalf()}, {H_num[1].evalf()}, {H_num[2].evalf()}] A/m")
        print(f"P = [{P_num[0].evalf()}, {P_num[1].evalf()}, {P_num[2].evalf()}] W/m²")
    
    z=lambda_onda / 3
    
    print(f"\n ------- Evaluación: {z} ------- ")
    
    for t_val in tiempos:
        Ex_n, Ey_n, Ez_n, E_num = campo_electrico(A=A, B=B, phiA=phiA, phiB=phiB, w=w, k=k, z=z, t=t_val,
                                                    direccion_A=direccion_A, direccion_B=direccion_B)

        Hx_n, Hy_n, Hz_n, H_num = campo_magnetico_desde_electrico(E_num[0], E_num[1], E_num[2], eta=120 * math.pi)  
        
        P_num = vector_poynting(E_num, H_num)
        
        print(f"\nTiempo: {formato_ingenieria(t_val)}\n" )
              
        print(f"E = [{E_num[0].evalf()}, {E_num[1].evalf()}, {E_num[2].evalf()}] V/m")
        print(f"H = [{H_num[0].evalf()}, {H_num[1].evalf()}, {H_num[2].evalf()}] A/m")
        print(f"P = [{P_num[0].evalf()}, {P_num[1].evalf()}, {P_num[2].evalf()}] W/m²")

        print(E_num)