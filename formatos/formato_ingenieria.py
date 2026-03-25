import math

def formato_ingenieria(valor):
    prefijos = {
        -12: "p", -9: "n", -6: "u", -3: "milis",
         0: "",   3: "k",  6: "M",  9: "G", 12: "T"
    }
    if valor == 0:
        return "0"
    exp = int(math.floor(math.log10(abs(valor)) // 3 * 3))
    exp = max(min(exp, 12), -12)
    valor_escalado = valor / (10 ** exp)
    return f"{valor_escalado:.4f} {prefijos[exp]}"
