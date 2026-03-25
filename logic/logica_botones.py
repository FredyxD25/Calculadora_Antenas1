import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import re
from .logica_interfaz_main import *
from formatos import *

from PyQt6.QtWidgets import (
     QMessageBox
)

obj_datos = None

def boton_calcular_datos(interfaz_obj):
    
    global obj_datos
    
    try:
        interfaz_obj.A_val      = None
        interfaz_obj.B_val      = None
        interfaz_obj.phiA_val   = None
        interfaz_obj.phiB_val   = None
        interfaz_obj.freq_val   = None
        interfaz_obj.theta_val  = None
        
        # --- Ecuaciones ---
        interfaz_obj.formula_A     = interfaz_obj.inputs_formulas["A"].text().strip()
        interfaz_obj.formula_B     = interfaz_obj.inputs_formulas["B"].text().strip()
        interfaz_obj.formula_phiA  = interfaz_obj.inputs_formulas["phiA"].text().strip()
        interfaz_obj.formula_phiB  = interfaz_obj.inputs_formulas["phiB"].text().strip()
        interfaz_obj.formula_freq  = interfaz_obj.inputs_formulas["freq"].text().strip()
        interfaz_obj.formula_theta = interfaz_obj.inputs_formulas["theta"].text().strip()
        
        formulas = {
            "A": interfaz_obj.formula_A,
            "B": interfaz_obj.formula_B,
            "phiA": interfaz_obj.formula_phiA,
            "phiB": interfaz_obj.formula_phiB,
            "freq": interfaz_obj.formula_freq,
            "theta": interfaz_obj.formula_theta,
        }

        for nombre, texto in formulas.items():
            if texto.strip() and re.search(r"[l-zL-ZñÑ]", texto):
                QMessageBox.warning(
                    interfaz_obj,
                    "Error en fórmula",
                    f"La fórmula '{nombre}' contiene caracteres no permitidos.\n"
                    "Solo se permiten variables entre 'a' y 'k'."
                )
                return  # ❌ Detiene toda la función
        valores_numericos = {
            "A": interfaz_obj.inputs_valores["A"].text().strip(),
            "B": interfaz_obj.inputs_valores["B"].text().strip(),
            "phiA": interfaz_obj.inputs_valores["phiA"].text().strip(),
            "phiB": interfaz_obj.inputs_valores["phiB"].text().strip(),
            "freq": interfaz_obj.inputs_valores["freq"].text().strip(),
            "theta": interfaz_obj.inputs_valores["theta"].text().strip(),
        }    
        # Si todo está correcto, convertir valores reemplazando coma por punto
        interfaz_obj.numero_A     = convertir(valores_numericos["A"].replace(",", "."))     if valores_numericos["A"] else None 
        interfaz_obj.numero_B     = convertir(valores_numericos["B"].replace(",", "."))     if valores_numericos["B"] else None
        interfaz_obj.numero_phiA  = convertir(valores_numericos["phiA"].replace(",", "."))  if valores_numericos["phiA"] else None
        interfaz_obj.numero_phiB  = convertir(valores_numericos["phiB"].replace(",", "."))  if valores_numericos["phiB"] else None
        interfaz_obj.numero_freq  = convertir(valores_numericos["freq"].replace(",", "."))  if valores_numericos["freq"] else None
        interfaz_obj.numero_theta = convertir(valores_numericos["theta"].replace(",", ".")) if valores_numericos["theta"] else None
        
        # Acepta enteros o decimales, con punto o coma
        patron_numero = re.compile(r"^-?\d+(?:[.,]\d+)?$")

        for nombre, texto in valores_numericos.items():
            if texto.strip():  # Solo validar si hay algo escrito
                if not patron_numero.match(texto):
                    QMessageBox.warning(
                        interfaz_obj,
                        "Error en valor numérico",
                        f"El campo '{nombre}' contiene un valor no válido.\n"
                        "Solo se permiten números enteros o decimales."
                    )
                    return  # ❌ Detiene toda la función
                
        if interfaz_obj.numero_A == 0 or interfaz_obj.numero_B == 0:
            QMessageBox.warning(
                interfaz_obj,
                "Error en valor numérico",
                f"Valor A o B no pueden ser 0"
            )
            return

        codigo           = interfaz_obj.codigo_estudiante.text().strip()
        codigo_invertido = revisar_codigo(codigo)
        asignacion       = asignar_valores_tabla(interfaz_obj,codigo_invertido)
        obj_datos        = evaluar_formula(interfaz_obj, asignacion)
        
        # --- Mostar resultados ---
        
        mostrar_valores_labels(interfaz_obj, obj_datos)
        imprimir_procedimiento(obj_datos, interfaz_obj.procedure_text)
        
        #mostrar_valores_campos(interfaz_obj, obj_datos)
        
        return obj_datos
    except:
        QMessageBox.warning(
                interfaz_obj,
                "Error",
                f"Error en Boton Calcular"
            )
        return

