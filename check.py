"""Exact checks for the upper bound. Python 3, standard library only."""
from fractions import Fraction as F
from math import sin, cos, pi, sqrt

def multiply(x, y):
    out = [F(0)] * (len(x) + len(y) - 1)
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            out[i+j] += a*b
    return out

def parameters(r):
    # Floating point selects a candidate only. All acceptance tests are exact.
    low, high = pi/(2*r), pi/(r+1)
    for _ in range(52):
        x = (low+high)/2
        c = sin((r-1)*x)/sin((r+1)*x)
        b = 2*sqrt(c)*cos(x)
        u = b/(1+c)
        t = sqrt(c)**(r-1)*sin(r*x)/sin(x)
        if 2+2*t*(c-u)+2*t*(1+c)*(1-u) < 3:
            low = x
        else:
            high = x
    return F(str(b)), F(str(c))

def check(r):
    b, c = parameters(r)
    q = [F(1), -b, c]
    wing = [F(1), b]
    while len(wing) < r:
        wing.append(b*wing[-1] - c*wing[-2])
    mid = F(3,2)/sum(q) - sum(wing)
    xi = F(1,10**7)
    def make(sign):
        s = wing + [mid+sign*xi, mid-sign*xi] + wing[::-1]
        f = [x/2 for x in multiply(q,s)]
        assert f[0] == F(1,2) and sum(f[1:]) == 1
        assert all(x == 0 for x in f[1:r])
        assert all(x > 0 for x in f[r:]) and len(f[r:]) == r+4
        return f
    f,g = make(1),make(-1)
    assert f != g and f != g[::-1]
    assert multiply(f,f[::-1]) == multiply(g,g[::-1])
    print(f'r={r}, samples={r+4}, signed lags={2*len(f)-1}, exact checks passed')

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    for r in (5,8,13,21,34,55):
        check(r)
