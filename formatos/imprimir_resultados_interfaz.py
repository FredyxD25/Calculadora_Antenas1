from formatos import formato_ingenieria

obj_datos = None

def imprimir_procedimiento(obj, text_widget):
    text_widget.clear()

    lineas = []
    lineas.append(" --- PROCEDIMIENTO PASO A PASO ---")
    lineas.append("=" * 35)
    lineas.append("")

    # --- Agrupar variables ---
    seccion_phi_pos = {}
    seccion_phi_neg = {}
    seccion_general = {}

    for nombre, valor in obj.__dict__.items():
        if valor is None:
            continue
        if "phi_pos" in nombre:
            seccion_phi_pos[nombre] = valor
        elif "phi_neg" in nombre:
            seccion_phi_neg[nombre] = valor
        else:
            seccion_general[nombre] = valor

    # --- Función auxiliar de formato ---
    def formatear(nombre, valor):
        bloque = []
        if isinstance(valor, (int, float)):
            bloque.append(f"{nombre:<30} = {formato_ingenieria(valor)}")
        elif isinstance(valor, dict):
            bloque.append(f"{nombre}:")
            for k, v in valor.items():
                if isinstance(v, dict) and "x" in v and "y" in v:
                    bloque.append(f"    {k:<15}: x = {v['x']:.3f}, y = {v['y']:.3f}")
                else:
                    bloque.append(f"    {k:<15}: {v}")
            bloque.append("")
        elif isinstance(valor, list):
            bloque.append(f"{nombre}:")
            for item in valor:
                bloque.append(f"    {item}")
            bloque.append("")
        else:
            bloque.append(f"{nombre:<30} = {valor}")
        return bloque

    # --- Imprimir secciones ---
    if seccion_general:
        lineas.append(">>> Parámetros generales <<<\n")
        for nombre, valor in seccion_general.items():
            lineas.extend(formatear(nombre, valor))

    if seccion_phi_pos:
        lineas.append("\n>>> Sección φA positiva <<<\n")
        for nombre, valor in seccion_phi_pos.items():
            lineas.extend(formatear(nombre, valor))

    if seccion_phi_neg:
        lineas.append("\n>>> Sección φA negativa <<<\n")
        for nombre, valor in seccion_phi_neg.items():
            lineas.extend(formatear(nombre, valor))

    lineas.append("=" * 35)

    texto_final = "\n".join(lineas)
    text_widget.setPlainText(texto_final)

def mostrar_valores_labels(interfaz = None, obj_datos = None):

    reemplazos = {
        "A_real": "A", "B_real": "B",
        "phiA_real": "φA", "phiB_real": "φB", "Theta": "θ",
        "lambda_onda": "λ", "w": "ω", "k": "k", "t": "t", "f": "f",
        "Ac": "Ac", "Bc": "Bc", "Cc": "Cc", "Dc": "Dc", "Ec": "Ec",
        "Er": "Er", "Dr": "Dr",
        "phiA_pos": "φA⁺", "phiA_neg": "φA⁻",
        "phiB_pos": "φB⁺", "phiB_neg": "φB⁻",
        "caso": "Caso",
        "lado_recto_phi_pos": "Lr⁺", "lado_recto_phi_neg": "Lr⁻",
        "semieje_SH_phi_pos": "SH⁺", "semieje_SV_phi_pos": "SV⁺",
        "semieje_SH_phi_neg": "SH⁻", "semieje_SV_phi_neg": "SV⁻"
    }

    for nombre, valor in obj_datos.__dict__.items():
        label_name = f"label_{nombre}"
        nombre_bonito = reemplazos.get(nombre, nombre)

        if hasattr(interfaz, label_name):
            label = getattr(interfaz, label_name)

            if valor is None:
                label.setText(f"{nombre_bonito} = ---")

            elif isinstance(valor, (int, float)):
                label.setText(f"{nombre_bonito} = {formato_ingenieria(valor)}")

            elif isinstance(valor, dict):
                texto = f"{nombre_bonito}:"
                for k, v in valor.items():
                    if isinstance(v, dict) and "x" in v and "y" in v:
                        texto += f"\n  {k}: x = {formato_ingenieria(v['x'])}, y = {formato_ingenieria(v['y'])}"
                    else:
                        texto += f"\n  {k}: {v}"
                label.setText(texto)

            else:
                label.setText(f"{nombre_bonito} = {valor}")

