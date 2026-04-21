import math


class IntegracionSimpson:
    def __init__(self, x, dof, num_seg=10, E=1e-5):
        self.x = x
        self.dof = dof
        self.num_seg = num_seg
        self.E = E
        self.p = None


    def __str__(self):
        return f"p = {self.p}"


    def _funcionT(self, xi):
        gamma_num = math.gamma((self.dof + 1) / 2)
        gamma_den = math.gamma(self.dof / 2)
        parte1 = gamma_num / (math.sqrt(self.dof * math.pi) * gamma_den)
        parte2 = (1 + (xi ** 2) / self.dof) ** (-(self.dof + 1) / 2)
        return parte1 * parte2


    def _simpsonPaso(self, num_seg):
        w = self.x / num_seg
        suma = self._funcionT(0)
        for i in range(1, num_seg):
            xi = i * w
            coef = 2 if i % 2 == 0 else 4
            suma += coef * self._funcionT(xi)
        suma += self._funcionT(self.x)
        return (w / 3) * suma


    def calcularIntegral(self):
        if self.num_seg % 2 != 0:
            self.num_seg += 1


        integral_anterior = self._simpsonPaso(self.num_seg)
        self.num_seg *= 2
        integral_nueva = self._simpsonPaso(self.num_seg)


        while abs(integral_nueva - integral_anterior) >= self.E:
            integral_anterior = integral_nueva
            self.num_seg *= 2
            integral_nueva = self._simpsonPaso(self.num_seg)


        self.p = integral_nueva
        return self.p

