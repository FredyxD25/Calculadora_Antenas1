import math
import sympy as sp

# --- Cálculo del foco ---
    
def calcular_foco(SH, SV):
    if SV > SH:
        foco = math.sqrt(SV**2 - SH**2)
        return 0, foco
    elif SH > SV:
        foco = math.sqrt(SH**2 - SV**2)
        return foco, 0
    else: 
        return 0, 0 # caso de circunferencia
    
def lado_recto(SH, SV):
    if SV > SH:
        return (2 * SH**2) / SV
    if SV < SH:
        return (2 * SV**2) / SH
    else:
        return 0

def coordenadas_segmentos(Ac, Bc, Cc, Fc, V1x, V1y, V3x, V3y, fx, fy):
    x, y = sp.symbols('x y', real=True)
    if V1x == V3x:
        x_const = V1x
        eq_elipse = Ac * x**2 - Bc * x * y + Cc * y**2 - Fc
        eq_sust = eq_elipse.subs(x, x_const)
        soluciones_y = sp.solve(eq_sust, y)
        soluciones = [(float(x_const), float(sol_y)) for sol_y in soluciones_y]
        return soluciones

    m = (V1y - V3y) / (V1x - V3x)
    
    y_expr = m * (x - fx) + fy
    eq_elipse = Ac * x**2 + Bc * x * y + Cc * y**2 + Fc
    eq_sust = eq_elipse.subs(y, y_expr)
    soluciones_x = sp.solve(eq_sust, x)
    soluciones = []
    for sol_x in soluciones_x:
        try:
            sol_y = y_expr.subs(x, sol_x)
            soluciones.append((float(sol_x), float(sol_y)))
            soluciones.append((float(-sol_x), float(-sol_y)))
        except Exception:
            continue
    return soluciones

if __name__ == "__main__":
    sol = coordenadas_segmentos(
        Ac=0.0446969, Bc=0.0185397, Cc=0.0586273, Fc=-0.967208,
        V1x=1.74719, V1y=3.4982, V3x=-1.74719, V3y=-3.4982,
        fx=-2.66136, fy=1.32923
    )

    print("Puntos de intersección:", sol)

