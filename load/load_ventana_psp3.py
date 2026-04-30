import math
import numpy as np
from PyQt5 import QtWidgets, uic
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

from psp.ejercicio3.psp3 import IntegracionInversa

CASOS = {
    1: {"p": 0.20,  "dof": 6},
    2: {"p": 0.45,  "dof": 15},
    3: {"p": 0.495, "dof": 4},
}

class VentanaPSP3(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/ventana_psp_3.ui", self)

        self.figura = Figure(figsize=(4, 3))
        self.canvas = FigureCanvas(self.figura)
        layout = QtWidgets.QVBoxLayout(self.widget_grafica)
        layout.addWidget(self.canvas)

        self.boton_caso1.clicked.connect(lambda: self.cargarCaso(1))
        self.boton_caso2.clicked.connect(lambda: self.cargarCaso(2))
        self.boton_caso3.clicked.connect(lambda: self.cargarCaso(3))
        self.boton_calcular.clicked.connect(self.botonCalcularClick)

    def cargarCaso(self, num):
        caso = CASOS[num]
        self.lineEdit_p.setText(str(caso["p"]))
        self.lineEdit_dof.setText(str(caso["dof"]))
        self.label_x.setText("x:")

    def botonCalcularClick(self):
        try:
            p   = float(self.lineEdit_p.text())
            dof = int(self.lineEdit_dof.text())
        except ValueError:
            QtWidgets.QMessageBox.warning(self, "Error", "Verifica que los campos sean numéricos.")
            return

        inv = IntegracionInversa(p=p, dof=dof)
        inv.calcularX()

        self.label_x.setText(f"x =   {inv.x:.5f}")

        x_vals = np.linspace(-4, 4, 400)
        y_vals = [math.gamma((dof+1)/2) / (math.gamma(dof/2) * math.sqrt(dof*math.pi)) * (1 + xi**2/dof)**(-(dof+1)/2) for xi in x_vals]

        self.figura.clear()
        ax = self.figura.add_subplot(111)
        ax.plot(x_vals, y_vals)
        ax.set_title("t-Student")
        self.canvas.draw()