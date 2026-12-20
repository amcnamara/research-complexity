"""Exact two-coordinate score checks with a pilot-dependent design."""
from fractions import Fraction as F
from itertools import product

# The base prior is a product on [-1,1]^2 with squared boundary zeros.
# Coefficients below omit the common constant, which cancels in every identity.
prior = {(2*i, 2*j): a*b for i, a in enumerate((1, -2, 1))
         for j, b in enumerate((1, -2, 1))}
f = {(1, 0): F(1, 8), (0, 1): F(1, 4), (1, 1): F(1, 32)}


def mul(p, q):
    ans = {}
    for (i, j), x in p.items():
        for (k, l), y in q.items():
            t = i+k, j+l
            ans[t] = ans.get(t, 0)+x*y
    return ans


def derivative(p, u):
    ans = {}
    for t, c in p.items():
        for k in range(2):
            if t[k]:
                a = t[0]-int(k == 0), t[1]-int(k == 1)
                ans[a] = ans.get(a, 0) + c*t[k]*u[k]
    return ans


def integral(p):
    return sum(c*F(4, (1+i)*(1+j)) for (i, j), c in p.items() if i%2 == j%2 == 0)


def factor(s, v):
    # Reference row fair. Other input means v, with p_i=1/4+t_i/16.
    return {(0, 0): F(1, 2)+s*sum(v)/8, (1, 0): F(s, 32)*v[0], (0, 1): F(s, 32)*v[1]}


def experiment():
    count = 0
    slope = F(1, 5)
    for l, r in product((-1, 1), repeat=2):
        pilot = [(l*slope, 0), (0, r*slope)]
        mass = 0
        responses = set()
        for signs in product((-1, 1), repeat=4):
            header = int(l*r*signs[0]*signs[1] > 0)
            responses.add(header)
            menu = pilot + [(slope, (1-2*header)*slope)]*2
            # 252 other constant users. M = I + sum vv^T / 256.
            a = 1+sum(x*x for x, y in menu)/256
            b = sum(x*y for x, y in menu)/256
            c = 1+sum(y*y for x, y in menu)/256
            det = a*c-b*b
            assert det > 0
            u = ((c-2*b)/(8*det), (2*a-b)/(8*det))
            joint = prior
            for sign, v in zip(signs, menu, strict=True):
                joint = mul(joint, factor(sign, v))
            mass += integral(joint)
            first = derivative(joint, u)
            estimate = F(header+sum(signs), 7)
            assert integral(first) == integral(derivative(first, u)) == 0
            assert estimate*integral(first)-integral(mul(f, first)) == integral(
                mul(derivative(f, u), joint))
            count += 1
        assert responses == {0, 1} and mass == integral(prior)
    return count


def boundaries():
    count = 0
    for d in (1, 3, 8, 19, 64):
        for h in (0, d-1, d, d+1, 5*d-1, 5*d, 16*d+3):
            bins = 1 << (h//d)
            for k in (0, 1, bins//2, bins-1, bins):
                value = F(4*k, bins)-2
                j = min((value+2)*bins//4, bins-1)
                q = F(4*j+2, bins)-2
                assert 0 <= j < bins and abs(q) <= 2
                assert (abs(value-q)/4)**d * 2**h <= 1
                assert (1+abs(q)/16)/(1-abs(q)/16) <= F(9, 7)
                count += 1
    return count


if __name__ == "__main__":
    print("pilot-selected paths", experiment(), "boundary cases", boundaries())