def imprimir_todo(obj):

    for nombre, valor in obj.__dict__.items():
        if valor is None:
            continue

        # Si es numérico, usa formato de ingeniería
        if isinstance(valor, (int, float)):
            print(f"{nombre} = {formato_ingenieria(valor)}")

        # Si es un diccionario con coordenadas o subdiccionarios
        elif isinstance(valor, dict):
            print(f"\n{nombre}:")
            for k, v in valor.items():
                if isinstance(v, dict) and 'x' in v and 'y' in v:
                    print(f"  {k}: x = {v['x']:.3f}, y = {v['y']:.3f}")
                else:
                    print(f"  {k}: {v}")

        # Si es otro tipo (string, lista, etc.)
        else:
            print(f"{nombre} = {valor}")

def mostrar_valores_campos(resultados, objeto):

    lineas = []
    
    # Determinar el tipo de caso
    if objeto.phiA_real is None:
        casos = {"Caso 1": "φA_pos", "Caso 2": "φA_neg"}
    elif objeto.phiB_real is None:
        casos = {"Caso 1": "φB_pos", "Caso 2": "φB_neg"}
    elif objeto.A_real is None:
        casos = {"Caso 1": "A1", "Caso 2": "A2"}
    elif objeto.B_real is None:
        casos = {"Caso 1": "B1", "Caso 2": "B2"}
    else:
        casos = {"Caso 1": "Θ1", "Caso 2": "Θ2"}


    for i in [1, 2]:    
        nombre_caso = list(casos.keys())[i - 1]
        detalle_caso = casos[nombre_caso]
        
        E_sym = resultados.get(f"E_sym_{i}")
        E_num = resultados.get(f"E_num_{i}")
        Ex_s  = resultados.get(f"Ex_s_{i}")
        Ey_s  = resultados.get(f"Ey_s_{i}")
        Ez_s  = resultados.get(f"Ez_s_{i}")
        
        H_sym = resultados.get(f"H_sym_{i}")
        H_num = resultados.get(f"H_num_{i}")
        Hx_s  = resultados.get(f"Hx_s_{i}")
        Hy_s  = resultados.get(f"Hy_s_{i}")
        Hz_s  = resultados.get(f"Hz_s_{i}")
        
        P_sym = resultados.get(f"P_sym_{i}")
        P_num = resultados.get(f"P_num_{i}")

        if all(v is None for v in [E_sym, E_num, Ex_s, Ey_s, Ez_s]):
            continue
        
        lineas.append("<hr>")
        lineas.append(f"<h2 style='color:purple;'>Resultado {i} ({detalle_caso})</h2>")
        lineas.append("<hr>")

        # Componentes simbólicas
        if any([Ex_s, Ey_s, Ez_s]):
            lineas.append("<br><h4><b>Componentes simbólicas:</h4></b><br>")
            lineas.append("<br><b>Campo electrico:</b><br>")
            lineas.append(f"<code>Ex = {Ex_s}</code><br>")
            lineas.append(f"<code>Ey = {Ey_s}</code><br>")
            lineas.append(f"<code>Ez = {Ez_s}</code><br>")
        
        if any([Hx_s, Hy_s, Hz_s]):
            lineas.append("<br><b>Campo magnetico:</b><br>")
            lineas.append(f"<code>Hx = {Hx_s}</code><br>")
            lineas.append(f"<code>Hy = {Hy_s}</code><br>")
            lineas.append(f"<code>Hz = {Hz_s}</code><br>")
            
        if any([P_sym[0].evalf(), P_sym[1].evalf(), P_sym[2].evalf()]):
            lineas.append("<br><b>Poynting:</b><br><br>")
            lineas.append(f"<code>Px = {P_sym[0].evalf()}</code><br>")
            lineas.append(f"<code>Py = {P_sym[1].evalf()}</code><br>")
            lineas.append(f"<code>Pz = {P_sym[2].evalf()}</code><br>")

        # Componentes numéricas
        if any([E_num[0].evalf(), E_num[1].evalf(), E_num[2].evalf()]):
            lineas.append("<hr>")
            lineas.append("<br><h4><b>Componentes numéricas:</b></h4><br>")
            lineas.append("<br><b>Campo electrico:</b><br><br>")
            lineas.append(f"<code>Ex = {formato_ingenieria(E_num[0].evalf())}</code><br>")
            lineas.append(f"<code>Ey = {formato_ingenieria(E_num[1].evalf())}</code><br>")
            lineas.append(f"<code>Ez = {formato_ingenieria(E_num[2].evalf())}</code><br>")
            
        if any([H_num[0].evalf(), H_num[1].evalf(), H_num[2].evalf()]):
            lineas.append("<br><b>Campo magnetico:</b><br><br>")
            lineas.append(f"<code>Hx = {formato_ingenieria(H_num[0].evalf())}</code><br>")
            lineas.append(f"<code>Hy = {formato_ingenieria(H_num[1].evalf())}</code><br>")
            lineas.append(f"<code>Hz = {formato_ingenieria(H_num[2].evalf())}</code><br>")
        
        if any([P_num[0].evalf(), P_num[1].evalf(), P_num[2].evalf()]):
            lineas.append("<br><b>Poynting:</b><br><br>")
            lineas.append(f"<code>Px = {formato_ingenieria(P_num[0].evalf())}</code><br>")
            lineas.append(f"<code>Py = {formato_ingenieria(P_num[1].evalf())}</code><br>")
            lineas.append(f"<code>Pz = {formato_ingenieria(P_num[2].evalf())}</code>")

    if not lineas:
        return "<i>No hay resultados disponibles.</i>"

    return "<div style='font-family: Consolas, monospace; font-size: 13px; color: #ddd;'>" + "".join(lineas) + "</div>"

