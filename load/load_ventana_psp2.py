import sys
from PyQt5 import QtWidgets, uic
from psp.ejercicio2.psp2 import IntegracionSimpson


class VentanaPSP2(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/ventana_psp_2.ui", self)
        self.boton_calcular.clicked.connect(self.botonCalcularClick)


    def botonCalcularClick(self):
        try:
            x       = float(self.lineEdit_x.text())
            dof     = int(self.lineEdit_dof.text())
            num_seg = int(self.lineEdit_numseg.text())
            E       = float(self.lineEdit_E.text())
        except ValueError:
            QtWidgets.QMessageBox.warning(self, "Error", "Verifica que todos los campos sean numéricos.")
            return


        integ = IntegracionSimpson(x=x, dof=dof, num_seg=num_seg, E=E)
        integ.calcularIntegral()


        self.label_p.setText(f"p =   {integ.p:.10f}")
        self.label_segs.setText(f"Segmentos =   {integ.num_seg}")
