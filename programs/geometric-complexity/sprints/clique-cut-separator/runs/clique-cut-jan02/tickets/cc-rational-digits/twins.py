"""Exact checks on the unsigned-field routing, with fixed offset corrections."""
from collections import defaultdict
from itertools import product

from routing import types, route


def check(s):
    fan, size = route(s)
    edges = set()
    hits = diff = count = 0
    w = 7
    top = 1 << w
    base = 1 << (w+22)
    for m, e in enumerate(fan):
        # One edge per address pair in routing.py. The test below can
        # thus use its occurrence index as the physical pair identifier.
        p, q = m*23 % 110, m*31 % 119
        change = (p+5, q+5)
        hits += sum((u ^ v).bit_count() for u, v in zip((p, q), change))
        for j, (left, right, b, sig) in enumerate(fan[e]):
            def tile(names):
                values = {}
                use = defaultdict(int)
                for d, word in enumerate(names):
                    for i, t in product((0, 1), repeat=2):
                        sign = sig*(-1)**(i+t+d)
                        pair = (e, j, d, i, t)
                        # Final flags also record the two endpoint clones.
                        if sign > 0:
                            values[pair, 0, 0] = base | (word << b)
                        else:
                            values[pair, 0, 0] = (base-(top << b)) | ((word ^ (top-1)) << b)
                            values[pair, 1, 0] = values[pair, 0, 1] = base+(1 << b)
                            values[pair, 1, 1] = base-(1 << b)
                        offsets = [values.get((pair, a, c), base)-base
                                   for a, c in product((0, 1), repeat=2)]
                        assert sum(offsets) == sign*(word << b)
                        for (a, c), v in zip(product((0, 1), repeat=2), offsets):
                            use[d, 0, i, a] += v
                            use[d, 1, t, c] += v
                assert not any(use.values()) and min(values.values()) > 0
                return values
            x, y = tile((p, q)), tile(change)
            assert x.keys() == y.keys() and not edges.intersection(x)
            edges.update(x)
            diff += sum((v ^ y[token]).bit_count() for token, v in x.items())
            count += 1
    D = sum(abs(c).bit_count() for _, _, c in types(s))
    assert hits*4*D == diff and 4*count == size
    assert len(edges) == 20*count
    return count, diff


if __name__ == "__main__":
    print("unsigned tiles and Hamming counts", [check(s) for s in (3, 4, 5, 7, 8)])