def mostrar_valores_tiempo_vertices(resultados, objeto):
    lineas = []

    # Determinar el tipo de caso
    if objeto.phiA_real is None:
        casos = {"Caso 1": "φA_pos", "Caso 2": "φA_neg"}
    elif objeto.phiB_real is None:
        casos = {"Caso 1": "φB_pos", "Caso 2": "φB_neg"}
    elif objeto.A_real is None:
        casos = {"Caso 1": "A1", "Caso 2": "A2"}
    elif objeto.B_real is None:
        casos = {"Caso 1": "B1", "Caso 2": "B2"}
    else:
        casos = {"Caso 1": "Θ1", "Caso 2": "Θ2"}

    # Recorrer resultados de tiempo
    for i in [1, 2]:
        tiempo = resultados.get(f"Tiempo{i}")
        if tiempo is None:
            continue

        nombre_caso = list(casos.keys())[i - 1]
        detalle_caso = casos[nombre_caso]

        lineas.append("<hr>")
        lineas.append(f"<h2 style='color:purple;'>{nombre_caso} ({detalle_caso})</h2>")
        lineas.append("<hr>")
        lineas.append(f"<br><h4><b>Valor de tiempo = {formato_ingenieria(tiempo)}</b></h4><br>")

    if not lineas:
        return "<i>No hay resultados disponibles.</i>"

    return (
        "<div style='font-family: Consolas, monospace; font-size: 13px; color: #ddd;'>"
        + "".join(lineas)
        + "</div>"
    )
