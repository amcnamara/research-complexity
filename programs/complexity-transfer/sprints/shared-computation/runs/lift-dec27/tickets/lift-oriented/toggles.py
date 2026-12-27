"""Charge the decoded matrix via the legal-toggle graph."""
from fractions import Fraction
from itertools import product
from scan import children


def weights(n):
    b = n*(n+1)//2
    links = children(n)
    masks = [sum(1 << u for u in links.get(v, ())) for v in range(b)]
    total = 0
    costs = [0]*(b+1)
    unit = 1 << b
    # Anchor block, twice the constant coefficient indicator.
    costs[0] = unit
    total += 2 * unit
    for k in range(1, n+1):
        start = k*(k-1)//2
        for i in range(0, k, 2):
            v = start+i
            target = [v] if i+1 == k else [v, v+1]
            slots = sum(1 << u for u in target)
            path = 0
            if k > 1:
                u = next(u for u, pair in links.items() if set(target) <= set(pair))
                while u >= 0:
                    path |= 1 << u
                    u = next((p for p, pair in links.items() if u in pair), -1)
            d = masks[v].bit_count()
            mult = 1 << (path.bit_count()+len(target)+d)
            vals = [int(s & path == path and bool(s & slots)) for s in range(unit)]
            assert not sum(vals[::2])
            local = []
            for u, m in enumerate(masks):
                z = sum(vals[s] != vals[s | (1 << u)] for s in range(unit)
                        if not s & ((1 << u) | m))
                local.append(mult*z)
            assert local == [unit if u in target else 0 for u in range(b)]
            for u in range(b):
                costs[u+1] += local[u]
            total += mult*sum(vals)
    assert set(costs) == {unit}
    claimed = 2+4*(b-n)+n+4*sum(k//2 for k in range(1, n))+n//2
    assert total == unit*claimed
    print("side", n, "ratio", claimed, "maximum labelled rank", max(costs))


def clear(n):
    b = n*(n+1)//2
    links = children(n)
    legal = [sum(1 << u for u in links.get(v, ())) for v in range(b)]
    steps = 0
    for start in range(1 << b):
        for v in range(b):
            s = start
            cone = {v}
            for i in range(v, b):
                if i in cone:
                    cone.update(u for u in links.get(i, ()) if s >> u & 1)
            work = sorted(cone-{v})
            for i in work[::-1]+[v]+work:
                assert not s & legal[i]
                s ^= 1 << i
                steps += 1
            assert s == start ^ (1 << v)
    print("side", n, "checked toggles", steps)


def twostep():
    total = 0
    for a, b, c, d, e in product((0, 1), repeat=5):
        total += a*c+(a or b)*d+b*e
    assert Fraction(total, 32) == Fraction(7, 8)
    h = 256
    assert 4*((h+1)*(h+2)//2)*Fraction(7, 8)**(h//2) < 1


if __name__ == "__main__":
    twostep()
    for n in range(1, 6):
        weights(n)
        clear(n)
