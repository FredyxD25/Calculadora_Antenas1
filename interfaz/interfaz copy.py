import sys, os, re
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from logic import *
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QHBoxLayout, QTextEdit, QTableWidget,
    QTableWidgetItem, QGroupBox, QMessageBox, QTabWidget, QHeaderView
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

        super().__init__()
        self.setWindowTitle('Asignación de Código - Taller Polarización')
        self.resize(1200, 820)
        self.initUI()
        
    def _validar_formula(self, campo, texto):
        """Valida que el texto solo use variables entre 'a' y 'k'."""
        if not texto.strip():
            campo.setStyleSheet("")
            return

        if re.search(r"[l-zL-ZñÑ]", texto):
            campo.setStyleSheet("border: 2px solid red;")
        else:
            campo.setStyleSheet("")
            
    def _validar_numero(self, campo, texto):
        """Valida que el texto contenga solo números, coma, punto o signo negativo."""
        if not texto.strip():
            campo.setStyleSheet("")
            return

        if re.fullmatch(r"^-?[0-9]*[.,]?[0-9]*$", texto):
            campo.setStyleSheet("")
        else:
            campo.setStyleSheet("border: 2px solid red;")
            
    #------------- Interfaz -------------
    def initUI(self):
        main_layout = QVBoxLayout()

        # Solo una pestaña: Polarización
        self.tabs = QTabWidget()
        self.tab_polar = QWidget()
        self.tabs.addTab(self.tab_polar, "Polarización")
        
        # ------------------------
        # --- Página Principal ---
        # ------------------------
        pol_layout = QVBoxLayout()

        # --- Código de estudiante ---
        code_layout = QHBoxLayout()
        self.codigo_estudiante = QLineEdit('20242373033')
        self.codigo_estudiante.setFixedWidth(260)
        self.codigo_estudiante.setFixedHeight(30)

        self.boton_calcular_datos = QPushButton('Calcular datos')
        self.boton_calcular_datos.setFixedWidth(220)
        self.boton_calcular_datos.setFixedHeight(30)
        self.boton_calcular_datos.clicked.connect(lambda: accion_boton_calcular_datos(self))
        
        # --- Botón para exportar procedimiento ---
        self.boton_exportar = QPushButton('Exportar procedimiento a TXT')
        self.boton_exportar.setFixedWidth(220)
        self.boton_exportar.setFixedHeight(30)
        self.boton_exportar.clicked.connect(lambda: boton_exportar_procedimiento(self.procedure_text))

        code_layout.addWidget(QLabel('Ingrese el código:'))
        code_layout.addWidget(self.codigo_estudiante)
        code_layout.addWidget(self.boton_calcular_datos)
        code_layout.addWidget(self.boton_exportar)
        code_layout.addStretch(1)
        pol_layout.addLayout(code_layout)

        # --- Tabla ---
        self.table = QTableWidget(2, 11)
        self.table.setFixedHeight(120)
        self.table.setHorizontalHeaderLabels([str(i) for i in range(1, 12)])
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.verticalHeader().setDefaultSectionSize(40)
        self.table.setVerticalHeaderLabels(['1', '2'])
        pol_layout.addWidget(self.table)
        bottom_layout = QHBoxLayout()
        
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
            ("freq",  "Frecuencia (MHz):", "ec.a*10^6"),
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

        # --- Resultados principales ---
        results_group = QGroupBox('Resultados principales')
        p2_layout = QVBoxLayout()
        
        self.label_A_real = QLabel('A = --- V/m')
        self.label_B_real = QLabel('B = --- V/m')
        self.label_phiA_real = QLabel('φA = --- °')
        self.label_phiB_real = QLabel('φB = --- °')
        self.label_Theta = QLabel('θ = --- °')

        for lbl in (self.label_A_real, self.label_B_real, self.label_phiA_real, self.label_phiB_real, self.label_Theta):
            lbl.setFixedHeight(28)
            p2_layout.addWidget(lbl)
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

        # --- Estructura general ---
        left_layout = QVBoxLayout()
        left_layout.addWidget(formulas_group)
        left_layout.addWidget(derived_group)

        bottom_layout.addLayout(left_layout)
        bottom_layout.addWidget(results_group)
        bottom_layout.addWidget(procedure_group)
        pol_layout.addLayout(bottom_layout)

        self.tab_polar.setLayout(pol_layout)
        main_layout.addWidget(self.tabs)
        self.setLayout(main_layout)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    win = interfaz_main()
    win.show()
    sys.exit(app.exec())
