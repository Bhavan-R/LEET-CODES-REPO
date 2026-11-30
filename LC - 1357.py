class Cashier(object):

    def __init__(self, a, b, c, d):
        self.a = a
        self.b = b
        self.c = dict(zip(c, d))
        self.e = 0

    def getBill(self, f, g):
        self.e += 1
        h = 0
        for i, j in zip(f, g):
            h += self.c[i] * j
        if self.e % self.a == 0:
            return h * ((100 - self.b) / 100.0)
        return float(h)
