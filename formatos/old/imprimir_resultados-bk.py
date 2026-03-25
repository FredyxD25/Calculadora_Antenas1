from formatos import formato_ingenieria

def imprimir_procedimiento(obj, text_widget):
    """
    Muestra los atributos de un objeto en un QTextEdit (text_widget)
    en formato organizado, legible y con reemplazo automático
    de símbolos y nombres técnicos.
    """

    # Diccionario de reemplazos de nombres simbólicos
    reemplazos = { 
            # --- Magnitudes principales ---
            "A_real": "A", "B_real": "B",
            "phiA_real": "φA", "phiB_real": "φB",
            "Theta": "θ", "theta": "θ",
            "lambda_onda": "λ", "w": "ω", "k": "k", "t": "t", "f": "f",
            "caso": "Caso", "Caso_semieje": "Caso_semieje",

            # --- Parámetros generales ---
            "Ac": "Ac", "Bc": "Bc", "Cc": "Cc", "Dc": "Dc",
            "Ec": "Ec", "Er": "Er", "Dr": "Dr",
            "Ar": "Ar", "Br": "Br", "Cr": "Cr", "Dr": "Dr", "Er": "Er",
            "Fc": "Fc", "Fr": "Fr",

            # --- Fases ---
            "phiA_pos": "φA⁺", "phiA_neg": "φA⁻",
            "phiB_pos": "φB⁺", "phiB_neg": "φB⁻",

            # --- Lado recto / semiejes ---
            "lado_recto_phi_pos": "Lr⁺", "lado_recto_phi_neg": "Lr⁻",
            "lado_recto_coordenadas_phi_pos": "Lr⁺ coordenadas",
            "lado_recto_coordenadas_phi_neg": "Lr⁻ coordenadas",
            "semieje_SH_phi_pos": "SH⁺", "semieje_SV_phi_pos": "SV⁺",
            "semieje_SH_phi_neg": "SH⁻", "semieje_SV_phi_neg": "SV⁻",

            # --- Coordenadas, vértices y focos ---
            "vertices_rotados_phi_pos": "Vertices rotados⁺",
            "vertices_rotados_phi_neg": "Vertices rotados⁻",
            "vertices_cartesianos_phi_pos": "Vertices cartesianos⁺",
            "vertices_cartesianos_phi_neg": "Vertices cartesianos⁻",

            "focos_rotados_phi_pos": "Focos rotados⁺",
            "focos_rotados_phi_neg": "Focos rotados⁻",
            "focos_cartesianos_phi_pos": "Focos cartesianos⁺",
            "focos_cartesianos_phi_neg": "Focos cartesianos⁻",

            "focox_rotado_phi_pos": "Foco⁺ x rotado",
            "focoy_rotado_phi_pos": "Foco⁺ y rotado",
            "focox_rotado_phi_neg": "Foco⁻ x rotado",
            "focoy_rotado_phi_neg": "Foco⁻ y rotado",

            # --- Genéricos por sufijo (para nombres derivados) ---
            "_phi_pos": "⁺", "_phi_neg": "⁻",
            "_rotado": " rotado", "_cartesiano": " cartesiano",
            "_coordenadas": " coordenadas",
            "_pos": "⁺", "_neg": "⁻"
        }

    def reemplazar_nombre(nombre):
        """Aplica los reemplazos definidos al nombre de la variable."""
        for original, simbolo in reemplazos.items():
            nombre = nombre.replace(original, simbolo)
        return nombre

    # Limpia el QTextEdit
    text_widget.clear()

    lineas = []
    lineas.append(" --- PROCEDIMIENTO PASO A PASO ---")
    lineas.append("=" * 35)
    lineas.append("")

    for nombre, valor in obj.__dict__.items():
        if valor is None:
            continue

        # Aplica reemplazo al nombre
        nombre_mostrado = reemplazar_nombre(nombre)

        # Agrupaciones especiales (φA⁺, φA⁻, etc.)
        if "φA⁺" in nombre_mostrado and not lineas[-1].startswith(">>> Sección φA positiva"):
            lineas.append("\n>>> Sección φA positiva <<<\n")
        elif "φA⁻" in nombre_mostrado and not lineas[-1].startswith(">>> Sección φA negativa"):
            lineas.append("\n>>> Sección φA negativa <<<\n")

        # Números con formato de ingeniería
        if isinstance(valor, (int, float)):
            lineas.append(f"{nombre_mostrado:<30} = {formato_ingenieria(valor)}")

        # Diccionarios con coordenadas
        elif isinstance(valor, dict):
            lineas.append(f"{nombre_mostrado}:")
            for k, v in valor.items():
                k_mostrado = reemplazar_nombre(k)
                if isinstance(v, dict) and "x" in v and "y" in v:
                    lineas.append(f"    {k_mostrado:<15}: x = {v['x']:.3f}, y = {v['y']:.3f}")
                else:
                    lineas.append(f"    {k_mostrado:<15}: {v}")
            lineas.append("")

        # Listas (como coordenadas de lados rectos)
        elif isinstance(valor, list):
            lineas.append(f"{nombre_mostrado}:")
            for item in valor:
                lineas.append(f"    {item}")
            lineas.append("")

        # Otros tipos
        else:
            lineas.append(f"{nombre_mostrado:<30} = {valor}")

    lineas.append("=" * 35)

    # Convierte todo a texto plano y muestra en el QTextEdit
    texto_final = "\n".join(lineas)
    text_widget.setPlainText(texto_final)
