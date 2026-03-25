import numpy as np 
import matplotlib.pyplot as plt
import math

def graficar_elipse_completa_dicts(A, B, SH, SV, theta,
                                   v_cart_dict, v_rot_dict,
                                   f_cart_dict, f_rot_dict,
                                   LR_coords, LR_longitud, w,
                                   phi_a, phi_b, tiempo,
                                   caso_figura = None):
    """
    Grafica la elipse con todos los elementos:
    - Elipse rotada
    - Vértices cartesianos y rotados
    - Focos cartesianos y rotados
    - Centro
    - Lado recto (normal y conectando verticalmente los puntos)
    """
    # Convertir diccionarios a listas de tuplas (x, y)
    v_rot = [(v['x'], v['y']) for v in v_rot_dict.values()]
    v_cart = [(v['x'], v['y']) for v in v_cart_dict.values()]
    f_rot = [(v['x'], v['y']) for v in f_rot_dict.values()]
    f_cart = [(v['x'], v['y']) for v in f_cart_dict.values()]
    centro = (0, 0)
    
    t = np.linspace(0, tiempo, 100)

    if theta != 45:
        x_car = A * np.cos(w*t + np.deg2rad(phi_a))
        y_car = B * np.cos(w*t + np.deg2rad(phi_b))

        x_rot = x_car * np.cos(np.deg2rad(-theta)) - y_car * np.sin(np.deg2rad(-theta))
        y_rot = x_car * np.sin(np.deg2rad(-theta)) + y_car * np.cos(np.deg2rad(-theta))
    else:
        x_car = A * np.cos(w*t + np.deg2rad(phi_a))
        y_car = B * np.sin(w*t + np.deg2rad(phi_b))
        x_rot = x_car 
        y_rot = y_car 

    fig = plt.figure(figsize=(8,8))
    fig.canvas.manager.set_window_title(caso_figura)
    plt.plot(x_car, y_car, 'b', label='Elipse cartesiana', zorder=1)
    plt.plot(x_rot, y_rot, 'c--', label='Elipse rotada', zorder=1)

    # ===================================================
    # 🔸 1. Lados rectos normales (directos entre extremos)
    # ===================================================
    for i in range(0, len(LR_coords), 2):
        if i + 1 >= len(LR_coords):
            break

        x_lr = [LR_coords[i][0], LR_coords[i+1][0]]
        y_lr = [LR_coords[i][1], LR_coords[i+1][1]]

        plt.plot(x_lr, y_lr, color='orange', linewidth=2, zorder=2,
                 label='Lado recto (directo)' if i == 0 else "")
        plt.scatter(x_lr, y_lr, color='orange', s=60, edgecolor='black', zorder=6)

        for x, y in zip(x_lr, y_lr):
            plt.text(x + 0.2, y + 0.2, f"({x:.2f}, {y:.2f})", fontsize=8, color='orange')

    # ===================================================
    # 🔸 2. Lados rectos conectando verticalmente los puntos
    # ===================================================
    pares_verticales = [(0, 2), (1, 3)]  # superior↔inferior
    for (i1, i2) in pares_verticales:
        if i1 >= len(LR_coords) or i2 >= len(LR_coords):
            continue

        x1, y1 = LR_coords[i1]
        x2, y2 = LR_coords[i2]

        plt.plot([x1, x2], [y1, y2],
                 color='red', linestyle='--', linewidth=2, zorder=1,
                 label='Lado recto (vertical)' if i1 == 0 else "")
        plt.scatter([x1, x2], [y1, y2],
                    color='red', s=60, edgecolor='black', zorder=6)

        for x, y in [(x1, y1), (x2, y2)]:
            plt.text(x + 0.2, y + 0.2, f"({x:.2f}, {y:.2f})", fontsize=8, color='red')

    # ===================================================
    # 🔸 3. Puntos importantes con coordenadas y nombres
    # ===================================================
    # Vértices cartesianos
    plt.scatter(*zip(*v_cart), color='red', label='Vértices cartesianos', zorder=3)
    for nombre, v in v_cart_dict.items():
        x, y = v['x'], v['y']
        plt.text(x + 0.2, y + 0.2,
                 f"{nombre}\n({x:.2f}, {y:.2f})",
                 fontsize=8, color='red')

    # Vértices rotados
    plt.scatter(*zip(*v_rot), color='magenta', label='Vértices rotados', zorder=3)
    for nombre, v in v_rot_dict.items():
        x, y = v['x'], v['y']
        plt.text(x + 0.2, y + 0.2,
                 f"{nombre}\n({x:.2f}, {y:.2f})",
                 fontsize=8, color='magenta')

    # Focos cartesianos
    plt.scatter(*zip(*f_cart), color='black', marker='x', s=80, label='Focos cartesianos', zorder=4)
    for nombre, v in f_cart_dict.items():
        x, y = v['x'], v['y']
        plt.text(x + 0.2, y + 0.2,
                 f"{nombre}\n({x:.2f}, {y:.2f})",
                 fontsize=8, color='black')

    # Focos rotados
    plt.scatter(*zip(*f_rot), color='gray', marker='x', s=80, label='Focos rotados', zorder=4)
    for nombre, v in f_rot_dict.items():
        x, y = v['x'], v['y']
        plt.text(x + 0.2, y + 0.2,
                 f"{nombre}\n({x:.2f}, {y:.2f})",
                 fontsize=8, color='gray')

    # Centro
    plt.scatter(*centro, color='lime', label='Centro', zorder=5)
    plt.text(centro[0] + 0.2, centro[1] + 0.2, "(0.00, 0.00)", fontsize=8, color='green')

    # ===================================================
    plt.axhline(0, color='gray', linewidth=1.2)
    plt.axvline(0, color='gray', linewidth=1.2)
    plt.grid(True)
    plt.xlabel('Eje X')
    plt.ylabel('Eje Y')
    plt.title('Elipse con Lados Rectos (directos y verticales)')
    plt.gca().set_aspect('equal', adjustable='datalim')
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    v_rot_dict = {
        'V1_rotado': {'x': 3.910256618384051, 'y': 0},
        'V2_rotado': {'x': 0, 'y': 4.913216174603325},
        'V3_rotado': {'x': -3.910256618384051, 'y': 0},
        'V4_rotado': {'x': 0, 'y': -4.913216174603325}
    }

    v_cart_dict = {
        'V1_cartesiano': {'x': 1.7471759013018593, 'y': 3.498211427504963},
        'V2_cartesiano': {'x': -4.395483633220586, 'y': 2.195317017761601},
        'V3_cartesiano': {'x': -1.7471759013018593, 'y': -3.498211427504963},
        'V4_cartesiano': {'x': 4.395483633220586, 'y': -2.195317017761601}
    }

    f_rot_dict = {
        'F1_rotado': {'x': 0, 'y': 2.9748254329905572},
        'F2_rotado': {'x': 0, 'y': -2.9748254329905572}
    }

    f_cart_dict = {
        'F1_cartesiano': {'x': -2.6613517577320986, 'y': 1.3292077258215607},
        'F2_cartesiano': {'x': 2.6613517577320986, 'y': -1.3292077258215607}
    }

    LR_coords = [
        (-4.051888076200196, -1.4548663582458268),
        (4.051888076200196, 1.4548663582458268),
        (-1.2708393732123193, 4.11331144313364),
        (1.2708393732123193, -4.11331144313364)
    ]

    LR_longitud = 6.22405
    f = 71.3e6
    t = 1/f
    w = 2 * math.pi * f

    # graficar_elipse_completa_dicts(
    #     A=4.73, B=4.13, phi_a=291.297, phi_b=31.73, theta=63.460,
    #     v_cart_dict=v_cart_dict, v_rot_dict=v_rot_dict,
    #     f_cart_dict=f_cart_dict, f_rot_dict=f_rot_dict,
    #     LR_coords=LR_coords, LR_longitud=LR_longitud,
    #     tiempo=t, w=w, SH=3.910256618384, SV=4.913216174603
    # )

    input("Presiona ENTER para cerrar...")
