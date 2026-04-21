import sys
from PyQt5 import QtWidgets, uic
from psp.ejercicio1.psp1 import RegresionLineal


CASOS = {
    1: {
        "x":  [130, 650,  99, 150, 128, 302,  95,  945, 368,  961],
        "y":  [186, 699, 132, 272, 291, 331, 199, 1890, 788, 1601],
        "xk": 386,
    },
    2: {
        "x":  [130, 650,  99, 150, 128, 302,  95,  945, 368,   961],
        "y":  [15, 69.9, 6.5, 22.4, 28.4, 65.9, 19.4, 198.7, 38.8, 138.2],
        "xk": 386,
    },
    3: {
        "x":  [163, 765, 141, 166, 137, 355, 136, 1206, 433, 1130],
        "y":  [186, 699, 132, 272, 291, 331, 199, 1890, 788, 1601],
        "xk": 386,
    },
    4: {
        "x":  [163, 765, 141, 166, 137, 355, 136, 1206, 433, 1130],
        "y":  [15, 69.9, 6.5, 22.4, 28.4, 65.9, 19.4, 198.7, 38.8, 138.2],
        "xk": 386,
    },
}


class VentanaPSP1(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/ventana_psp_1.ui", self)
        self.datos_actuales = None


        self.boton_caso1.clicked.connect(lambda: self.cargarCaso(1))
        self.boton_caso2.clicked.connect(lambda: self.cargarCaso(2))
        self.boton_caso3.clicked.connect(lambda: self.cargarCaso(3))
        self.boton_caso4.clicked.connect(lambda: self.cargarCaso(4))
        self.boton_calcular.clicked.connect(self.botonCalcularClick)


    def cargarCaso(self, num):
        self.datos_actuales = CASOS[num]
        self.lineEdit.setText(str(self.datos_actuales["xk"]))
        self.label_B0.setText("B0:")
        self.label_B1.setText("B1:")
        self.label_r.setText("r:")
        self.label_r2.setText("r2:")
        self.label_yk.setText("Yk:")
        self.label_resultados.setText("Resultados")


    def botonCalcularClick(self):
        if self.datos_actuales is None:
            QtWidgets.QMessageBox.warning(self, "Error", "Selecciona primero un caso de prueba.")
            return
        try:
            xk = float(self.lineEdit.text())
        except ValueError:
            QtWidgets.QMessageBox.warning(self, "Error", "Ingresa un valor numérico para xk.")
            return


        reg = RegresionLineal(self.datos_actuales["x"], self.datos_actuales["y"], xk)
        B0, B1, r, r2, yk = reg.calcularRegresion()


        self.label_B0.setText(f"B0:   {B0:.6f}")
        self.label_B1.setText(f"B1:   {B1:.6f}")
        self.label_r.setText(f"r:      {r:.6f}")
        self.label_r2.setText(f"r2:    {r2:.6f}")
        self.label_yk.setText(f"Yk:   {yk:.6f}")
        self.label_resultados.setText("Resultados")
