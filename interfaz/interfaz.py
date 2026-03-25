import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import re
from logic import *

from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QHBoxLayout, QTextEdit, QTableWidget,
    QGroupBox, QTabWidget, QHeaderView,QRadioButton, 
    QButtonGroup, QScrollArea
)
from PyQt6.QtCore import Qt


class interfaz_main(QWidget):
    def __init__(self):
        self.A_val      = None
        self.B_val      = None
        self.phiA_val   = None
        self.phiB_val   = None
        self.freq_val   = None
        self.theta_val  = None
        # --- Interfaz ---
        super().__init__()
        self.setWindowTitle('Asignación de Código - Taller Polarización')
        self.resize(1200, 820)
        self.initUI()
        
    def _validar_formula(self, campo, texto):
        """
        Valida que el texto solo use variables entre 'a' y 'k'.
        Cambia el color del borde si hay caracteres no permitidos.
        """
        if not texto.strip():
            campo.setStyleSheet("")  # vacío = borde normal
            return

        # Busca letras fuera del rango a-k
        if re.search(r"[l-zL-ZñÑ]", texto):
            campo.setStyleSheet("border: 2px solid red;")
        else:
            campo.setStyleSheet("")  # válido
            
    def _validar_direccion(self, campo, texto):
        """
        Valida que el texto sea una dirección válida:
        Solo se permiten: ax, ay, az, -ax, -ay, -az.
        Si es inválido, el borde del campo se pone rojo.
        """
        texto = texto.strip()

        if not texto:
            campo.setStyleSheet("")  # vacío = borde normal
            return

        direcciones_validas = {"ax", "ay", "az", "-ax", "-ay", "-az"}

        if texto not in direcciones_validas:
            campo.setStyleSheet("border: 2px solid red;")
        else:
            campo.setStyleSheet("")  # válido
                     
    def _validar_numero(self, campo, texto):
        if not texto.strip():
            campo.setStyleSheet("")
            return

        if re.fullmatch(r"^-?[0-9]*[.,]?[0-9]*$", texto):
            campo.setStyleSheet("")  # válido
        else:
            campo.setStyleSheet("border: 2px solid red;")
    
    def actualizar_estado(self):
        if self.radio_electrico.isChecked():
            # Solo activo los botones eléctricos
            self.btn_calcular_electrico.setEnabled(True)
            self.btn_calcular_magnetico.setEnabled(False)
        else:
            # Solo activo los botones magnéticos
            self.btn_calcular_electrico.setEnabled(False)
            self.btn_calcular_magnetico.setEnabled(True)
                
    def crear_label_con_scroll(self, texto_inicial="Resultados aparecerán aquí."):
        # Widget contenedor
        contenedor = QWidget()
        layout = QVBoxLayout(contenedor)

        # QLabel para mostrar el texto
        label_resultado = QLabel(texto_inicial)
        label_resultado.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label_resultado.setWordWrap(True)  # permite que el texto se divida en líneas automáticamente

        # ScrollArea que contendrá el QLabel
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setWidget(label_resultado)

        layout.addWidget(scroll_area)
        contenedor.setLayout(layout)

        # Retornar ambos, para poder actualizar después
        return contenedor, label_resultado
    
    #------------- Interfaz -------------

    def initUI(self):
        # -------------------
        # --- Layout raíz ---
        # -------------------
        main_layout = QVBoxLayout()
        self.tabs = QTabWidget()
        self.tab_elipse = QWidget()
        self.tab_campo = QWidget()
        self.tab_tiempos = QWidget()
        self.tabs.addTab(self.tab_elipse, "Polarización")
        self.tabs.addTab(self.tab_campo, "Campos")
        self.tabs.addTab(self.tab_tiempos, "Tiempos")
        main_layout.addWidget(self.tabs)

        # ==============================
        # === 1. PÁGINA: POLARIZACIÓN ===
        # ==============================
        pol_layout = QVBoxLayout()

        # --- Código del estudiante ---
        code_layout = QHBoxLayout()
        lbl_codigo = QLabel('Ingrese el código:')
        self.codigo_estudiante = QLineEdit('20242373033')
        self.codigo_estudiante.setFixedWidth(260)
        self.codigo_estudiante.setFixedHeight(30)

        self.boton_calcular_datos = QPushButton('Calcular datos')
        self.boton_calcular_datos.setFixedWidth(220)
        self.boton_calcular_datos.setFixedHeight(30)
        self.boton_calcular_datos.clicked.connect(lambda: boton_calcular_datos(self))

        self.boton_exportar = QPushButton('Exportar procedimiento a TXT')
        self.boton_exportar.setFixedWidth(220)
        self.boton_exportar.setFixedHeight(30)
        self.boton_exportar.clicked.connect(lambda: boton_exportar_procedimiento(self, self.procedure_text))

        code_layout.addWidget(lbl_codigo)
        code_layout.addWidget(self.codigo_estudiante)
        code_layout.addWidget(self.boton_calcular_datos)
        code_layout.addWidget(self.boton_exportar)
        code_layout.addStretch(1)
        pol_layout.addLayout(code_layout)

        # --- Tabla de datos ---
        self.table = QTableWidget(2, 11)
        self.table.setFixedHeight(120)
        self.table.setHorizontalHeaderLabels([str(i) for i in range(1, 12)])
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.verticalHeader().setDefaultSectionSize(40)
        self.table.setVerticalHeaderLabels(['1', '2'])
        pol_layout.addWidget(self.table)

        # --- Entradas de fórmulas ---
        formulas_group = QGroupBox('Fórmulas (a b c d e f g h i j k) | Prioridad a la fórmula')
        p1_layout = QVBoxLayout()
        self.inputs_formulas = {}
        self.inputs_valores = {}

        campos = [
            ("A",     "Fórmula A:",        "4.ef"),
            ("B",     "Fórmula B:",        "4.ca"),
            ("phiA",  "Fórmula φA (°):",   ""),
            ("phiB",  "Fórmula φB (°):",   "ac.ea"),
            ("theta", "Fórmula θ (°):",    "2*ac.ea"),
            ("freq",  "Frecuencia (Hz):", "ec.a*10^6"),
        ]

        for nombre, etiqueta, valor_inicial in campos:
            hbox = QHBoxLayout()
            lbl = QLabel(etiqueta)
            lbl.setFixedWidth(170)
            lbl.setWordWrap(True)
            hbox.addWidget(lbl)

            formula_input = QLineEdit(valor_inicial)
            formula_input.setFixedWidth(200)
            formula_input.setFixedHeight(30)
            hbox.addWidget(formula_input)

            valor_input = QLineEdit()
            valor_input.setFixedWidth(100)
            valor_input.setFixedHeight(30)
            valor_input.setPlaceholderText("Número")
            valor_input.setAlignment(Qt.AlignmentFlag.AlignRight)
            hbox.addWidget(valor_input)

            self.inputs_formulas[nombre] = formula_input
            self.inputs_valores[nombre] = valor_input

            formula_input.textChanged.connect(
                lambda texto, campo=formula_input: self._validar_formula(campo, texto)
            )
            valor_input.textChanged.connect(
                lambda texto, campo=valor_input: self._validar_numero(campo, texto)
            )
            p1_layout.addLayout(hbox)

        formulas_group.setLayout(p1_layout)

        # -------------- 
        # --- Labels --- 
        # -------------- 
        
        results_group = QGroupBox('Resultados principales')
        p2_layout = QVBoxLayout()

        self.label_A_real = QLabel('A = --- V/m') 
        self.label_A1 = QLabel('A₁ = --- V/m') 
        self.label_A2 = QLabel('A₂ = --- V/m') 
        self.label_B_real = QLabel('B = --- V/m') 
        self.label_B1 = QLabel('B₁ = --- V/m') 
        self.label_B2 = QLabel('B₂ = --- V/m') 
        self.label_phiA_real = QLabel('φA = --- °') 
        self.label_phiA_pos = QLabel('φA⁺ = --- °') 
        self.label_phiA_neg = QLabel('φA⁻ = --- °') 
        self.label_phiB_real = QLabel('φB = --- °') 
        self.label_phiB_pos = QLabel('φB⁺ = --- °') 
        self.label_phiB_neg = QLabel('φB⁻ = --- °') 
        self.label_Theta = QLabel('θ = --- °') 
        
        for lbl in ( self.label_A_real, self.label_A1, self.label_A2, self.label_B_real, 
                    self.label_B1, self.label_B2, self.label_phiA_real, self.label_phiA_pos,
                    self.label_phiA_neg, self.label_phiB_real, self.label_phiB_pos, 
                    self.label_phiB_neg, self.label_Theta ): 
            lbl.setFixedHeight(28) 
            p2_layout.addWidget(lbl) 
            
        p2_layout.addStretch(1) 
        results_group.setLayout(p2_layout)

        # --- Procedimiento ---
        procedure_group = QGroupBox('Procedimiento paso a paso')
        procedure_layout = QVBoxLayout()
        self.procedure_text = QTextEdit()
        self.procedure_text.setReadOnly(True)
        self.procedure_text.setMinimumHeight(250)
        procedure_layout.addWidget(self.procedure_text)
        procedure_group.setLayout(procedure_layout)

        # --- Resultados derivados ---
        derived_group = QGroupBox('Resultados derivados')
        d_layout = QVBoxLayout()
        self.label_f = QLabel('f = --- Hz')
        self.label_w = QLabel('ω = --- rad/s')
        self.label_lambda_onda = QLabel('λ = --- m')
        self.label_k = QLabel('k = --- 1/m')
        self.label_t = QLabel('T = --- s')

        for lbl in (self.label_f, self.label_w, self.label_lambda_onda, self.label_k, self.label_t):
            lbl.setFixedHeight(26)
            d_layout.addWidget(lbl)
        derived_group.setLayout(d_layout)

        # --- Organización visual ---
        left_layout = QVBoxLayout()
        left_layout.addWidget(formulas_group)
        left_layout.addWidget(derived_group)

        bottom_layout = QHBoxLayout()
        bottom_layout.addLayout(left_layout)
        bottom_layout.addWidget(results_group)
        bottom_layout.addWidget(procedure_group)
        pol_layout.addLayout(bottom_layout)

        self.tab_elipse.setLayout(pol_layout)

        # =========================
        # === 2. PÁGINA: CAMPOS ===
        # =========================
        campo_layout = QVBoxLayout()

        # --- Entradas de campo ---
        entrada_layout = QHBoxLayout()

        self.input_direccionA = QLineEdit('ax'); self.input_direccionA.setPlaceholderText("ax")
        self.input_direccionB = QLineEdit('ay'); self.input_direccionB.setPlaceholderText("ay")

        # Conexiones de validación en tiempo real
        self.input_direccionA.textChanged.connect(lambda texto, campo=self.input_direccionA: self._validar_direccion(campo, texto))
        self.input_direccionB.textChanged.connect(lambda texto, campo=self.input_direccionB: self._validar_direccion(campo, texto))

        # Añadir al layout
        for widget in [self.input_direccionA, self.input_direccionB]:
            entrada_layout.addWidget(widget)

        campo_layout.addLayout(entrada_layout)
        
        if not hasattr(self, "inputs_valores"): 
            self.inputs_valores = {}

        self.inputs_valores.update({
            "direccionA": self.input_direccionA,
            "direccionB": self.input_direccionB
        })

        # --- Botones principales ---
        botones_layout = QHBoxLayout()
        self.btn_calcular_electrico  = QPushButton("Calcular Campo Eléctrico")
        self.btn_calcular_magnetico  = QPushButton("Calcular Campo Magnético")
        
        self.btn_calcular_electrico.clicked.connect(lambda: boton_calcular_campo_electrico(self))
        self.btn_calcular_magnetico.clicked.connect(lambda: boton_calcular_campo_magnetico(self))

        botones_layout.addWidget(self.btn_calcular_electrico)
        botones_layout.addWidget(self.btn_calcular_magnetico)
        campo_layout.addLayout(botones_layout)

        # --- Resultado ---
        # En tu clase principal o donde tengas campo_layout
        self.widget_resultado, self.label_resultado = self.crear_label_con_scroll()
        campo_layout.addWidget(self.widget_resultado)


        self.tab_campo.setLayout(campo_layout)
        
        # ==========================
        # === 3. PÁGINA: TIEMPOS ===
        # ==========================        
        tiempos_layout = QVBoxLayout()
        # --- Botones principales ---
        botones_layout = QHBoxLayout()
        self.btn_calcular_tiempos = QPushButton("Calcular Tiempos")

        self.btn_calcular_tiempos.clicked.connect(lambda: boton_calcular_tiempos(self))

        botones_layout.addWidget(self.btn_calcular_tiempos)
        tiempos_layout.addLayout(botones_layout)

        # --- Resultado con scroll ---
        self.widget_tiempos, self.label_resultado_tiempos = self.crear_label_con_scroll()
        tiempos_layout.addWidget(self.widget_tiempos)

        self.tab_tiempos.setLayout(tiempos_layout)

        self.setLayout(main_layout)

    
if __name__ == '__main__':
    app = QApplication(sys.argv)
    win = interfaz_main()
    win.show()
    sys.exit(app.exec())