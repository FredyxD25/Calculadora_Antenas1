import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from logic import *
from PyQt6.QtWidgets import QTableWidgetItem, QMessageBox


# --- Logica ----

def evaluar_formula(interfaz_obj, asignacion):
    """
    Evalúa las fórmulas definidas en el interfaz_objeto 'interfaz_obj' (generalmente la interfaz)
    y devuelve los resultados del cálculo.
    """
    try:
        # --- A ---
        if interfaz_obj.formula_A.strip():
            interfaz_obj.A_val = reemplazar_formula(interfaz_obj.formula_A, asignacion)
        else:
            if interfaz_obj.numero_A is not None:
                interfaz_obj.A_val = convertir(interfaz_obj.inputs_valores["A"].text().strip().replace(",", "."))
            else:
                interfaz_obj.A_val = None

        # --- B ---
        if interfaz_obj.formula_B.strip():
            interfaz_obj.B_val = reemplazar_formula(interfaz_obj.formula_B, asignacion)
        else:
            if interfaz_obj.numero_B is not None:
                interfaz_obj.B_val = convertir(interfaz_obj.inputs_valores["B"].text().strip().replace(",", "."))
            else:
                interfaz_obj.B_val = None

        # --- φA ---
        if interfaz_obj.formula_phiA.strip():
            interfaz_obj.phiA_val = reemplazar_formula(interfaz_obj.formula_phiA, asignacion)
        else:
            if interfaz_obj.numero_phiA is not None:
                interfaz_obj.phiA_val = convertir(interfaz_obj.inputs_valores["phiA"].text().strip().replace(",", "."))
            else:
                interfaz_obj.phiA_val = None

        # --- φB ---
        if interfaz_obj.formula_phiB.strip():
            interfaz_obj.phiB_val = reemplazar_formula(interfaz_obj.formula_phiB, asignacion)
        else:
            if interfaz_obj.numero_phiB is not None:
                interfaz_obj.phiB_val = convertir(interfaz_obj.inputs_valores["phiB"].text().strip().replace(",", "."))
            else:
                interfaz_obj.phiB_val = None

        # --- Frecuencia ---
        if interfaz_obj.formula_freq.strip():
            interfaz_obj.freq_val = reemplazar_formula(interfaz_obj.formula_freq, asignacion)
        else:
            if interfaz_obj.numero_freq is not None:
                interfaz_obj.freq_val = convertir(interfaz_obj.inputs_valores["freq"].text().strip().replace(",", "."))
            else:
                interfaz_obj.freq_val = None

        # --- Theta ---
        if interfaz_obj.formula_theta.strip():
            interfaz_obj.theta_val = reemplazar_formula(interfaz_obj.formula_theta, asignacion)
        else:
            if interfaz_obj.numero_theta is not None:
                interfaz_obj.theta_val = convertir(interfaz_obj.inputs_valores["theta"].text().strip().replace(",", "."))
            else:
                interfaz_obj.theta_val = None

        # --- Validación de datos ---
        try:
            valores = [interfaz_obj.A_val, interfaz_obj.B_val, interfaz_obj.phiA_val, interfaz_obj.phiB_val, interfaz_obj.theta_val]
            completos = sum(v is not None for v in valores)
            if completos < 4 or interfaz_obj.freq_val is None:
                QMessageBox.warning(
                    interfaz_obj,
                    "Datos incompletos",
                    "Debe ingresar al menos 4 de los 5 valores y la frecuencia antes de continuar."
                )
                return

            datos_interfaz = ejecucion_funciones(
                A=interfaz_obj.A_val,
                B=interfaz_obj.B_val,
                phiA=interfaz_obj.phiA_val,
                phiB=interfaz_obj.phiB_val,
                f=interfaz_obj.freq_val,
                Theta=interfaz_obj.theta_val
            )

        except Exception as e:
            return "Error al crear el interfaz_objeto: " + str(e)

        resultados_calculos = datos_interfaz.resolver()
        return resultados_calculos

    except Exception as e:
        return "No se pudo evaluar valores: " + str(e)

