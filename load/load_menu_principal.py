
from PyQt5 import QtWidgets, uic


class VentanaMenu(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/ventana_menu.ui", self)
        self.show()


        self.boton_psp1.triggered.connect(self.abrirPSP1)
        self.boton_psp2.triggered.connect(self.abrirPSP2)
        self.boton_psp3.triggered.connect(self.abrirPSP3)
        self.boton_psp4.triggered.connect(self.abrirPSP4)
        self.boton_salir.triggered.connect(self.cerrar)
        


    def abrirPSP1(self):
        from load.load_ventana_psp1 import VentanaPSP1
        self.ventana1 = VentanaPSP1()
        self.ventana1.exec_()


    def abrirPSP2(self):
        from load.load_ventana_psp2 import VentanaPSP2
        self.ventana2 = VentanaPSP2()
        self.ventana2.exec_()
    
    def abrirPSP3(self):
        from load.load_ventana_psp3 import VentanaPSP3
        self.ventana3 = VentanaPSP3()
        self.ventana3.exec_()
        
    def abrirPSP4(self):
        from load.load_ventana_psp4 import VentanaPSP4
        self.ventana4 = VentanaPSP4()
        self.ventana4.exec_()



    def cerrar(self):
        QtWidgets.QApplication.instance().quit()
        
    

   
