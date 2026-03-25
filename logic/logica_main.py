from formulas import *
from grafica import *
from formatos import *
from .logica_formulas import * 

class ejecucion_funciones:
    def __init__(self,
                 f: float,
                 A: float       | None = None,
                 B: float       | None = None,
                 phiA: float    | None = None,
                 phiB: float    | None = None,
                 Theta: float   | None = None):
        
        self.f          =   float(f)
        self.A_real     =   float(A) if A is not None else None
        self.B_real     =   float(B) if B is not None else None
        self.phiA_real  =   float(phiA) if phiA is not None else None
        self.phiB_real  =   float(phiB) if phiB is not None else None
        self.Theta      =   float(Theta) if Theta is not None else None
    
        self.semieje_SH = None
        self.semieje_SV = None
        self.cuadrante  = None
        self.caso       = None
        self.rango      = None
        
        # --- Validación de parámetros ---
        valores = [self.A_real, self.B_real, self.phiA_real, self.phiB_real, self.Theta]
        completos = sum(v is not None for v in valores)

        if self.Theta is not None:
            while self.Theta < 0:
                self.Theta += 90
            while self.Theta > 90:
                self.Theta -= 90

        if  completos == 4:
            pass
        elif  completos == 5:
            pass
        else:
            raise ValueError("Debe proporcionar 4 de los siguientes valores: A, B, phiA, phiB, Theta. | 5 valores solo para graficar")

    def resolver(self):
        
        self.w = w(self.f)
        self.k = k(self.w)
        self.lambda_onda = lambda_onda(self.k)
        self.t = t(self.f)

        if self.A_real is not None:
            self.Ac = Ac(self.A_real)
        if self.B_real is not None:
            self.Cc = Cc(self.B_real)
        self.Dc = self.Dr = 0
        self.Ec = self.Er = 0

        # ------------------------
        # --- CASOS AMPLITUDES ---
        # ------------------------      

        # --- Caso 1: A Desconocido  ---

        if self.B_real is not None and self.A_real is None:
            self.A1, self.condicion_A1, self.A2, self.condicion_A2 = calcular_amplitud_A(B = self.B_real, phiA = self.phiA_real, phiB = self.phiB_real, theta = self.Theta)
        
        #
        # --- Primera amplitud A1 ---
        #   

            self.Ac = Ac(self.A1)
            self.Bc = Bc(self.A1, self.B_real, self.phiA_real, self.phiB_real)
            valor_fc = Fc(self.phiA_real, self.phiB_real)
            self.Fc = valor_fc
            self.Fr = valor_fc
            self.Theta, self.caso, self.rango = calcular_theta(self.Ac, self.Bc, self.Cc)

            self.caso = self.condicion_A1

            (
            self.Ar,
            self.Br,
            self.Cr,
            self.semieje_SH,
            self.semieje_SV,
            self.vertices_rotados,
            self.vertices_cartesianos,
            self.focox_rotado,
            self.focoy_rotado,
            self.focos_rotados,
            self.focos_cartesianos,
            self.lado_recto_coordenadas,
            self.lado_recto,
            self.caso_semieje
            ) = calculos_despues_de_casos(
                Theta = self.Theta, Ac = self.Ac, Bc = self.Bc, Cc = self.Cc, Fc = self.Fc
            )
            
            imprimir_todo(self)

            graficar_elipse_completa_dicts( A=self.A1, B=self.B_real,
                                            theta=self.Theta,
                                            SH=self.semieje_SH, SV=self.semieje_SV,
                                            v_cart_dict=self.vertices_cartesianos, 
                                            v_rot_dict=self.vertices_rotados,
                                            f_cart_dict=self.focos_cartesianos, 
                                            f_rot_dict=self.focos_rotados,
                                            LR_coords=self.lado_recto_coordenadas, 
                                            LR_longitud=self.lado_recto, w=self.w,
                                            phi_a=self.phiA_real,phi_b=self.phiB_real,tiempo=self.t,
                                            caso_figura=self.caso)
        #
        # --- Segunda amplitud A2---
        #
            
            self.Ac = Ac(self.A2)
            self.Bc = Bc(self.A2, self.B_real, self.phiA_real, self.phiB_real)
            valor_fc = Fc(self.phiA_real, self.phiB_real)
            self.Fc = valor_fc
            self.Fr = valor_fc
            self.Theta, self.caso, self.rango = calcular_theta(self.Ac, self.Bc, self.Cc)

            self.caso = self.condicion_A2

            (
                self.Ar,
                self.Br,
                self.Cr,
                self.semieje_SH,
                self.semieje_SV,
                self.vertices_rotados,
                self.vertices_cartesianos,
                self.focox_rotado,
                self.focoy_rotado,
                self.focos_rotados,
                self.focos_cartesianos,
                self.lado_recto_coordenadas,
                self.lado_recto,
                self.caso_semieje
            ) = calculos_despues_de_casos(
                Theta = self.Theta, Ac = self.Ac, Bc = self.Bc, Cc = self.Cc, Fc = self.Fc
            )

            imprimir_todo(self)

            graficar_elipse_completa_dicts( A=self.A2, B=self.B_real,
                                            theta=self.Theta,
                                            SH=self.semieje_SH, SV=self.semieje_SV,
                                            v_cart_dict=self.vertices_cartesianos, 
                                            v_rot_dict=self.vertices_rotados,
                                            f_cart_dict=self.focos_cartesianos, 
                                            f_rot_dict=self.focos_rotados,
                                            LR_coords=self.lado_recto_coordenadas, 
                                            LR_longitud=self.lado_recto, w=self.w,
                                            phi_a=self.phiA_real,phi_b=self.phiB_real,tiempo=self.t,
                                            caso_figura=self.caso)
        
        # --- Caso 2: B Desconocido  ---

        elif self.A_real is not None and self.B_real is None:
                    self.B1, self.condicion_B1, self.B2, self.condicion_B2 = calcular_amplitud_B(A = self.A_real, phiA = self.phiA_real, phiB = self.phiB_real, theta = self.Theta)
                
                #
                # --- Primera amplitud B1 ---
                #   

                    self.Bc = Bc(self.A_real, self.B1, self.phiA_real, self.phiB_real)
                    self.Cc = Cc(self.B1)
                    valor_fc = Fc(self.phiA_real, self.phiB_real)
                    self.Fc = valor_fc
                    self.Fr = valor_fc
                    self.Theta, self.caso, self.rango = calcular_theta(self.Ac, self.Bc, self.Cc)

                    self.caso = self.condicion_B1

                    (
                    self.Ar,
                    self.Br,
                    self.Cr,
                    self.semieje_SH,
                    self.semieje_SV,
                    self.vertices_rotados,
                    self.vertices_cartesianos,
                    self.focox_rotado,
                    self.focoy_rotado,
                    self.focos_rotados,
                    self.focos_cartesianos,
                    self.lado_recto_coordenadas,
                    self.lado_recto,
                    self.caso_semieje
                    ) = calculos_despues_de_casos(
                        Theta = self.Theta, Ac = self.Ac, Bc = self.Bc, Cc = self.Cc, Fc = self.Fc
                    )
                    
                    imprimir_todo(self)

                    graficar_elipse_completa_dicts( A=self.A_real, B=self.B1,
                                                    theta=self.Theta,
                                                    SH=self.semieje_SH, SV=self.semieje_SV,
                                                    v_cart_dict=self.vertices_cartesianos, 
                                                    v_rot_dict=self.vertices_rotados,
                                                    f_cart_dict=self.focos_cartesianos, 
                                                    f_rot_dict=self.focos_rotados,
                                                    LR_coords=self.lado_recto_coordenadas, 
                                                    LR_longitud=self.lado_recto, w=self.w,
                                                    phi_a=self.phiA_real,phi_b=self.phiB_real,tiempo=self.t,
                                                    caso_figura=self.caso)
                #
                # --- Segunda amplitud A2---
                #
                    
                    self.Bc = Bc(self.A_real, self.B2, self.phiA_real, self.phiB_real)
                    self.Cc = Cc(self.B2)
                    valor_fc = Fc(self.phiA_real, self.phiB_real)
                    self.Fc = valor_fc
                    self.Fr = valor_fc
                    self.Theta, self.caso, self.rango = calcular_theta(self.Ac, self.Bc, self.Cc)

                    self.caso = self.condicion_B2

                    (
                        self.Ar,
                        self.Br,
                        self.Cr,
                        self.semieje_SH,
                        self.semieje_SV,
                        self.vertices_rotados,
                        self.vertices_cartesianos,
                        self.focox_rotado,
                        self.focoy_rotado,
                        self.focos_rotados,
                        self.focos_cartesianos,
                        self.lado_recto_coordenadas,
                        self.lado_recto,
                        self.caso_semieje
                    ) = calculos_despues_de_casos(
                        Theta = self.Theta, Ac = self.Ac, Bc = self.Bc, Cc = self.Cc, Fc = self.Fc
                    )

                    imprimir_todo(self)

                    graficar_elipse_completa_dicts( A=self.A_real, B=self.B2,
                                                    theta=self.Theta,
                                                    SH=self.semieje_SH, SV=self.semieje_SV,
                                                    v_cart_dict=self.vertices_cartesianos, 
                                                    v_rot_dict=self.vertices_rotados,
                                                    f_cart_dict=self.focos_cartesianos, 
                                                    f_rot_dict=self.focos_rotados,
                                                    LR_coords=self.lado_recto_coordenadas, 
                                                    LR_longitud=self.lado_recto, w=self.w,
                                                    phi_a=self.phiA_real,phi_b=self.phiB_real,tiempo=self.t,
                                                    caso_figura=self.caso)
                

        # ---------------------
        # --- CASOS ANGULOS ---
        # ---------------------

        # --- Caso 1: Θ Desconocido  ---
            # --- Subcaso 1.1: Bc/(Ac-Cc) > 0 | 0° < θ < 45°  ---
            # --- Subcaso 1.2: Bc/(Ac-Cc) < 0 | 45° < θ < 90° ---
            # --- Subcaso 1.3: Ac=Cc | Θ = 45° ---

        elif self.phiA_real is not None and self.Theta is None:
            self.Bc = Bc(self.A_real, self.B_real, self.phiA_real, self.phiB_real)
            valor_fc = Fc(self.phiA_real, self.phiB_real)
            self.Fc = valor_fc
            self.Fr = valor_fc
            self.Theta, self.caso, self.rango = calcular_theta(self.Ac, self.Bc, self.Cc)

            self.caso = "Cálculo con Θ desconocido"

            (
            self.Ar,
            self.Br,
            self.Cr,
            self.semieje_SH,
            self.semieje_SV,
            self.vertices_rotados,
            self.vertices_cartesianos,
            self.focox_rotado,
            self.focoy_rotado,
            self.focos_rotados,
            self.focos_cartesianos,
            self.lado_recto_coordenadas,
            self.lado_recto,
            self.caso_semieje
            ) = calculos_despues_de_casos(
                Theta = self.Theta, Ac = self.Ac, Bc = self.Bc, Cc = self.Cc, Fc = self.Fc
            )
            
            imprimir_todo(self)

            graficar_elipse_completa_dicts( A=self.A_real, B=self.B_real,
                                            theta=self.Theta,
                                            SH=self.semieje_SH, SV=self.semieje_SV,
                                            v_cart_dict=self.vertices_cartesianos, 
                                            v_rot_dict=self.vertices_rotados,
                                            f_cart_dict=self.focos_cartesianos, 
                                            f_rot_dict=self.focos_rotados,
                                            LR_coords=self.lado_recto_coordenadas, 
                                            LR_longitud=self.lado_recto, w=self.w,
                                            phi_a=self.phiA_real,phi_b=self.phiB_real,tiempo=self.t,
                                            caso_figura=self.caso)
           
        # --- Caso 2: Θ Conocido, φA Desconocido ---
            # --- Subcaso 2.1: 0 < Θ < 45  ---
            # --- Subcaso 2.2: 45 < Θ < 90 ---
            # --- Subcaso 2.3: Θ = 45 ---
        
        
        elif self.Theta is not None and self.phiA_real is None:
            
            (self.phiA_pos, 
             self.phiA_neg, 
             ) = phiA_desde_theta(
                    self.Ac, 
                    self.Cc, 
                    self.Theta, 
                    self.A_real, 
                    self.B_real, 
                    self.phiB_real)
            
            # --- Calculo con φA positivo ---

            self.caso = "Cálculo con Θ conocido φA positivo"
            
            self.Bc_pos = Bc(
                self.A_real, 
                self.B_real,
                #---------------------- 
                self.phiA_pos,
                #---------------------- 
                self.phiB_real)

            valor_fc_pos = Fc(
                #--------------
                self.phiA_pos,
                #--------------
                self.phiB_real)
            self.Fc_pos = valor_fc_pos
            self.Fr_pos = valor_fc_pos
            
            (
            self.Ar_phi_pos,
            self.Br_phi_pos,
            self.Cr_phi_pos,
            self.semieje_SH_phi_pos,
            self.semieje_SV_phi_pos,
            self.vertices_rotados_phi_pos,
            self.vertices_cartesianos_phi_pos,
            self.focox_rotado_phi_pos,
            self.focoy_rotado_phi_pos,
            self.focos_rotados_phi_pos,
            self.focos_cartesianos_phi_pos,
            self.lado_recto_coordenadas_phi_pos,
            self.lado_recto_phi_pos,
            self.caso_semieje
            ) = calculos_despues_de_casos(
                Theta = self.Theta, 
                Ac = self.Ac, 
                Cc = self.Cc, 
                #---------------------- 
                Fc = self.Fc_pos, 
                Bc = self.Bc_pos
                #---------------------- 
            )
            graficar_elipse_completa_dicts( A=self.A_real, B=self.B_real,
                                            theta=self.Theta,
                                            SH=self.semieje_SH, SV=self.semieje_SV,
                                            v_cart_dict=self.vertices_cartesianos_phi_pos, 
                                            v_rot_dict=self.vertices_rotados_phi_pos,
                                            f_cart_dict=self.focos_cartesianos_phi_pos, 
                                            f_rot_dict=self.focos_rotados_phi_pos,
                                            LR_coords=self.lado_recto_coordenadas_phi_pos, 
                                            LR_longitud=self.lado_recto_phi_pos, w=self.w,
                                            phi_a=self.phiA_pos,phi_b=self.phiB_real,tiempo=self.t,
                                            caso_figura=self.caso)

            # --- Calculo con φA negativo ---

            self.caso = "Cálculo con Θ conocido φA negativo"
            
            self.Bc_neg = Bc(
                self.A_real, 
                self.B_real,
                #---------------------- 
                self.phiA_neg,
                #---------------------- 
                self.phiB_real)
            
            valor_fc_neg = Fc(
                #--------------
                self.phiA_neg,
                #--------------
                self.phiB_real)
            self.Fc_neg = valor_fc_neg
            self.Fr_neg = valor_fc_neg
            
            (
            self.Ar_phi_neg,
            self.Br_phi_neg,
            self.Cr_phi_neg,
            self.semieje_SH_phi_neg,
            self.semieje_SV_phi_neg,
            self.vertices_rotados_phi_neg,
            self.vertices_cartesianos_phi_neg,
            self.focox_rotado_phi_neg,
            self.focoy_rotado_phi_neg,
            self.focos_rotados_phi_neg,
            self.focos_cartesianos_phi_neg,
            self.lado_recto_coordenadas_phi_neg,
            self.lado_recto_phi_neg,
            self.caso_semieje
            ) = calculos_despues_de_casos(
                Theta=self.Theta,
                Ac=self.Ac,
                Cc=self.Cc,
                # ----------------------
                Fc=self.Fc_neg,
                Bc=self.Bc_neg
                # ----------------------
            )

            graficar_elipse_completa_dicts( A=self.A_real, B=self.B_real,
                                            theta=self.Theta,
                                            SH=self.semieje_SH, SV=self.semieje_SV,
                                            v_cart_dict=self.vertices_cartesianos_phi_neg, 
                                            v_rot_dict=self.vertices_rotados_phi_neg,
                                            f_cart_dict=self.focos_cartesianos_phi_neg, 
                                            f_rot_dict=self.focos_rotados_phi_neg,
                                            LR_coords=self.lado_recto_coordenadas_phi_neg, 
                                            LR_longitud=self.lado_recto_phi_neg, w=self.w,
                                            phi_a=self.phiA_neg,phi_b=self.phiB_real,tiempo=self.t,
                                            caso_figura=self.caso)

            imprimir_todo(self)

        # --- Caso 3: Conocido, φB Desconocido  ---
            # --- Subcaso 3.1: Bc/(Ac-Cc) > 0 | 0° < θ < 45°  ---
            # --- Subcaso 3.2: Bc/(Ac-Cc) < 0 | 45° < θ < 90° ---
            # --- Subcaso 3.3: Ac=Cc | Θ = 45° ---
            
        elif self.Theta is not None and self.phiB_real is None:
            
            (self.phiB_pos,
             self.phiB_neg
             ) = phiB_desde_theta(
                    self.Ac, 
                    self.Cc, 
                    self.Theta, 
                    self.A_real, 
                    self.B_real, 
                    self.phiA_real)
            
            # --- Calculo con φB positivo ---

            self.caso = "Cálculo con Θ conocido φB positivo"
            
            self.Bc_pos = Bc(
                self.A_real, 
                self.B_real,
                #---------------------- 
                self.phiB_pos,
                #---------------------- 
                self.phiA_real)

            valor_fc_pos = Fc(
                #--------------
                self.phiB_pos,
                #--------------
                self.phiA_real)
            self.Fc_pos = valor_fc_pos
            self.Fr_pos = valor_fc_pos
            
            (
            self.Ar_phi_pos,
            self.Br_phi_pos,
            self.Cr_phi_pos,
            self.semieje_SH_phi_pos,
            self.semieje_SV_phi_pos,
            self.vertices_rotados_phi_pos,
            self.vertices_cartesianos_phi_pos,
            self.focox_rotado_phi_pos,
            self.focoy_rotado_phi_pos,
            self.focos_rotados_phi_pos,
            self.focos_cartesianos_phi_pos,
            self.lado_recto_coordenadas_phi_pos,
            self.lado_recto_phi_pos,
            self.caso_semieje
            ) = calculos_despues_de_casos(
                Theta = self.Theta, 
                Ac = self.Ac, 
                Cc = self.Cc, 
                #---------------------- 
                Fc = self.Fc_pos, 
                Bc = self.Bc_pos
                #---------------------- 
            )

            graficar_elipse_completa_dicts( A=self.A_real, B=self.B_real,
                                            theta=self.Theta,
                                            SH=self.semieje_SH, SV=self.semieje_SV,
                                            v_cart_dict=self.vertices_cartesianos_phi_pos, 
                                            v_rot_dict=self.vertices_rotados_phi_pos,
                                            f_cart_dict=self.focos_cartesianos_phi_pos, 
                                            f_rot_dict=self.focos_rotados_phi_pos,
                                            LR_coords=self.lado_recto_coordenadas_phi_pos, 
                                            LR_longitud=self.lado_recto_phi_pos, w=self.w,
                                            phi_a=self.phiA_real,phi_b=self.phiB_pos,tiempo=self.t,
                                            caso_figura=self.caso)

            # --- Calculo con φB negativo ---

            self.caso = "Cálculo con Θ conocido φB negativo"
            
            self.Bc_neg = Bc(
                self.A_real, 
                self.B_real,
                #---------------------- 
                self.phiB_neg,
                #---------------------- 
                self.phiA_real)
            
            valor_fc_neg = Fc(
                #--------------
                self.phiB_neg,
                #--------------
                self.phiA_real)
            self.Fc_neg = valor_fc_neg
            self.Fr_neg = valor_fc_neg
            
            (
            self.Ar_phi_neg,
            self.Br_phi_neg,
            self.Cr_phi_neg,
            self.semieje_SH_phi_neg,
            self.semieje_SV_phi_neg,
            self.vertices_rotados_phi_neg,
            self.vertices_cartesianos_phi_neg,
            self.focox_rotado_phi_neg,
            self.focoy_rotado_phi_neg,
            self.focos_rotados_phi_neg,
            self.focos_cartesianos_phi_neg,
            self.lado_recto_coordenadas_phi_neg,
            self.lado_recto_phi_neg,
            self.caso_semieje
            ) = calculos_despues_de_casos(
                Theta=self.Theta,
                Ac=self.Ac,
                Cc=self.Cc,
                # ----------------------
                Fc=self.Fc_neg,
                Bc=self.Bc_neg
                # ----------------------
            )

            graficar_elipse_completa_dicts( A=self.A_real, B=self.B_real,
                                            theta=self.Theta,
                                            SH=self.semieje_SH, SV=self.semieje_SV,
                                            v_cart_dict=self.vertices_cartesianos_phi_neg, 
                                            v_rot_dict=self.vertices_rotados_phi_neg,
                                            f_cart_dict=self.focos_cartesianos_phi_neg, 
                                            f_rot_dict=self.focos_rotados_phi_neg,
                                            LR_coords=self.lado_recto_coordenadas_phi_neg, 
                                            LR_longitud=self.lado_recto_phi_neg, w=self.w,
                                            phi_a=self.phiA_real,phi_b=self.phiB_neg,tiempo=self.t,
                                            caso_figura=self.caso)
            imprimir_todo(self)
        
        # ----------------------------
        # --- CASO CON 5 VARIABLES ---
        # ----------------------------
        
        elif (self.A_real is not None and self.B_real is not None and self.phiA_real is not None 
             and self.phiB_real is not None and self.Theta is not None):

            self.Bc = Bc(self.A_real, self.B_real, self.phiA_real, self.phiB_real)
            valor_fc = Fc(self.phiA_real, self.phiB_real)
            self.Fc = valor_fc
            self.Fr = valor_fc
            self.Theta, self.caso, self.rango = calcular_theta(self.Ac, self.Bc, self.Cc)

            self.caso = "Cálculo con todos los valores"

            (
            self.Ar,
            self.Br,
            self.Cr,
            self.semieje_SH,
            self.semieje_SV,
            self.vertices_rotados,
            self.vertices_cartesianos,
            self.focox_rotado,
            self.focoy_rotado,
            self.focos_rotados,
            self.focos_cartesianos,
            self.lado_recto_coordenadas,
            self.lado_recto,
            self.caso_semieje
            ) = calculos_despues_de_casos(
                Theta = self.Theta, Ac = self.Ac, Bc = self.Bc, Cc = self.Cc, Fc = self.Fc
            )
            
            imprimir_todo(self)

            graficar_elipse_completa_dicts( A=self.A_real, B=self.B_real,
                                            theta=self.Theta,
                                            SH=self.semieje_SH, SV=self.semieje_SV,
                                            v_cart_dict=self.vertices_cartesianos, 
                                            v_rot_dict=self.vertices_rotados,
                                            f_cart_dict=self.focos_cartesianos, 
                                            f_rot_dict=self.focos_rotados,
                                            LR_coords=self.lado_recto_coordenadas, 
                                            LR_longitud=self.lado_recto, w=self.w,
                                            phi_a=self.phiA_real,phi_b=self.phiB_real,tiempo=self.t,
                                            caso_figura=self.caso)

        return self