def boton_exportar_procedimiento(interfaz_obj, procedure_widget):
    try:
        # --- Verificar que sea un QTextEdit válido ---
        if not procedure_widget:
            QMessageBox.warning(None, 'Error', 'No se recibió un QTextEdit válido.')
            return

        text = procedure_widget.toPlainText().strip()
        if not text:
            QMessageBox.information(None, 'Info', 'No hay procedimiento para exportar.')
            return

        # --- Crear carpeta de salida ---
        carpeta_salida = os.path.join(os.getcwd(), "exportados")
        os.makedirs(carpeta_salida, exist_ok=True)

        # --- Buscar número siguiente para no sobrescribir ---
        base_name = "procedimiento_elipse"
        ext = ".txt"
        numero = 1
        while True:
            filename = f"{base_name}_{numero}{ext}"
            path = os.path.join(carpeta_salida, filename)
            if not os.path.exists(path):
                break
            numero += 1

        # --- Guardar archivo ---
        try:
            with open(path, 'w', encoding='utf-8') as f:
                f.write(text)
            QMessageBox.information(None, 'Exportado', f'Procedimiento guardado en:\n{path}')
        except Exception as e:
            QMessageBox.warning(None, 'Error', f'No se pudo guardar el archivo:\n{e}')
    except:
        QMessageBox.warning(
                interfaz_obj,
                "Error en Boton Calcular"
            )
        return

def boton_exportar_campo(base_name, texto_html):
    
    carpeta_salida = os.path.join(os.getcwd(), "exportados")
    os.makedirs(carpeta_salida, exist_ok=True)

    # Buscar número siguiente para no sobrescribir
    ext = ".html"
    numero = 1
    while True:
        filename = f"{base_name}_{numero}{ext}"
        path = os.path.join(carpeta_salida, filename)
        if not os.path.exists(path):
            break
        numero += 1
    
    with open(path, 'w', encoding='utf-8') as f:
        f.write(texto_html)

def boton_calcular_campo_electrico(interfaz_obj):
    if obj_datos is None:
        QMessageBox.warning(
            interfaz_obj,
            "Calcular Campo",
            "No se encontraron datos."
        )
        return

    # --- Lectura de valores ---

    valores_direccion = {
        "direccionA": interfaz_obj.inputs_valores["direccionA"].text().strip(),
        "direccionB": interfaz_obj.inputs_valores["direccionB"].text().strip(),
    }

    # --- Validación de dirección ---
    direcciones_validas = {"ax", "ay", "az", "-ax", "-ay", "-az"}
    for nombre, texto in valores_direccion.items():
        if texto:
            if texto not in direcciones_validas:
                QMessageBox.warning(
                    interfaz_obj,
                    "Error en dirección",
                    f"El campo '{nombre}' contiene un valor no válido.\n"
                    "Solo se permiten: ax, ay, az, -ax, -ay, -az."
                )
                return
        else:
            QMessageBox.warning(
                interfaz_obj,
                "Campo vacío",
                f"El campo '{nombre}' no puede estar vacío."
            )
            return

    # --- Guardar direcciones tal cual ---
    interfaz_obj.direccionA = valores_direccion["direccionA"]
    interfaz_obj.direccionB = valores_direccion["direccionB"]

    tiempos = [0, (1 / obj_datos.f) / 4, (1 / obj_datos.f) / 2, (3 * (1 / obj_datos.f)) / 4, 1 / obj_datos.f]
    posiciones_z = [0, obj_datos.lambda_onda / 3]
    
    tiempos_simbolicos = ["0", "t/4", "t/2", "3t/4", "t"]
    posiciones_z_simbolicas = ["0", "λ/3"]

    # Inicializa texto acumulado antes de los bucles
    texto_html = ""

    # --- Llamar a la función principal ---

    for i_z, z in enumerate(posiciones_z):
        for i_t, t in enumerate(tiempos):

            resultados = evaluar_campo_electrico(
                numero_k=obj_datos.k,
                numero_z=z,
                numero_t=t,
                direccion_A=interfaz_obj.direccionA,
                direccion_B=interfaz_obj.direccionB,
                obj_datos=obj_datos
            )    

            # Agregamos encabezado con los valores evaluados

            z_texto = posiciones_z_simbolicas[i_z]
            t_texto = tiempos_simbolicos[i_t]
            texto_html +="<br>"
            texto_html +="<head><style>body {background-color: black;}</style></head>"
            texto_html +="<body>"

            texto_html += f"<h1 style='color:#7dcfff;'>Campo electrico principal z = {z_texto}, t = {t_texto}</h1>"


            # Obtenemos texto de mostrar_valores_campos() SIN modificar el label
            texto_html += mostrar_valores_campos(resultados, obj_datos)
            texto_html += "<hr>"
            texto_html +="</body>"

    # Finalmente, mostramos todo el texto junto
    interfaz_obj.label_resultado.setText(texto_html)
    
    boton_exportar_campo("campo_electrico_exportado", texto_html)
        
