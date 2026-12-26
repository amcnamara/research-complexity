"""Test the signed estimates on every split of the four-cycle control."""
from itertools import product


edges = [(0, 1), (1, 2), (2, 3), (3, 0)]
inc = [[i for i, e in enumerate(edges) if v in e] for v in range(4)]


def report(w, v, i):
    return (w[v] >> inc[v].index(i)) & 1


def valid_side(w, side):
    if 4 in side and w[4]:
        return False
    return all(report(w, u, i) == report(w, v, i)
               for i, (u, v) in enumerate(edges) if u in side and v in side)


def boundary(w, side):
    z = 0
    for i, (u, v) in enumerate(edges):
        if (u in side) != (v in side):
            z = 2 * z + report(w, u if u in side else v, i)
    return z


def estimate(a, b, k):
    # Repeat the full list an equal number of times and delete one zero.
    masks = list(range(1 << k)) * (1 << max(3 - k, 0))
    masks.remove(0)
    products = [(-1)**((j & a).bit_count()) * (-1)**((j & b).bit_count())
                for j in masks]
    return sum(products), len(products)


def check():
    all_blocks = set(range(5))
    cases = nonzero_errors = 0
    for code in range(1, 32):
        inside = {i for i in all_blocks if code >> i & 1}
        outside = all_blocks - inside
        k = sum((u in inside) != (v in inside) for u, v in edges)
        for w in product(range(4), range(4), range(4), range(4), range(2)):
            # The useful block may be selected in multiple ways.
            if not any(w):
                continue
            q = any(report(w, u, i) != report(w, v, i) for i, (u, v) in enumerate(edges))
            low = not (q or w[4])
            a, b = boundary(w, inside), boundary(w, outside)
            num, den = estimate(a, b, k)
            if not valid_side(w, inside) or not valid_side(w, outside):
                num = 0
            assert 7 * abs(num - den * int(low)) <= den
            nonzero_errors += num != den * int(low)
            assert (num == den) == low
            cases += 1
    print("split words, nonzero errors within one seventh", cases, nonzero_errors)


if __name__ == "__main__":
    check()
