"""Exact checks for the projected gate subsets and the end-removal test."""
from itertools import product, combinations
from values import footprint


def quartet():
    p = q = 3
    x = [2**l for l in range(p)]
    y = [2**(p*i) for i in range(p)]
    checked = 0
    for i, l, j in product(range(p), range(p), range(q)):
        terms = []
        for sign, b, c in product((1, -1), repeat=3):
            b = int(b < 0)
            c = int(c < 0)
            beta = 1 if sign == 1 else 3
            w = [sum(y[s] * footprint((i, j), b, (s, k), q) for s in range(p))
                 for k in range(q)]
            z = [sum(x[a] * (1 + (a == h) + c * (a == l and h == j))
                     for a in range(p)) for h in range(q)]
            # Compare the two oriented whole-gate contributions. Scale
            # by 4 before taking their half-difference. m has slopes ±1/2.
            terms.append([])
            for k, h in product(range(q), repeat=2):
                if k == h:
                    continue
                margin = 2 * 16 * p * p * x[l] * (h == j)
                perturb = sign * beta * (-1)**(b + c) * z[h]
                forward = -sign * w[k] * (margin - perturb)
                backward = sign * w[k] * (-margin - perturb)
                assert (forward - backward) % 2 == 0
                terms[-1].append((forward - backward) // 2)
        for mask in product((0, 1), repeat=8):
            total = [sum(v * m for v, m in zip(col, mask)) for col in zip(*terms)]
            assert (not any(total)) == (len(set(mask[:4])) == len(set(mask[4:])) == 1)
            checked += 1
    print("projected subsets checked", checked)


def peeling():
    p, k = 3, 6
    size = 4 * p - 1
    events = 0
    peak = 0
    # A paired gate can lie in the same interval only when its
    # positions in this path's restricted order differ by less than k.
    for choices in product((0, 1), repeat=size - 1):
        path = list(range(size))
        order = []
        for right in choices:
            order.append(path.pop(-right))
        order.extend(path)
        pairs = [(order.index(2*l), order.index(2*l + 2*p)) for l in range(p)]
        close = [(a, b) for a, b in pairs if abs(a - b) < k]
        for (a, b), (c, d) in combinations(close, 2):
            assert a < c and b > d
            # Different blocks cannot contain the two pairs.
            assert max(a, b) >= min(c, d) and max(c, d) >= min(a, b)
        assert 2 * len(close) <= k
        peak = max(peak, len(close))
        events += 1
    print("path orders / maximum close pairs", events, peak)


if __name__ == "__main__":
    quartet()
    peeling()
