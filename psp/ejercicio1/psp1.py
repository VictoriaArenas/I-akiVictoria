class RegresionLineal:
    def __init__(self, listax, listay, xk):
        self.listax = listax
        self.listay = listay
        self.xk = xk
        self.n = len(listax)
        self.B0 = None
        self.B1 = None
        self.r = None
        self.r2 = None
        self.yk = None


    def __str__(self):
        return (
            f"B0  = {self.B0}\n"
            f"B1  = {self.B1}\n"
            f"r   = {self.r}\n"
            f"r²  = {self.r2}\n"
            f"Yk  = {self.yk}"
        )


    def calcularSumatorias(self):
        sumaxy = sum(self.listax[i] * self.listay[i] for i in range(self.n))
        sumax  = sum(self.listax)
        sumay  = sum(self.listay)
        sumax2 = sum(x ** 2 for x in self.listax)
        sumay2 = sum(y ** 2 for y in self.listay)
        return sumaxy, sumax, sumay, sumax2, sumay2


    def calcularPromedios(self, sumax, sumay):
        xavg = sumax / self.n
        yavg = sumay / self.n
        return xavg, yavg


    def calcularRegresion(self):
        sumaxy, sumax, sumay, sumax2, sumay2 = self.calcularSumatorias()
        xavg, yavg = self.calcularPromedios(sumax, sumay)


        num_B1 = sumaxy - self.n * xavg * yavg
        den_B1 = sumax2 - self.n * (xavg ** 2)
        self.B1 = num_B1 / den_B1


        self.B0 = yavg - self.B1 * xavg


        num_r = sumaxy - self.n * xavg * yavg
        den_r = ((sumax2 - self.n * xavg ** 2) * (sumay2 - self.n * yavg ** 2)) ** 0.5
        self.r = num_r / den_r


        self.r2 = self.r ** 2


        self.yk = self.B0 + self.B1 * self.xk


        return self.B0, self.B1, self.r, self.r2, self.yk
