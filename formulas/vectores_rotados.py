import math

def rotar_vectores(vectores, theta):
    rotados = {}
    theta_rad = math.radians(theta)  # convertir a radianes

    for nombre, comp in vectores.items():
        try:
            x = float(comp["x"])
            y = float(comp["y"])
        except ValueError:
            # En caso de formato tipo "4.730 k", extrae solo el número
            x = float(str(comp["x"]).split()[0])
            y = float(str(comp["y"]).split()[0])

        # Si ambos valores son cero → retorna vector (0, 0)
        if x == 0 and y == 0:
            rotados[f"{nombre[0]}{nombre[1]}_cartesiano"] = {"x": 0.0, "y": 0.0}
            continue  # pasa al siguiente vector

        # Rotación normal
        x_r = x * math.cos(theta_rad) - y * math.sin(theta_rad)
        y_r = x * math.sin(theta_rad) + y * math.cos(theta_rad)
        rotados[f"{nombre[0]}{nombre[1]}_cartesiano"] = {"x": x_r, "y": y_r}

    return rotados
