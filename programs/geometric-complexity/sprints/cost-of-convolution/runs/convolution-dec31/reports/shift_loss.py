"""Two negative coordinate prices on the fixed square control only."""
from fractions import Fraction as F
from itertools import product

cases = tight = 0
for U in (1, 2, 17, 1024, 65536):
    eta, M, L = F(1,U), 8*U, 2
    def start(i, j, f):
        return M*(j*int(i == f)-j)+M//2*j*j
    def value(i, j, f, t):
        return start(i,j,f)+t*(int(i == f)+j-1)
    for f,g in product(range(2),repeat=2):
        h = -sum(min(start(i,j,f) for j in range(4)) for i in range(2))
        h1 = -L-sum(min(value(i,j,f,t) for j in range(4)
                        for t in (0,U)) for i in range(2))
        assert h1 == h-L
        for x in product((0,1),repeat=2):
            z = sum(start(i,int(i != g),f) for i in range(2))
            p = L + sum(value(i,int(i != g),f,U*x[i]) for i in range(2))
            assert eta*(h1+p) == eta*(h+z)+x[f]-x[g]
            assert (h1+p > 0) if f != g else (h1+p == 0)
            tight += int(x[g] == 0)
            cases += 1
print('cells',cases,'tight at column label',tight)
