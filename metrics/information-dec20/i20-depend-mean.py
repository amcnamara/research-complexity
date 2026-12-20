"""Exact finite score checks. All unnormalized log weights are in bits.
The likelihood normalizer cancels from covariance and variance.
"""
from fractions import Fraction as F
from itertools import combinations, product

T = range(8)
I = range(3)
WORDS = list(product(T, repeat=3))


def parity(t):
    return (-1)**t.bit_count()


def bit(t):
    return (-1)**(t & 1)


def put(x,i,a):
    return x[:i]+(a,)+x[i+1:]


def target(x,mode):
    a,b,c = map(parity,x)
    u,v,w = map(bit,x)
    return (
        a+b+c+u-v,
        a*b*c + u*w - v,
        a+b+c + 2*a*b*(1+w)//2 + b*v + w,
        3*a*b*c + a+b+c + u*v + v*w,
    )[mode]


def proposal(x, strength):
    signs = [(-1)**((t >> j)&1) for t in x for j in I]
    return strength*(sum(signs) + sum((1 if (i+j)%3 else -1)*signs[i]*signs[j]
                                     for i,j in combinations(range(9),2)))


def check(mode):
    f = {x:target(x,mode) for x in WORDS}
    weights = {x:F(2)**f[x] for x in WORDS}
    z = sum(weights.values())

    def mean(fun):
        return sum(weights[x]*fun(x) for x in WORDS)/z

    scores, contrasts, w = {}, {}, {}
    s = F(1)
    for x in WORDS:
        for i in I:
            row = [put(x,i,t) for t in T]
            atom = weights[x]/sum(weights[y] for y in row)
            s = min(s,atom)
            d = sum(parity(t)*f[row[t]] for t in T)
            assert abs(d) >= 2  # absolute contrast exceeds one nat
            scores[x,i] = (1 if d > 0 else -1)*parity(x[i])/atom
            contrasts[x,i] = abs(d)
    for i in I:
        assert mean(lambda x:scores[x,i]) == 0
        assert mean(lambda x:scores[x,i]**2) <= 8/s
    for i,j in combinations(I,2):
        lookup = {}
        for x in WORDS:
            key = x[3-i-j]
            if key not in lookup:
                table = [[f[put(put(x,i,a),j,b)] for b in T] for a in T]
                lookup[key] = max(abs(row[a]-row[b]-other[a]+other[b])
                                  for row,other in combinations(table,2)
                                  for a,b in combinations(T,2))
            w[x,i,j] = lookup[key]
            values = [scores[put(x,i,t),j] for t in T]
            assert max(values)-min(values) <= 5*w[x,i,j]/s
        assert abs(mean(lambda x:scores[x,i]*scores[x,j])) <= 20*mean(lambda x:w[x,i,j])/s
    g = {x:sum(scores[x,i] for i in I) for x in WORDS}
    cost = mean(lambda x:sum(w[x,i,j] for i,j in combinations(I,2)))
    var_g = mean(lambda x:g[x]**2)
    assert var_g <= 8*(3+5*cost)/s
    for strength in (0,1,-13,10**6):
        h = {x:f[x]-proposal(x,strength) for x in WORDS}
        cov = mean(lambda x:h[x]*g[x])
        assert cov == mean(lambda x:sum(contrasts[x,i] for i in I))
        assert cov**2 <= var_g*(mean(lambda x:h[x]**2)-mean(lambda x:h[x])**2)
    return cost


if __name__ == "__main__":
    print("mean W (bits):", [check(mode) for mode in range(4)])
    print("6144 score entries and 16 score-likelihood comparisons passed")
