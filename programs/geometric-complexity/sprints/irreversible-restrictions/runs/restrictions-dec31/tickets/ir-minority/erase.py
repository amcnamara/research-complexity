"""Exact evaluation of the entire preprocessing graph at several centers
and in its combined derivative. The supplied suffix is not needed."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random
from merge import subsets

M, K = 12, 8
N = M-K
P = N//2
Z = N
CENTERS = P+1
EPS = F(1, 100*M**2*(4*CENTERS+4)**(2*M))
RAW = [(i, i) for i in range(M)] + list(combinations(range(M), 2))
CHILD = [key for key in RAW if key[1] < N]


def pair(i, j):
    return min(i, j), max(i, j)


def probe(j, perturbed):
    # Price of -(U - x_{j-1})^2 or -U^2, plus a term zero on the same face.
    w = dict.fromkeys(RAW, 0)
    for z in range(K):
        w[Z+z, Z+z] = -(4**z)
        for y in range(z):
            w[Z+y, Z+z] = -2*(2**(y+z))
        if j:
            w[j-1, Z+z] = 2**(z+1)
    if j:
        w[j-1, j-1] = -1
    if perturbed:
        for i in range(N):
            a = F(i+1, 1000)
            w[i, Z] += a
            if j:
                w[pair(j-1, i)] -= a
    return w


def preprocess(prices, chosen, parent=False, weights=None):
    # A wire contains the real values at all reference centers,
    # followed by a test price (parent) or mixed child value.
    count = [0, 0]
    signed = weights is not None
    if weights is None:
        weights = [int(j in chosen) for j in range(CENTERS)]
    raw = {key: tuple(w[key] for w in prices) for key in RAW}
    zero = (0,)*len(prices)

    def add(*args):
        return tuple(sum(vals) for vals in zip(*args))

    def mul(c, a):
        return tuple(c*x for x in a)

    def sub(a, b):
        return add(a, mul(-1, b))

    def hinge(a):
        count[0] += 1
        last = max(0, a[-1])
        if not parent:
            t = sum(w for j, w in enumerate(weights) if a[j] != 0)
            s = sum(w for j, w in enumerate(weights) if a[j] > 0)
            count[1] += (t == 1)
            last = (1-t)*last+s*a[-1]
        return tuple(max(0, v) for v in a[:-1])+(last,)

    def minimum(a, b):
        return sub(a, hinge(sub(a, b)))

    def peak(values):
        largest = values[0]
        for v in values[1:]:
            largest = add(largest, hinge(sub(v, largest)))
        return largest

    def absolute(a):
        return sub(mul(2, hinge(a)), a)

    beta = sub(zero, raw[Z, Z])
    alpha = add(*(mul(F(i+1, 2), raw[i, Z]) for i in range(P)))
    caps = []
    for j in range(CENTERS):
        rel = mul(2, sub(alpha, mul(j, beta)))
        caps.append(hinge(sub(beta, absolute(rel))))

    def read(a, j):
        d = mul(4, caps[j])
        return add(a, hinge(sub(mul(-1, a), d)), mul(-1, hinge(sub(a, d))))

    center = dict.fromkeys(CHILD, zero)
    for i in range(P):
        center[i, i] = read(sub(beta, raw[i, Z]), i+1)
        for j in range(N):
            if j != i:
                k = pair(i, j)
                center[k] = add(center[k], read(mul(-1, raw[j, Z]), i+1))

    residual = {k: sub(raw[k], center[k]) for k in CHILD}
    h = peak([absolute(x) for x in residual.values()])
    supports = [minimum(h, t) for t in caps]
    occupancy = add(*supports)
    fields = [add(raw[i, i], *(hinge(raw[pair(i, j)]) for j in range(M) if i != j))
              for i in range(N)]
    guard = hinge(sub(mul(-1, peak(fields)), mul(F(1, 16), absolute(beta))))
    if signed:
        size = CENTERS+1
        variation = add(*(absolute(t) for t in supports), absolute(sub(h, occupancy)))
        cap = sub(sub(mul(size+1, h), mul(size, variation)),
                  mul(EPS, hinge(sub(guard, mul(F(1, 4), h)))))
    else:
        cap = sub(sub(mul(3, h), mul(2, occupancy)), mul(EPS, guard))
    answer = raw.copy()
    for k in CHILD:
        x = residual[k]
        y = minimum(hinge(x), cap)
        z = minimum(hinge(mul(-1, x)), cap)
        answer[k] = add(center[k], sub(y, z))
    return answer, h, occupancy, count


def check():
    rng = Random(412)
    total, changed = 0, 0
    for perturb in (False, True):
        family = [probe(j, perturb) for j in range(CENTERS)]
        for _ in range(12):
            child = {k: rng.randrange(-8, 9) if k in CHILD else 0 for k in RAW}
            for s in subsets(range(CENTERS)):
                for arg in (None, [int(j in s) for j in range(CENTERS)]):
                    out, h, w, cost = preprocess(family+[child], s, weights=arg)
                    assert all(v[:-1] == tuple(q[k] for q in family) for k, v in out.items())
                    assert h == (0,)*CENTERS+(max(map(abs, child.values())),)
                    assert w[-1] == len(s)*h[-1]
                    for k, v in out.items():
                        assert v[-1] == (child[k] if len(s) < 2 else 0)
                total += 1
    checked, simple = 0, 0
    for idx in range(96):
        price = {k: rng.randrange(-5, 6) for k in RAW}
        if idx < 32:
            price = probe(0, False)
            for i in range(N):
                price[i, i] = -F(rng.randrange(2, 8), 10)
        for arg in (None, []):
            data, _, _, _ = preprocess([price], set(), parent=True, weights=arg)
            new = {k: v[-1] for k, v in data.items()}
            if new != price:
                changed += (arg is not None)
                simple += (arg is None)
                assert all(new[k] == price[k] for k in RAW if k not in CHILD)
                for w in (price, new):
                    for i in range(N):
                        assert w[i, i]+sum(max(0, w[pair(i, j)]) for j in range(M) if i != j) < 0
        checked += 1
    assert changed > 0
    print("mixed executions, prefix size", total, cost[0])
    print("parent inputs, genuine changes (signed cap, simple cap)", checked, changed, simple)


def signed_check():
    family = [probe(j, True) for j in range(CENTERS)]
    child = {k: ((k[0]*3-k[1]+2) if k in CHILD else 0) for k in RAW}
    total = erased = 0
    observations = subsets(range(CENTERS))
    for weights in product([F(i, 2) for i in range(-2, 5)], repeat=CENTERS):
        hits = [s for s in observations if sum(weights[i] for i in s) == 1]
        flag = hits and not set.intersection(*(set(s) for s in hits))
        v = sum(max(-w, 0) for w in (*weights, 1-sum(weights)))
        if flag:
            assert (CENTERS+1)*v >= 1
        out, h, w, cost = preprocess(family+[child], set(), weights=weights)
        assert w[-1] == sum(weights)*h[-1]
        if (CENTERS+1)*v >= 1:
            assert all(vec[-1] == 0 for vec in out.values())
            erased += 1
        elif not v:
            assert all(vec[-1] == child[k] for k, vec in out.items())
        total += 1
    print("signed mixtures, guaranteed erasures, prefix size", total, erased, cost[0])


if __name__ == "__main__":
    check()
    signed_check()
