import numpy as np

def element(a):
    return cachedElements

def elementToPoly(a):
    a = element(a)
    pa = elementsAsPoly()[a]
    poly_a = np.pad(pa, (0, self.m() - pa.size), 'constant', constant_values = 0)
    return pa.astype(int)

def addElements(a, b):
    pa = elementToPoly(a)
    pb = elementToPoly(b)
    psum = (pa + pb) % 2
    return int(elementFromPoly(psum))

def addPoly(a, b, da, db):
    if type(a) is int: a = np.array([a])
    if type(b) is int: a = np.array([b])
    sum_deg = max(da, db)
    summ = np.zeros(sum_deg + 1)
    for i in range(0, summ.size):
        if i > a.size - 1:
            summ[i] = b[i]
        elif i > b.size - 1:
            summ[i] = a[i]
        else:
            summ[i] = addElements(a[i], b[i])
    return summ.astype(int)

def primitive(p, d):
    if not irreducible(p):
        return False
    else:
        for n in range(1, 2**d-1):
            zeros = np.zeros(n+1)
            zeros[n] = 1
            zeros2 = np.zeros(1)
            zeros2[0] = 1
            p2 = addPoly(zeros2.astype[int], zeros.astype(int))
            if isFactor(p2, p):
                return False
    return True