def evaluar_campo_electrico(numero_k, numero_z, numero_t, direccion_A, direccion_B, obj_datos): 
    resultado = {
        "Ex_s_1": None, "Ey_s_1": None, "Ez_s_1": None, "E_sym_1": None,
        "Ex_n_1": None, "Ey_n_1": None, "Ez_n_1": None, "E_num_1": None,
        "Ex_s_2": None, "Ey_s_2": None, "Ez_s_2": None, "E_sym_2": None,
        "Ex_n_2": None, "Ey_n_2": None, "Ez_n_2": None, "E_num_2": None
    }

    # ------------------- CASO 1 -------------------
    if obj_datos.B_real is not None and obj_datos.A_real is None:
        for i, A in enumerate([obj_datos.A1, obj_datos.A2], start=1):
            Ex_s, Ey_s, Ez_s, E_sym = campo_electrico(
                A=A, B=obj_datos.B_real,
                phiA=obj_datos.phiA_real, phiB=obj_datos.phiB_real, w=None,
                k=None, z=None, t=None,
                direccion_A=direccion_A, direccion_B=direccion_B
            )
            
            Hx_s, Hy_s, Hz_s, H_sym = campo_magnetico_desde_electrico(
                            E_sym[0].evalf(), 
                            E_sym[1].evalf(), 
                            E_sym[2].evalf(), 
                            eta=120 * math.pi
                        ) 
            
            P_sym = vector_poynting(E_sym, H_sym)
            
            Ex_n, Ey_n, Ez_n, E_num = campo_electrico(
                A=A, B=obj_datos.B_real,
                phiA=obj_datos.phiA_real, phiB=obj_datos.phiB_real, w=obj_datos.w,
                k=numero_k, z=numero_z, t=numero_t,
                direccion_A=direccion_A, direccion_B=direccion_B
            )
            
            Hx_n, Hy_n, Hz_n, H_num = campo_magnetico_desde_electrico(
                            E_num[0], 
                            E_num[1], 
                            E_num[2], 
                            eta=120 * math.pi
                        )
            
            P_num = vector_poynting(E_num, H_num)
            
            resultado.update({
                f"Ex_s_{i}": Ex_s, f"Ey_s_{i}": Ey_s, f"Ez_s_{i}": Ez_s, f"E_sym_{i}": E_sym,
                f"Ex_n_{i}": Ex_n, f"Ey_n_{i}": Ey_n, f"Ez_n_{i}": Ez_n, f"E_num_{i}": E_num,
                f"Hx_s_{i}": Hx_s, f"Hy_s_{i}": Hy_s, f"Hz_s_{i}": Hz_s, f"H_sym_{i}": H_sym,
                f"Hx_n_{i}": Hx_n, f"Hy_n_{i}": Hy_n, f"Hz_n_{i}": Hz_n, f"H_num_{i}": H_num,
                f"P_sym_{i}": P_sym, f"P_num_{i}": P_num
            })
    # ------------------- CASO 2 -------------------
    elif obj_datos.A_real is not None and obj_datos.B_real is None:
        for i, B in enumerate([obj_datos.B1, obj_datos.B2], start=1):
            Ex_s, Ey_s, Ez_s, E_sym = campo_electrico(
                A=obj_datos.A_real, B=B,
                phiA=obj_datos.phiA_real, phiB=obj_datos.phiB_real, w=None,
                k=None, z=None, t=None,
                direccion_A=direccion_A, direccion_B=direccion_B
            )
            
            Hx_s, Hy_s, Hz_s, H_sym = campo_magnetico_desde_electrico(
                            E_sym[0].evalf(), 
                            E_sym[1].evalf(), 
                            E_sym[2].evalf(), 
                            eta=120 * math.pi
                        ) 
            
            P_sym = vector_poynting(E_sym, H_sym)
            
            Ex_n, Ey_n, Ez_n, E_num = campo_electrico(
                A=obj_datos.A_real, B=B,
                phiA=obj_datos.phiA_real, phiB=obj_datos.phiB_real, w=obj_datos.w,
                k=numero_k, z=numero_z, t=numero_t,
                direccion_A=direccion_A, direccion_B=direccion_B
            )
            
            Hx_n, Hy_n, Hz_n, H_num = campo_magnetico_desde_electrico(
                            E_num[0], 
                            E_num[1], 
                            E_num[2], 
                            eta=120 * math.pi
                        )
            
            P_num = vector_poynting(E_num, H_num)
            
            resultado.update({
                f"Ex_s_{i}": Ex_s, f"Ey_s_{i}": Ey_s, f"Ez_s_{i}": Ez_s, f"E_sym_{i}": E_sym,
                f"Ex_n_{i}": Ex_n, f"Ey_n_{i}": Ey_n, f"Ez_n_{i}": Ez_n, f"E_num_{i}": E_num,
                f"Hx_s_{i}": Hx_s, f"Hy_s_{i}": Hy_s, f"Hz_s_{i}": Hz_s, f"H_sym_{i}": H_sym,
                f"Hx_n_{i}": Hx_n, f"Hy_n_{i}": Hy_n, f"Hz_n_{i}": Hz_n, f"H_num_{i}": H_num,
                f"P_sym_{i}": P_sym, f"P_num_{i}": P_num
            })
    # ------------------- CASO 3 -------------------
    elif obj_datos.phiB_real is not None and obj_datos.phiA_real is None:
        pares_phiA = [obj_datos.phiA_pos, obj_datos.phiA_neg]
        for i, phiA in enumerate(pares_phiA, start=1):
            Ex_s, Ey_s, Ez_s, E_sym = campo_electrico(
                A=obj_datos.A_real, B=obj_datos.B_real,
                phiA=phiA, phiB=obj_datos.phiB_real, w=None,
                k=None, z=None, t=None,
                direccion_A=direccion_A, direccion_B=direccion_B
            )
            
            Hx_s, Hy_s, Hz_s, H_sym = campo_magnetico_desde_electrico(
                            E_sym[0].evalf(), 
                            E_sym[1].evalf(), 
                            E_sym[2].evalf(), 
                            eta=120 * math.pi
                        ) 
            
            P_sym = vector_poynting(E_sym, H_sym)
            
            Ex_n, Ey_n, Ez_n, E_num = campo_electrico(
                A=obj_datos.A_real, B=obj_datos.B_real,
                phiA=phiA, phiB=obj_datos.phiB_real, w=obj_datos.w,
                k=numero_k, z=numero_z, t=numero_t,
                direccion_A=direccion_A, direccion_B=direccion_B
            )
            
            Hx_n, Hy_n, Hz_n, H_num = campo_magnetico_desde_electrico(
                            E_num[0], 
                            E_num[1], 
                            E_num[2], 
                            eta=120 * math.pi
                        )
            
            P_num = vector_poynting(E_num, H_num)
            
            resultado.update({
                f"Ex_s_{i}": Ex_s, f"Ey_s_{i}": Ey_s, f"Ez_s_{i}": Ez_s, f"E_sym_{i}": E_sym,
                f"Ex_n_{i}": Ex_n, f"Ey_n_{i}": Ey_n, f"Ez_n_{i}": Ez_n, f"E_num_{i}": E_num,
                f"Hx_s_{i}": Hx_s, f"Hy_s_{i}": Hy_s, f"Hz_s_{i}": Hz_s, f"H_sym_{i}": H_sym,
                f"Hx_n_{i}": Hx_n, f"Hy_n_{i}": Hy_n, f"Hz_n_{i}": Hz_n, f"H_num_{i}": H_num,
                f"P_sym_{i}": P_sym, f"P_num_{i}": P_num
            })
    # ------------------- CASO 4 -------------------
    elif obj_datos.phiA_real is not None and obj_datos.phiB_real is None:
        pares_phiB = [obj_datos.phiB_pos, obj_datos.phiB_neg]
        for i, phiB in enumerate(pares_phiB, start=1):
            Ex_s, Ey_s, Ez_s, E_sym = campo_electrico(
                A=obj_datos.A_real, B=obj_datos.B_real,
                phiA=obj_datos.phiA_real, phiB=phiB, w=None,
                k=None, z=None, t=None,
                direccion_A=direccion_A, direccion_B=direccion_B
            )
            
            Hx_s, Hy_s, Hz_s, H_sym = campo_magnetico_desde_electrico(
                            E_sym[0].evalf(), 
                            E_sym[1].evalf(), 
                            E_sym[2].evalf(), 
                            eta=120 * math.pi
                        ) 
            
            P_sym = vector_poynting(E_sym, H_sym)
            
            Ex_n, Ey_n, Ez_n, E_num = campo_electrico(
                A=obj_datos.A_real, B=obj_datos.B_real,
                phiA=obj_datos.phiA_real, phiB=phiB, w=obj_datos.w,
                k=numero_k, z=numero_z, t=numero_t,
                direccion_A=direccion_A, direccion_B=direccion_B
            )
            
            Hx_n, Hy_n, Hz_n, H_num = campo_magnetico_desde_electrico(
                            E_num[0], 
                            E_num[1], 
                            E_num[2], 
                            eta=120 * math.pi
                        )
            
            P_num = vector_poynting(E_num, H_num)
            
            resultado.update({
                f"Ex_s_{i}": Ex_s, f"Ey_s_{i}": Ey_s, f"Ez_s_{i}": Ez_s, f"E_sym_{i}": E_sym,
                f"Ex_n_{i}": Ex_n, f"Ey_n_{i}": Ey_n, f"Ez_n_{i}": Ez_n, f"E_num_{i}": E_num,
                f"Hx_s_{i}": Hx_s, f"Hy_s_{i}": Hy_s, f"Hz_s_{i}": Hz_s, f"H_sym_{i}": H_sym,
                f"Hx_n_{i}": Hx_n, f"Hy_n_{i}": Hy_n, f"Hz_n_{i}": Hz_n, f"H_num_{i}": H_num,
                f"P_sym_{i}": P_sym, f"P_num_{i}": P_num
            })
    # ------------------- CASO 5 -------------------
    elif (
        obj_datos.A_real is not None and
        obj_datos.B_real is not None and
        obj_datos.phiA_real is not None and
        obj_datos.phiB_real is not None
    ):
        Ex_s, Ey_s, Ez_s, E_sym = campo_electrico(
            A=obj_datos.A_real, B=obj_datos.B_real,
            phiA=obj_datos.phiA_real, phiB=obj_datos.phiB_real, w=None,
                k=None, z=None, t=None,
            direccion_A=direccion_A, direccion_B=direccion_B
        )
        
        Hx_s, Hy_s, Hz_s, H_sym = campo_magnetico_desde_electrico(
                            E_sym[0].evalf(), 
                            E_sym[1].evalf(), 
                            E_sym[2].evalf(), 
                            eta=120 * math.pi
                        ) 
        
        P_sym = vector_poynting(E_sym, H_sym)
        
        Ex_n, Ey_n, Ez_n, E_num = campo_electrico(
            A=obj_datos.A_real, B=obj_datos.B_real,
            phiA=obj_datos.phiA_real, phiB=obj_datos.phiB_real, w=obj_datos.w,
            k=numero_k, z=numero_z, t=numero_t,
            direccion_A=direccion_A, direccion_B=direccion_B
        )
        
        Hx_n, Hy_n, Hz_n, H_num = campo_magnetico_desde_electrico(
                            E_num[0], 
                            E_num[1], 
                            E_num[2], 
                            eta=120 * math.pi
                        )
        
        P_num = vector_poynting(E_num, H_num)

        resultado.update({
            "Ex_s_1": Ex_s, "Ey_s_1": Ey_s, "Ez_s_1": Ez_s, "E_sym_1": E_sym,
            "Ex_n_1": Ex_n, "Ey_n_1": Ey_n, "Ez_n_1": Ez_n, "E_num_1": E_num,
            "Ex_s_2": None, "Ey_s_2": None, "Ez_s_2": None, "E_sym_2": None,
            "Ex_n_2": None, "Ey_n_2": None, "Ez_n_2": None, "E_num_2": None,
            "Hx_s_1": Hx_s, "Hy_s_1": Hy_s, "Hz_s_1": Hz_s, "H_sym_1": H_sym,
            "Hx_n_1": Hx_n, "Hy_n_1": Hy_n, "Hz_n_1": Hz_n, "H_num_1": H_num,
            "Hx_s_2": None, "Hy_s_2": None, "Hz_s_2": None, "H_sym_2": None,
            "Hx_n_2": None, "Hy_n_2": None, "Hz_n_2": None, "H_num_2": None,
            "P_sym_1": P_sym, "P_num_1": P_num, "P_sym_2": None, "P_num_2": None
        })

    return resultado

