"""Integer checks for the six frequency choices and the perturbed witnesses."""
from itertools import combinations, product
from math import comb

TYPES = list(product("CUO", (0, 1)))


def values(r, t):
    k = 3*r
    # Probabilities below are multiplied by den, including eps and rho.
    den = 64*k*t
    rho, eps = 64*k-1, t
    prob = {(x, y): (den-eps)*(x == "C") + rho*(x == "U") + eps*y
            for x, y in TYPES}
    pair = {}
    for a, b in product(TYPES, repeat=2):
        x, y = a
        w, z = b
        pair[a, b] = ((den-eps)*(x+w == "CC") + rho*(x+w in ("CU", "UC"))
                      + eps*y*z)
    return den, rho, eps, prob, pair


def payments(r, t):
    den, rho, eps, p, pairs = values(r, t)
    assert rho > 4*eps and min(abs(x-y) for x, y in combinations(p.values(), 2)) >= eps
    checks = 0
    for a, b in product(TYPES, repeat=2):
        diff = p[a] - p[b]
        for coeff in (-1, 0, 1):
            assert den*diff**2 + eps**2*coeff*diff >= 0
            checks += 1
    for a, b, x, y in product(TYPES, repeat=4):
        penalty = (p[a]-p[x])**2 + (p[b]-p[y])**2
        for bit in (0, 1):
            assert den*penalty + eps**2*bit*(pairs[a, b]-pairs[x, y]) >= 0
            checks += 1
    # Vertices predicting fewer than t pool members still give a mixture.
    for s, bit, c, u, b in product(range(2), range(2), range(4), range(t+1), range(3)):
        h = lambda j: bit*(1-s) + (s-bit)*j + comb(j, 2)
        actual = rho*((t-u)*h(c)+u*h(c+1)) + eps*h(b)
        formal = (den*bit*(1-s) + (s-bit)*((den-eps)*c + rho*u + eps*b)
                  + (den-eps)*comb(c, 2) + rho*c*u + eps*comb(b, 2))
        assert 0 <= actual == formal
        checks += 1
    return checks


def biased(r, t):
    den, rho, eps, prob, _ = values(r, t)
    k, u = 3*r, t//2
    core = set(range(r-1))
    pool = list(range(r-1, r-1+t))
    seen = None
    probes = bids = targets = 0
    for code in range(1 << u):
        selected = {pool[2*j+((code >> j) & 1)] for j in range(u)}
        endpoint = selected | set(range(1, r-u+1))
        assert len(endpoint) == r and 0 not in endpoint
        anchors = [core | {i} for i in pool]
        row = [(a, rho + (-1)**j*eps) for j, a in enumerate(anchors)] + [(endpoint, eps)]
        assert sum(w for _, w in row) == den
        assert all(1 in a and k-1 not in a for a, _ in row)
        weights = [(a, w*(2**k + sum(2**i for i in a))) for a, w in row]
        p = [sum(w for a, w in row if i in a) for i in range(k)]
        sigma_num = sum(min(v, den-v) for v in p)
        assert sigma_num == den+(t-2)*eps
        choices = []
        for i in range(k):
            nearest = min(prob, key=lambda x: abs(prob[x]-p[i]))
            assert all((prob[nearest]-p[i])**2 < (prob[x]-p[i])**2
                       for x in prob if nearest != x)
            margin = (sum(w*(2*int(i in a)-1) for a, w in weights),
                      2*p[i]-den, 2*k*p[i]-sigma_num, 2*k*(den-p[i])-sigma_num)
            assert min(map(abs, margin)) > 0
            choices.append((nearest, *(x > 0 for x in margin)))
            bids += 5
        assert sum(x[0][0] == "U" for x in choices) == t
        z = []
        for i, j in combinations(range(k), 2):
            c = p[i]+p[j]-3*sum(w for a, w in row if i in a and j in a)
            z.append(c > 0)
            bids += 1
        assert 11*sum(z) <= 8*comb(k, 2)
        if seen is not None:
            assert seen == (choices, z)
        seen = choices, z
        for word in range(1 << u):
            v = {0} | {pool[2*j+1] for j in range(u) if word >> j & 1}
            g = lambda h: (h-1)*(h-2)//2
            assert sum(w*g(len(v & a)) for a, w in row) == eps*g((word & code).bit_count())
            targets += 1
        probes += 1
    return probes, bids, targets


if __name__ == "__main__":
    cases = [(r, t) for r in (32, 40, 48) for t in range(4, r//4+1, 2)]
    print("fixtures, local payments", len(cases), sum(payments(*case) for case in cases))
    print("perturbed rows, bids, losses", *map(sum, zip(*(biased(*case) for case in cases))))
    cap = 0
    for r in range(32, 4097):
        outside = 2*r+1-r//4
        d = comb(3*r, 2)
        maximum = d-comb(r-1, 2)-comb(outside//2, 2)-comb((outside+1)//2, 2)
        assert 11*maximum <= 8*d
        cap += 1
    print("cap counts", cap)
