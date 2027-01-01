"""Spare label and common-face controls on the direct pair layer."""
from itertools import combinations, product
from math import comb
from checks import dot, mod_rank
from refit import basis


def test(r):
    u, k, p, q = r, 3*r, 0, 1
    U, T = set(range(k-u, k)), set(range(k-u))
    spare, f = k-1, 2
    F = T-{p, q}
    L = r*(r-1)
    pairs = list(combinations(range(k), 2))
    d = len(pairs)
    masks = [(set(a), tuple(int(i in a and j in a) for i, j in pairs))
             for a in combinations(range(k), r)]
    two = {p, q}
    stock = basis((a, w) for a, w in masks if a <= T and a & two)
    count = len(stock)
    assert count == comb(len(T), 2)-1
    assert mod_rank([w for a, w in stock]+[next(w for a, w in masks if a <= F)]) == count+1
    H = tuple(r*int(spare in e)-L*int(e == (p, spare)) for e in pairs)
    rows = []
    for a, w in masks:
        assert dot(H, w) == L*int(spare in a and p not in a)
        if a & two and len(a & (two | U)) <= 2 and not {q, spare} <= a:
            assert dot(H, w) == 0
            rows.append(w)
    assert mod_rank(rows) == d-2-u-comb(u, 2)
    # y* is measured in units 1/(4d*count), H in units 1/L.
    y = tuple(4*d*sum(w[j] for _, w in stock)
              + count*(int(e == (p, spare))-int(e == (p, f)))
              for j, e in enumerate(pairs))
    assert min(y) >= 0 and sum(y) == 4*d*count*(L//2)
    assert dot(H, y) == -count*r*(r-2)
    separator = tuple(1+16*d*x for x in H)
    assert dot(separator, y) < 0
    assert sum(map(abs, separator)) <= d+64*d*L < 2*d*(12*r+2)**2
    tested = chosen = 0
    for v in product((0, 1), repeat=k):
        b = tuple(2-r*(v[i]+v[j])+L*v[i]*v[j] for i, j in pairs)
        assert dot(y, b) >= 0
        assert sum(abs(a-c) for a, c in zip(b, H)) < 2*d*(12*r+2)**2
        if v[p] and v[q] and not v[spare] and not any(v[i] for i in F):
            assert dot(y, b) == 0
            chosen += 1
        tested += 1
    print(f"r={r} spare-span={d-2-u-comb(u,2)} masks={len(masks)} "
          f"word tests={tested} required ties={chosen}")


if __name__ == "__main__":
    for size in (3, 4, 5):
        test(size)