def evaluar_campo_magnetico(numero_k, numero_z, numero_t, direccion_A, direccion_B, obj_datos): 
    resultado = {
        "Ex_s_1": None, "Ey_s_1": None, "Ez_s_1": None, "E_sym_1": None,
        "Ex_n_1": None, "Ey_n_1": None, "Ez_n_1": None, "E_num_1": None,
        "Ex_s_2": None, "Ey_s_2": None, "Ez_s_2": None, "E_sym_2": None,
        "Ex_n_2": None, "Ey_n_2": None, "Ez_n_2": None, "E_num_2": None
    }

    # ------------------- CASO 1 -------------------
    if obj_datos.B_real is not None and obj_datos.A_real is None:
        for i, A in enumerate([obj_datos.A1, obj_datos.A2], start=1):
            
            Hx_s, Hy_s, Hz_s, H_sym = campo_magnetico(
                A=A, B=obj_datos.B_real,
                phiA=obj_datos.phiA_real, phiB=obj_datos.phiB_real, w=None,
                k=None, z=None, t=None,
                direccion_A=direccion_A, direccion_B=direccion_B
            )
            
            Ex_s, Ey_s, Ez_s, E_sym = campo_electrico_desde_magnetico(
                            H_sym[0].evalf(), 
                            H_sym[1].evalf(), 
                            H_sym[2].evalf(), 
                            eta=120 * math.pi
                        ) 
            
            P_sym = vector_poynting(E_sym, H_sym)
            
            Hx_n, Hy_n, Hz_n, H_num = campo_magnetico(
                A=A, B=obj_datos.B_real,
                phiA=obj_datos.phiA_real, phiB=obj_datos.phiB_real, w=obj_datos.w,
                k=numero_k, z=numero_z, t=numero_t,
                direccion_A=direccion_A, direccion_B=direccion_B
            )
            
            Ex_n, Ey_n, Ez_n, E_num = campo_electrico_desde_magnetico(
                            H_num[0], 
                            H_num[1], 
                            H_num[2], 
                            eta=120 * math.pi
                        )
            
            P_num = vector_poynting(E_num, H_num)
            
            resultado.update({
                f"Ex_s_{i}": Ex_s, f"Ey_s_{i}": Ey_s, f"Ez_s_{i}": Ez_s, f"E_sym_{i}": E_sym,
                f"Ex_n_{i}": Ex_n, f"Ey_n_{i}": Ey_n, f"Ez_n_{i}": Ez_n, f"E_num_{i}": E_num,
                f"Hx_s_{i}": Hx_s, f"Hy_s_{i}": Hy_s, f"Hz_s_{i}": Hz_s, f"H_sym_{i}": H_sym,
                f"Hx_n_{i}": Hx_n, f"Hy_n_{i}": Hy_n, f"Hz_n_{i}": Hz_n, f"H_num_{i}": H_num,
                f"P_sym_{i}": P_sym, f"P_num_{i}": P_num
            })

    # ------------------- CASO 2 -------------------
    elif obj_datos.A_real is not None and obj_datos.B_real is None:
        for i, B in enumerate([obj_datos.B1, obj_datos.B2], start=1):
            
            Hx_s, Hy_s, Hz_s, H_sym = campo_magnetico(
                A=obj_datos.A_real, B=B,
                phiA=obj_datos.phiA_real, phiB=obj_datos.phiB_real, w=None,
                k=None, z=None, t=None,
                direccion_A=direccion_A, direccion_B=direccion_B
            )
            
            Ex_s, Ey_s, Ez_s, E_sym = campo_electrico_desde_magnetico(
                            H_sym[0].evalf(), 
                            H_sym[1].evalf(), 
                            H_sym[2].evalf(), 
                            eta=120 * math.pi
                        ) 
            
            P_sym = vector_poynting(E_sym, H_sym)
            
            Hx_n, Hy_n, Hz_n, H_num = campo_magnetico(
                A=obj_datos.A_real, B=B,
                phiA=obj_datos.phiA_real, phiB=obj_datos.phiB_real, w=obj_datos.w,
                k=numero_k, z=numero_z, t=numero_t,
                direccion_A=direccion_A, direccion_B=direccion_B
            )
            
            Ex_n, Ey_n, Ez_n, E_num = campo_electrico_desde_magnetico(
                            H_num[0], 
                            H_num[1], 
                            H_num[2], 
                            eta=120 * math.pi
                        )
            
            P_num = vector_poynting(E_num, H_num)
            
            resultado.update({
                f"Ex_s_{i}": Ex_s, f"Ey_s_{i}": Ey_s, f"Ez_s_{i}": Ez_s, f"E_sym_{i}": E_sym,
                f"Ex_n_{i}": Ex_n, f"Ey_n_{i}": Ey_n, f"Ez_n_{i}": Ez_n, f"E_num_{i}": E_num,
                f"Hx_s_{i}": Hx_s, f"Hy_s_{i}": Hy_s, f"Hz_s_{i}": Hz_s, f"H_sym_{i}": H_sym,
                f"Hx_n_{i}": Hx_n, f"Hy_n_{i}": Hy_n, f"Hz_n_{i}": Hz_n, f"H_num_{i}": H_num,
                f"P_sym_{i}": P_sym, f"P_num_{i}": P_num
            })
    # ------------------- CASO 3 -------------------
    elif obj_datos.phiB_real is not None and obj_datos.phiA_real is None:
        pares_phiA = [obj_datos.phiA_pos, obj_datos.phiA_neg]
        for i, phiA in enumerate(pares_phiA, start=1):
            
            Hx_s, Hy_s, Hz_s, H_sym = campo_magnetico(
                A=obj_datos.A_real, B=obj_datos.B_real,
                phiA=phiA, phiB=obj_datos.phiB_real, w=None,
                k=None, z=None, t=None,
                direccion_A=direccion_A, direccion_B=direccion_B
            )
            
            Ex_s, Ey_s, Ez_s, E_sym = campo_electrico_desde_magnetico(
                            H_sym[0].evalf(), 
                            H_sym[1].evalf(), 
                            H_sym[2].evalf(), 
                            eta=120 * math.pi
                        ) 
            
            P_sym = vector_poynting(E_sym, H_sym)
            
            Hx_n, Hy_n, Hz_n, H_num = campo_magnetico(
                A=obj_datos.A_real, B=obj_datos.B_real,
                phiA=phiA, phiB=obj_datos.phiB_real, w=obj_datos.w,
                k=numero_k, z=numero_z, t=numero_t,
                direccion_A=direccion_A, direccion_B=direccion_B
            )
            
            Ex_n, Ey_n, Ez_n, E_num = campo_electrico_desde_magnetico(
                            H_num[0], 
                            H_num[1], 
                            H_num[2], 
                            eta=120 * math.pi
                        )
            
            P_num = vector_poynting(E_num, H_num)
            
            resultado.update({
                f"Ex_s_{i}": Ex_s, f"Ey_s_{i}": Ey_s, f"Ez_s_{i}": Ez_s, f"E_sym_{i}": E_sym,
                f"Ex_n_{i}": Ex_n, f"Ey_n_{i}": Ey_n, f"Ez_n_{i}": Ez_n, f"E_num_{i}": E_num,
                f"Hx_s_{i}": Hx_s, f"Hy_s_{i}": Hy_s, f"Hz_s_{i}": Hz_s, f"H_sym_{i}": H_sym,
                f"Hx_n_{i}": Hx_n, f"Hy_n_{i}": Hy_n, f"Hz_n_{i}": Hz_n, f"H_num_{i}": H_num,
                f"P_sym_{i}": P_sym, f"P_num_{i}": P_num
            })

    # ------------------- CASO 4 -------------------
    elif obj_datos.phiA_real is not None and obj_datos.phiB_real is None:
        pares_phiB = [obj_datos.phiB_pos, obj_datos.phiB_neg]
        for i, phiB in enumerate(pares_phiB, start=1):
            
            Hx_s, Hy_s, Hz_s, H_sym = campo_magnetico(
                A=obj_datos.A_real, B=obj_datos.B_real,
                phiA=obj_datos.phiA_real, phiB=phiB, w=None,
                k=None, z=None, t=None,
                direccion_A=direccion_A, direccion_B=direccion_B
            )
            
            Ex_s, Ey_s, Ez_s, E_sym = campo_electrico_desde_magnetico(
                            H_sym[0].evalf(), 
                            H_sym[1].evalf(), 
                            H_sym[2].evalf(), 
                            eta=120 * math.pi
                        ) 
            
            P_sym = vector_poynting(E_sym, H_sym)
            
            Hx_n, Hy_n, Hz_n, H_num = campo_magnetico(
                A=obj_datos.A_real, B=obj_datos.B_real,
                phiA=obj_datos.phiA_real, phiB=phiB, w=obj_datos.w,
                k=numero_k, z=numero_z, t=numero_t,
                direccion_A=direccion_A, direccion_B=direccion_B
            )
            
            Ex_n, Ey_n, Ez_n, E_num = campo_electrico_desde_magnetico(
                            H_num[0], 
                            H_num[1], 
                            H_num[2], 
                            eta=120 * math.pi
                        )
            
            P_num = vector_poynting(E_num, H_num)
            
            resultado.update({
                f"Ex_s_{i}": Ex_s, f"Ey_s_{i}": Ey_s, f"Ez_s_{i}": Ez_s, f"E_sym_{i}": E_sym,
                f"Ex_n_{i}": Ex_n, f"Ey_n_{i}": Ey_n, f"Ez_n_{i}": Ez_n, f"E_num_{i}": E_num,
                f"Hx_s_{i}": Hx_s, f"Hy_s_{i}": Hy_s, f"Hz_s_{i}": Hz_s, f"H_sym_{i}": H_sym,
                f"Hx_n_{i}": Hx_n, f"Hy_n_{i}": Hy_n, f"Hz_n_{i}": Hz_n, f"H_num_{i}": H_num,
                f"P_sym_{i}": P_sym, f"P_num_{i}": P_num
            })
    # ------------------- CASO 5 -------------------
    elif (
        obj_datos.A_real is not None and
        obj_datos.B_real is not None and
        obj_datos.phiA_real is not None and
        obj_datos.phiB_real is not None
    ):
        Hx_s, Hy_s, Hz_s, H_sym = campo_magnetico(
            A=obj_datos.A_real, B=obj_datos.B_real,
            phiA=obj_datos.phiA_real, phiB=obj_datos.phiB_real, w=None,
                k=None, z=None, t=None,
            direccion_A=direccion_A, direccion_B=direccion_B
        )
        
        Ex_s, Ey_s, Ez_s, E_sym = campo_electrico_desde_magnetico(
                            H_sym[0].evalf(), 
                            H_sym[1].evalf(), 
                            H_sym[2].evalf(), 
                            eta=120 * math.pi
                        ) 
        
        P_sym = vector_poynting(E_sym, H_sym)
        
        Hx_n, Hy_n, Hz_n, H_num = campo_magnetico(
            A=obj_datos.A_real, B=obj_datos.B_real,
            phiA=obj_datos.phiA_real, phiB=obj_datos.phiB_real, w=obj_datos.w,
            k=numero_k, z=numero_z, t=numero_t,
            direccion_A=direccion_A, direccion_B=direccion_B
        )
        
        Ex_n, Ey_n, Ez_n, E_num = campo_electrico_desde_magnetico(
                            H_num[0], 
                            H_num[1], 
                            H_num[2], 
                            eta=120 * math.pi
                        )
        
        P_num = vector_poynting(E_num, H_num)
        
        resultado.update({
            "Ex_s_1": Ex_s, "Ey_s_1": Ey_s, "Ez_s_1": Ez_s, "E_sym_1": E_sym,
            "Ex_n_1": Ex_n, "Ey_n_1": Ey_n, "Ez_n_1": Ez_n, "E_num_1": E_num,
            "Ex_s_2": None, "Ey_s_2": None, "Ez_s_2": None, "E_sym_2": None,
            "Ex_n_2": None, "Ey_n_2": None, "Ez_n_2": None, "E_num_2": None,
            "Hx_s_1": Hx_s, "Hy_s_1": Hy_s, "Hz_s_1": Hz_s, "H_sym_1": H_sym,
            "Hx_n_1": Hx_n, "Hy_n_1": Hy_n, "Hz_n_1": Hz_n, "H_num_1": H_num,
            "Hx_s_2": None, "Hy_s_2": None, "Hz_s_2": None, "H_sym_2": None,
            "Hx_n_2": None, "Hy_n_2": None, "Hz_n_2": None, "H_num_2": None,
            "P_sym_1": P_sym, "P_num_1": P_num, "P_sym_2": None, "P_num_2": None
        })

    return resultado

