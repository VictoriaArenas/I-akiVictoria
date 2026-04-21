import sys
import math
import numpy as np
from PyQt5 import QtWidgets, uic
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from psp.ejercicio2.psp2 import IntegracionSimpson

class VentanaPSP2(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/ventana_psp_2.ui", self)
        self.figura = Figure(figsize=(4, 3))
        self.canvas = FigureCanvas(self.figura)
        layout = QtWidgets.QVBoxLayout(self.widget_grafica)
        layout.addWidget(self.canvas)
        self.boton_calcular.clicked.connect(self.botonCalcularClick)
        
        


    def botonCalcularClick(self):
        try:
            x       = float(self.lineEdit_x.text())
            dof     = int(self.lineEdit_dof.text())
            num_seg = int(self.lineEdit_numseg.text())
            E       = float(self.lineEdit_E.text())
        except ValueError:
            QtWidgets.QMessageBox.warning(self, "Error")
            return


        integ = IntegracionSimpson(x=x, dof=dof, num_seg=num_seg, E=E)
        integ.calcularIntegral()


        self.label_p.setText(f"p =   {integ.p:.10f}")
        self.label_segs.setText(f"Segmentos =   {integ.num_seg}")

        x_vals = np.linspace(-4, 4, 400)
        y_vals = [math.gamma((dof+1)/2) / (math.gamma(dof/2) * math.sqrt(dof*math.pi)) * (1 + xi**2/dof)**(-(dof+1)/2) for xi in x_vals]

        self.figura.clear()
        ax = self.figura.add_subplot(111)
        ax.plot(x_vals, y_vals)
        self.canvas.draw()