def boton_calcular_campo_magnetico(interfaz_obj):
    if obj_datos is None:
        QMessageBox.warning(
            interfaz_obj,
            "Calcular Campo",
            "No se encontraron datos."
        )
        return

    # --- Lectura de valores ---

    valores_direccion = {
        "direccionA": interfaz_obj.inputs_valores["direccionA"].text().strip(),
        "direccionB": interfaz_obj.inputs_valores["direccionB"].text().strip(),
    }

    # --- Validación de dirección ---
    direcciones_validas = {"ax", "ay", "az", "-ax", "-ay", "-az"}
    for nombre, texto in valores_direccion.items():
        if texto:
            if texto not in direcciones_validas:
                QMessageBox.warning(
                    interfaz_obj,
                    "Error en dirección",
                    f"El campo '{nombre}' contiene un valor no válido.\n"
                    "Solo se permiten: ax, ay, az, -ax, -ay, -az."
                )
                return
        else:
            QMessageBox.warning(
                interfaz_obj,
                "Campo vacío",
                f"El campo '{nombre}' no puede estar vacío."
            )
            return

    # --- Guardar direcciones tal cual ---
    interfaz_obj.direccionA = valores_direccion["direccionA"]
    interfaz_obj.direccionB = valores_direccion["direccionB"]

    tiempos = [0, (1 / obj_datos.f) / 4, (1 / obj_datos.f) / 2, (3 * (1 / obj_datos.f)) / 4, 1 / obj_datos.f]
    posiciones_z = [0, obj_datos.lambda_onda / 3]
    
    tiempos_simbolicos = ["0", "t/4", "t/2", "3t/4", "t"]
    posiciones_z_simbolicas = ["0", "λ/3"]

    # Inicializa texto acumulado antes de los bucles
    texto_html = ""

    # --- Llamar a la función principal ---

    for i_z, z in enumerate(posiciones_z):
        for i_t, t in enumerate(tiempos):

            resultados = evaluar_campo_magnetico(
                numero_k=obj_datos.k,
                numero_z=z,
                numero_t=t,
                direccion_A=interfaz_obj.direccionA,
                direccion_B=interfaz_obj.direccionB,
                obj_datos=obj_datos
            )    

            # Agregamos encabezado con los valores evaluados

            z_texto = posiciones_z_simbolicas[i_z]
            t_texto = tiempos_simbolicos[i_t]
            texto_html +="<br>"
            texto_html +="<head><style>body {background-color: black;}</style></head>"
            texto_html +="<body>"

            texto_html += f"<h1 style='color:#7dcfff;'>Campo magnetico principal z = {z_texto}, t = {t_texto}</h1>"


            # Obtenemos texto de mostrar_valores_campos() SIN modificar el label
            texto_html += mostrar_valores_campos(resultados, obj_datos)
            texto_html += "<hr>"
            texto_html +="</body>"

    # Finalmente, mostramos todo el texto junto
    interfaz_obj.label_resultado.setText(texto_html)
    
    boton_exportar_campo("campo_magentico_exportado", texto_html)

def boton_calcular_tiempos(interfaz_obj):
    if obj_datos is None:
        QMessageBox.warning(
            interfaz_obj,
            "Calcular Campo",
            "No se encontraron datos."
        )
        return
    
    posiciones_z = [0, obj_datos.lambda_onda / 3]
    
    posiciones_z_simbolicas = ["0", "λ/3"]

    # --- Llamar a la función principal ---

    texto_html = "<html><head><style>body {background-color: black;}</style></head><body>"

    posiciones_indices = [0, 1, 2, 3]

    # Convertimos los vértices a lista para poder acceder por índice
    try:
        vertices = list(obj_datos.vertices_cartesianos_phi_pos.items())
        _ ,primer_vertice = next(iter(obj_datos.vertices_cartesianos_phi_pos.items()))
    except:
        vertices = list(obj_datos.vertices_cartesianos.items())
        _ ,primer_vertice = next(iter(obj_datos.vertices_cartesianos.items()))
        
    for i_z, z in enumerate(posiciones_z):
        for posicion in posiciones_indices:
            # Asegurarse de que no se salga del rango
            if posicion >= len(vertices):
                continue

            # Tomar el vértice correspondiente
            _ , valores = vertices[posicion]

            # Calcular el valor temporal en el vértice
            t_valor = evaluar_tiempos_vertices(
                numero_x=primer_vertice['x'], 
                numero_y=primer_vertice['y'],  
                numero_k=obj_datos.k, 
                numero_z=z, 
                numero_w=obj_datos.w,
                posicion_vertice=posicion,
                obj_datos=obj_datos
            )

            z_texto = posiciones_z_simbolicas[i_z]

            # Mostrar los valores específicos de ese vértice
            texto_html += (
                f"<h1 style='color:#7dcfff;'>"
                f"Valor tiempo en el Vértice | z = {z_texto} | "
                f"Coordenadas = ({formato_ingenieria(valores['x'])}, {formato_ingenieria(valores['y'])})"
                f"</h1>"
            )
            texto_html += "<hr>"
            texto_html += f"<h2 style='color:#8C8AD8;'>Vertice #{posicion + 1}</h2>"
            texto_html += mostrar_valores_tiempo_vertices(t_valor, obj_datos)
            texto_html += "<hr>"

    texto_html += "</body></html>"

    interfaz_obj.label_resultado_tiempos.setText(texto_html)
    
    boton_exportar_campo("Tiempo en Vertices Exportado", texto_html)
