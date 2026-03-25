from formato_ingenieria import *

def imprimir_todo(obj):
    print(f"\n===== Datos del objeto =====\n")

    for nombre, valor in obj.__dict__.items():
        if valor is None:
            continue
        # Si es un número, usa el formato de ingeniería
        if isinstance(valor, (int, float)):
            print(f"{nombre} = {formato_ingenieria(valor)}")
        # Si es un diccionario con coordenadas
        elif isinstance(valor, dict):
            print(f"\n{nombre}:")
            for k, v in valor.items():
                if isinstance(v, dict) and 'x' in v and 'y' in v:
                    print(f"  {k}: x = {v['x']:.3f}, y = {v['y']:.3f}")
                else:
                    print(f"  {k}: {v}")
        else:
            print(f"{nombre} = {valor}")