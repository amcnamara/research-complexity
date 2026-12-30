"""Two positive splits of the same tilted box. Compare the paired price readings."""
from itertools import combinations, permutations, product
from cones import rank


def grouped(pairs, offset, step, eps, scale, M, n):
    # Prices scaled by scale, p^0=0, p^offset increases by step/scale.
    def coefficient(i, j):
        g, h = (eps.get(v, v)//2 for v in (i, j))
        d = min((g-h) % M, (h-g) % M)
        return -2*scale if not d else step if d == offset else 0
    P = [coefficient(*e) for e in pairs]
    negative = [max(0, -n*w-2*M*scale) for w in P]
    return P, negative


def operators(M, n):
    pairs = list(combinations(range(2*M), 2))
    scale = 2*n*(n+1)+1
    cols = []
    for i, j in combinations(range(M), 2):
        a, b, c, d = 2*i, 2*i+1, 2*j, 2*j+1
        rho = min(j-i, M-j+i)
        total = [0]*len(pairs)
        resid = [0]*len(pairs)
        for step, weight in [(0, 2*scale+1), (1, -2*scale)]:
            for l, r in product(range(2), repeat=2):
                pattern = {b: c, c: b}
                if l:
                    pattern[a], pattern[b] = c, a
                if r:
                    pattern[c], pattern[d] = d, b
                price, neg = grouped(pairs, rho, step, pattern, scale, M, n)
                for h in range(len(pairs)):
                    total[h] += weight*(-1)**(l+r)*price[h]
                    resid[h] += weight*(-1)**(l+r)*neg[h]
        assert not any(total)
        factor = 2*(2*n-2*M)*scale
        target = {(a, c): 1, (b, d): 1, (a, d): -1, (b, c): -1}
        assert resid == [factor*target.get(e, 0) for e in pairs]
        cols.append([h for h, v in enumerate(resid) if v])
    return pairs, cols


def check(n):
    M = 10
    pairs, contrasts = operators(M, n)
    _, active = grouped(pairs, 1, 0, {}, 1, M, n)
    signs = [-1 if a else 1 for a in active]
    panels = columns = 0
    for orders in product(permutations((2, 3, 4)), permutations((3, 4, 5))):
        panel = []
        for i, order in enumerate(orders):
            for length in range(4):
                # Selector, payload, address, two threshold bits, reference.
                chosen = set(order[:length]) | {i, 9}
                if i:
                    chosen.add(6)
                chosen.update(7+k for k in range(2) if (length >> k) & 1)
                edges = [(2*a+int(a not in chosen)) for a in range(M)]
                x = [int(a in edges and b in edges) for a, b in pairs]
                # Four times the two split amounts. Both use the same price coefficients.
                totals = [[(2+u*v)*(1+s) for v, s in zip(x, signs)] for u in (0, 1)]
                for s, v, w in zip(signs, *totals):
                    assert (v > 0) == (w > 0) == (s > 0)
                    assert (4*(1+s) > v) == (4*(1+s) > w) == (s > 0)
                change = [w-v for v, w in zip(*totals)]
                cur = [change[a]-change[b]-change[c]+change[d] for a, b, c, d in contrasts]
                if length:
                    panel.append([v-w for v, w in zip(cur, old)])
                old = cur
                columns += 1
        assert rank(panel) == 6
        panels += 1
    print("labels", n, "price comparisons", len(contrasts), "panels", panels,
          "columns", columns, "panel ranks", 6)


if __name__ == "__main__":
    check(20)
    check(21)