def convertir(valor_str):
    try:
        # Si es un número entero (sin punto decimal)
        if valor_str.isdigit():
            return int(valor_str)
        # Si es un número decimal
        return float(valor_str)
    except ValueError:
        # Si está vacío o no es número, retorna 0.0 por defecto
        return None

def reemplazar_formula(formula, asignacion):
    resultado = ''
    for char in formula:
        if char.isalpha() and char in asignacion:
            resultado += str(asignacion[char])
        else:
            resultado += char

    # Reemplaza comas por puntos
    resultado = resultado.replace(",", ".")
    # Reemplaza ^ por ** (para potencias en Python)
    resultado = resultado.replace("^", "**")

    # Intenta evaluar la expresión
    try:
        valor = eval(resultado)
        if isinstance(valor, (int, float)):
            # Devuelve el número completo (sin notación científica)
            if valor.is_integer():
                return int(valor)
            else:
                return round(valor, 2)
        else:
            return resultado
    except:
        # Si no se puede evaluar, devuelve el texto corregido
        return resultado

def revisar_codigo(codigo):
    if not codigo.isdigit():
        return  '⚠️ Solo números permitidos'
    if len(codigo) != 11:
        return  '⚠️ Máximo 11 dígitos'
    codigo_invertido = codigo[::-1].replace('0', '1')
    return codigo_invertido

