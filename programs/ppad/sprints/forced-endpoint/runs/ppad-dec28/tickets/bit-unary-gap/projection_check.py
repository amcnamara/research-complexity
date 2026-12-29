"""Test the parity restriction or top-term saving for total literal images."""
from functools import reduce
from itertools import combinations, product
from operator import xor


def masks(n):
    for pat in product((0, 1, None), repeat=n):
        yield sum(1 << x for x in range(1 << n)
                  if all(v is None or x >> i & 1 == v for i, v in enumerate(pat)))


def parity_faces(n, s):
    """Both orientations on every s-dimensional face of the raw data cube."""
    for free in combinations(range(n), s):
        offsets = [sum(1 << i for i, b in zip(free, bits) if b)
                   for bits in product((0, 1), repeat=s)]
        for base in range(1 << n):
            if any(base >> i & 1 for i in free):
                continue
            face = sum(1 << (base + t) for t in offsets)
            odd = sum(1 << (base + t) for t in offsets if t.bit_count() % 2)
            yield face, odd, face ^ odd


def check(n, s):
    # A cube is represented by the mask of its satisfying assignments.
    universe = (1 << (1 << n))-1
    faces = list(parity_faces(n, s))
    counts = [0, 0, 0]
    for terms in combinations(masks(n), s):
        products = [universe]
        sums = {}
        for i, cube in enumerate(terms):
            for j in range(1 << i):
                inter = products[j] & cube
                products.append(inter)
                if inter:
                    sums[inter] = sums.get(inter, 0) + (-2)**j.bit_count()
        top = products[-1]
        if not top:
            counts[0] += 1
        elif any(top == products[-1-(1 << i)] for i in range(s)):
            counts[1] += 1
        else:
            counts[2] += 1
            val = reduce(xor, terms)
            assert any(val & face in (p, q) for face, p, q in faces)
            continue
        assert sum(v != 0 for v in sums.values()) <= 2**s-2
        assert sum(map(abs, sums.values())) <= (3**s-1)//2 - 2**(s-1)
    print(n, s, *counts)
    return sum(counts)


if __name__ == '__main__':
    assert __debug__
    print("bits terms empty coincident parity")
    print(sum(check(n, s) for n, limit in ((3, 5), (4, 3))
              for s in range(2, limit+1)), "lists checked")
