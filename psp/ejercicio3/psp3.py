import math

class IntegracionInversa:
    def __init__(self, p, dof, tol=0.00001):
        self.p = p
        self.dof = dof
        self.tol = tol
        self.x = None

    def funcionT(self, xi):
    
        gn = math.gamma((self.dof + 1) / 2)
        gd = math.gamma(self.dof / 2)
        parte1 = gn / (math.sqrt(self.dof * math.pi) * gd)
        parte2 = (1 + (xi ** 2) / self.dof) ** (-(self.dof + 1) / 2)
        return parte1 * parte2

    def simpson(self, x_upper, num_seg=100): 
        if x_upper == 0:
            return 0
        if x_upper < 0: 
            return -self.simpson(-x_upper, num_seg)
            
        w = x_upper / num_seg
        suma = self.funcionT(0)
        
        for i in range(1, num_seg):
            xi = i * w
            coef = 2 if i % 2 == 0 else 4
            suma += coef * self.funcionT(xi)
            
        suma += self.funcionT(x_upper)
        return (w / 3) * suma

    def calcularX(self):
        x = 1.0
        d = 0.5
        
   
        p_actual = self.simpson(x)
        error = self.p - p_actual
        ultimo_signo = 1 if error > 0 else -1
        
        while True:
            p_actual = self.simpson(x)
            error = self.p - p_actual
            
            if abs(error) < self.tol:
                break
            
            signo_actual = 1 if error > 0 else -1
            
         
            if signo_actual != ultimo_signo:
                d = d / 2
                ultimo_signo = signo_actual
            
          
            if error > 0:
                x += d
            else:
                x -= d
                
        self.x = x
        return self.x