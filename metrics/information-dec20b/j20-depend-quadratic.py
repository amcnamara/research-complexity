"""Finite exact tests for the two phase bounds, corrections and tilt removal."""
from itertools import product
from math import prod
from fractions import Fraction as F
from collections import Counter
from random import Random

rng = Random(44241)
roots = [1, 1j, -1, -1j]


def phase(a):
    return roots[a % 4]


def aux(a):
    return F(3+int(phase(a).real),4)


def control():
    h = 3
    signs = [-1, 0, 0, 1]
    support = Counter(product(signs,repeat=2*h))
    den = sum(support.values())
    second = Counter(a-b for a,b in product(signs,repeat=2))
    assert second[1] + second[-1] == 8
    # A dense tensor with its diagonal removed.
    A = {t:rng.randint(-5,5) if len(set(t))>1 else 0 for t in product(range(2),repeat=h+1)}
    def err(y,i):
        return sum(c*y[a]*y[2+b]*y[4+j] for (a,b,j,k),c in A.items() if i==k)
    def diag(y,i):
        return (1+2*i)*y[i]*y[2+i]*y[4+i]
    assert sum(p*sum(err(y,i)**2 for i in range(2)) for y,p in support.items()) * 2**h == den*sum(a*a for a in A.values())
    masks = 0
    for coord in range(2*h+1):
        for delta in ([0] if coord==2*h else [-2,-1,1,2]):
            s = [int(j==coord)*delta for j in range(2*h)]
            def field(y,i):
                return diag(y,i)+err([x+t for x,t in zip(y,s)],i)-err(y,i)
            lhs = sum(p*aux(field(y,0))*aux(field(y,1)) for y,p in support.items())/den
            rhs = (sum(prod(second[t] for t in u)*aux(prod(u)) for u in product(second,repeat=h))/F(16**h))**2
            assert lhs**8 <= rhs <= (1-F(1,4*2**h))**2
            for _ in range(10):
                x,y = (rng.choice(list(support)) for _ in range(2))
                for i in range(2):
                    def value(bits):
                        v = tuple((x,y)[bits[j//2]][j] for j in range(2*h))
                        return field(v,i)
                    mixed = sum((-1)**sum(b)*value(b) for b in product((0,1),repeat=h))
                    assert mixed == diag([a-b for a,b in zip(x,y)],i)
                    masks += 1
    # All lower-order terms may vary. Q uses a common bit and three neighbors.
    words = list(product((0,1),repeat=8))
    def quadratic(x):
        return x[0]*(x[1]+x[3]+x[5])
    def full(x):
        top = sum(diag(x,i)*x[6+i]+err(x,i)*x[6+i] for i in range(2))
        return top+7*x[0]*x[3]*x[7]+x[1]*x[4]+x[0]+2*x[5]*x[6]*x[7]
    obj = lambda x: phase(full(x))
    for a in range(4):
        actual = sum(obj(x) for x in words if quadratic(x)==a)
        projected = sum(sum(obj(x)*phase(k*(quadratic(x)-a)) for x in words) for k in range(4))/4
        assert actual == projected
    # First CS bound in squared form, last bit integrated as cos^2.
    # Apply all four color differences for this test.
    avg = sum(p*prod(F(1+int(phase(diag(y,i)+err(y,i)).real),2) for i in range(2))
              for y,p in support.items())/den
    for k in range(4):
        a = sum(obj(x)*phase(k*quadratic(x)) for x in words)
        assert F(int(a.real*a.real+a.imag*a.imag),len(words)**2)**8 <= avg
    print("orthogonality",len(support),"corrections",25,"differences",masks,
          "projected levels",4,"first CS probes",4)


def near_diagonal():
    # Frobenius-small perturbation can be order one on rare inputs.
    for n in (4,8,16,32,64):
        m = n//2
        coeff = F(-1,m)
        energy = m*coeff**2
        assert energy == F(1,m)
        assert 1 + m*coeff == 0
    print("rare aligned perturbations",5)


if __name__ == "__main__":
    control()
    near_diagonal()
