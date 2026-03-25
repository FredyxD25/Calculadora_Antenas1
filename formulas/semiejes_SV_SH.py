import math
# --- Cálculo de Semiejes ---
def calcular_SH_SV(Fr, Ar, Cr):
    if Ar != 0:
        SH = math.sqrt(-Fr / Ar)
    else:
        SH = 0
    if Cr !=0:
        SV = math.sqrt(-Fr / Cr)
    else:
        SV = 0
    return SH, SV