def asignar_valores_tabla(interfaz_obj, codigo_invertido):
    letras = [chr(i) for i in range(ord('a'), ord('k') + 1)]
    asignacion = {}
    
    for i, letra in enumerate(letras):
        valor = codigo_invertido[i] if i < len(codigo_invertido) else '-'
        interfaz_obj.table.setItem(0, i, QTableWidgetItem(str(valor)))
        interfaz_obj.table.setItem(1, i, QTableWidgetItem(letra))
        if valor != '-':
            try:
                asignacion[letra] = int(valor)
            except Exception:
                asignacion[letra] = 0
    return asignacion

def evaluar_tiempos_vertices(numero_x, numero_y, numero_k, numero_z, numero_w, posicion_vertice, obj_datos):
    resultado = {"Tiempo1": None, "Tiempo2": None}
    if obj_datos.B_real is not None and obj_datos.A_real is None:
        for i, A in enumerate([obj_datos.A1, obj_datos.A2], start=1):
            
            tiempo = calcular_tiempo_vertices(
                        x = numero_x, y = numero_y, A = A, B = obj_datos.B_real, 
                        phiA=obj_datos.phiA_real, phiB=obj_datos.phiB_real , k = numero_k, 
                        z = numero_z, w = numero_w, posicion_index=posicion_vertice)
            
            resultado.update({f"Tiempo{i}": tiempo})
            
    elif obj_datos.A_real is not None and obj_datos.B_real is None:
        for i, B in enumerate([obj_datos.B1, obj_datos.B2], start=1):
            tiempo = calcular_tiempo_vertices(
                        x = numero_x, y = numero_y, A = obj_datos.A_real, B = B, 
                        phiA=obj_datos.phiA_real, phiB=obj_datos.phiB_real , k = numero_k, 
                        z = numero_z, w = numero_w, posicion_index=posicion_vertice)
            
            resultado.update({f"Tiempo{i}": tiempo})
            
    elif obj_datos.phiB_real is not None and obj_datos.phiA_real is None:
        pares_phiA = [obj_datos.phiA_pos, obj_datos.phiA_neg]
        for i, phiA in enumerate(pares_phiA, start=1):
            tiempo = calcular_tiempo_vertices(
                        x = numero_x, y = numero_y, A = obj_datos.A_real, B = obj_datos.B_real, 
                        phiA=phiA, phiB=obj_datos.phiB_real , k = numero_k, 
                        z = numero_z, w = numero_w, posicion_index=posicion_vertice)
            
            resultado.update({f"Tiempo{i}": tiempo})
            
    elif obj_datos.phiA_real is not None and obj_datos.phiB_real is None:
        pares_phiB = [obj_datos.phiB_pos, obj_datos.phiB_neg]
        for i, phiB in enumerate(pares_phiB, start=1):
            tiempo = calcular_tiempo_vertices(
                        x = numero_x, y = numero_y, A = obj_datos.A_real, B = obj_datos.B_real, 
                        phiA=obj_datos.phiA_real, phiB=phiB , k = numero_k, 
                        z = numero_z, w = numero_w, posicion_index=posicion_vertice)
            
            resultado.update({f"Tiempo{i}": tiempo})
    elif (
        obj_datos.A_real is not None and
        obj_datos.B_real is not None and
        obj_datos.phiA_real is not None and
        obj_datos.phiB_real is not None
    ):
        tiempo = calcular_tiempo_vertices(x = numero_x, y = numero_y, A=obj_datos.A_real, B=obj_datos.B_real,
            phiA=obj_datos.phiA_real, phiB=obj_datos.phiB_real, k = numero_k, 
            z = numero_z, w = numero_w, posicion_index=posicion_vertice)
        
        resultado.update({"Tiempo1": tiempo,"Tiempo2": None})
        
    return resultado
# ------------

def temp():
    return
