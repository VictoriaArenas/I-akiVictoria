from PyQt5 import QtWidgets, uic
from psp.ejercicio4.psp4 import CalculoRango

CASOS = {
    1: {
        "x":  [130, 650,  99, 150, 128, 302,  95,  945, 368,  961],
        "y":  [186, 699, 132, 272, 291, 331, 199, 1890, 788, 1601],
        "xk": 386,
    },
    2: {
        "x":  [130, 650,  99, 150, 128, 302,  95,  945, 368,  961],
        "y":  [15, 69.9, 6.5, 22.4, 28.4, 65.9, 19.4, 198.7, 38.8, 138.2],
        "xk": 386,
    },
}

class VentanaPSP4(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/ventana_psp_4.ui", self)
        self.datos_actuales = None

        self.boton_caso1.clicked.connect(lambda: self.cargarCaso(1))
        self.boton_caso2.clicked.connect(lambda: self.cargarCaso(2))
        self.boton_calcular.clicked.connect(self.botonCalcularClick)

    def cargarCaso(self, num):
        self.datos_actuales = CASOS[num]
        self.lineEdit_xk.setText(str(self.datos_actuales["xk"]))
        self.label_r.setText("r:")
        self.label_r2.setText("r²:")
        self.label_tailarea.setText("tail area:")
        self.label_B0.setText("B0:")
        self.label_B1.setText("B1:")
        self.label_yk.setText("yk:")
        self.label_rango.setText("Range:")
        self.label_UPI.setText("UPI:")
        self.label_LPI.setText("LPI:")

    def botonCalcularClick(self):
        if self.datos_actuales is None:
            QtWidgets.QMessageBox.warning(self, "Error", "Selecciona primero un caso de prueba.")
            return
        try:
            xk = float(self.lineEdit_xk.text())
        except ValueError:
            QtWidgets.QMessageBox.warning(self, "Error", "Ingresa un valor numérico para xk.")
            return

        calc = CalculoRango(self.datos_actuales["x"], self.datos_actuales["y"], xk)
        r, r2, tailArea, B0, B1, yk, rango, UPI, LPI = calc.calcular()

        self.label_r.setText(f"r:          {r:.9f}")
        self.label_r2.setText(f"r²:         {r2:.9f}")
        self.label_tailarea.setText(f"tail area:  {tailArea:.5E}")
        self.label_B0.setText(f"B0:         {B0:.9f}")
        self.label_B1.setText(f"B1:         {B1:.9f}")
        self.label_yk.setText(f"yk:         {yk:.7f}")
        self.label_rango.setText(f"Range:      {rango:.7f}")
        self.label_UPI.setText(f"UPI (70%):  {UPI:.7f}")
        self.label_LPI.setText(f"LPI (70%):  {LPI:.7f}")
