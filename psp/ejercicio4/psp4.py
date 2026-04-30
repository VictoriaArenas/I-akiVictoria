
import math
from psp.ejercicio1.psp1 import RegresionLineal
from psp.ejercicio2.psp2 import IntegracionSimpson
from psp.ejercicio3.psp3 import IntegracionInversa

class CalculoRango:
    def __init__(self, listax, listay, xk):
        self.listax = listax
        self.listay = listay
        self.xk = xk
        self.n = len(listax)
        self.dof = self.n - 2
        self.r = None
        self.r2 = None
        self.tailArea = None
        self.B0 = None
        self.B1 = None
        self.yk = None
        self.t_val = None
        self.sigma = None
        self.rango = None
        self.UPI = None
        self.LPI = None

    def calcular(self):
        reg = RegresionLineal(self.listax, self.listay, self.xk)
        self.B0, self.B1, self.r, self.r2, self.yk = reg.calcularRegresion()

        x_sig = (abs(self.r) * math.sqrt(self.n - 2)) / math.sqrt(1 - self.r2)

        integ = IntegracionSimpson(x=x_sig, dof=self.dof)
        integ.calcularIntegral()
        p = integ.p

        self.tailArea = 1 - 2 * p

        inv = IntegracionInversa(p=0.35, dof=self.dof)
        inv.calcularX()
        self.t_val = inv.x

        xavg = sum(self.listax) / self.n
        suma_sigma = sum((self.listay[i] - self.B0 - self.B1 * self.listax[i]) ** 2 for i in range(self.n))
        self.sigma = math.sqrt(suma_sigma / (self.n - 2))

        suma_x2 = sum((xi - xavg) ** 2 for xi in self.listax)
        raiz = math.sqrt(1 + 1/self.n + (self.xk - xavg) ** 2 / suma_x2)
        self.rango = self.t_val * self.sigma * raiz

        self.UPI = self.yk + self.rango
        self.LPI = self.yk - self.rango

        return self.r, self.r2, self.tailArea, self.B0, self.B1, self.yk, self.rango, self.UPI, self.LPI
