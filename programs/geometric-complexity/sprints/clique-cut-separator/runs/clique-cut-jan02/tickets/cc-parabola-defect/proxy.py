"""Direct mask checks with a finite control body, all four modes, no optimization code."""
from itertools import combinations, product


def control(r):
    n = 3*r
    edges = list(combinations(range(n), 2))
    masks = list(combinations(range(n), r))
    vertices = [[((2*i+j+3)*(s+1)+i*j) % 9-4 for i, j in edges] for s in range(4)]
    penalty = 4*(n-1)+1

    def height(y):
        return max(sum(x*v for x, v in zip(q, y)) for q in vertices)

    # Numerators with common denominator 6. Include integral proxies.
    proxies = [tuple(6*int(i in e) for i in range(n)) for e in masks]
    proxies += [tuple([2]*n)]
    for e in masks:
        proxies.append(tuple(3*int(i in e)+3*int((i+1) % n in e) for i in range(n)))
    reads = []
    for z in proxies:
        assert sum(z) == 6*r
        lo = [max(0, z[i]+z[j]-6) for i, j in edges]
        hi = [min(z[i], z[j]) for i, j in edges]
        for y in (lo, hi, [l+(j % 2)*(u-l) for j, (l, u) in enumerate(zip(lo, hi))]):
            reads.append((z, y, height(y)))
    checks = words = 0
    colors = list(product((0, 1), repeat=n))
    for e in masks:
        bits = [6*int(i in e) for i in range(n)]
        true = [6*int(i in e and j in e) for i, j in edges]
        h = height(true)
        for z, y, g in reads:
            d = sum(abs(a-b) for a, b in zip(z, bits))
            assert sum(abs(a-b) for a, b in zip(y, true)) <= (n-1)*d
            assert g+penalty*d >= h+d
            assert d or (g == h and y == true)
            checks += 1
        for x in colors:
            j = sum(x[i] for i in e)
            for s, t in product((0, 1), repeat=2):
                v = s+1-t+j
                word = t*(1-s)+(s-t)*j+j*(j-1)//2
                assert 2*word == (v-1)*(v-2) >= 0
                assert sum(y*(2*t*(1-s)+r*(s-t)*(x[a]+x[b])+r*(r-1)*x[a]*x[b])
                           for y, (a, b) in zip(true, edges)) == 6*r*(r-1)*word
                words += 1
    return r, checks, words


if __name__ == "__main__":
    print("r, proxy checks, active word checks", control(2), control(3))
