"""Finite controls for the parity slot bound. Standard library only."""
from itertools import product
from math import comb


def extend(space, v):
    return space | frozenset(x ^ v for x in space)


def spaces(m):
    seen = {frozenset({0})}
    for _ in range(m):
        seen |= {extend(a, v) for a in seen for v in range(1 << m)}
    return seen


def quotient_tests(m):
    """Check pivot losses and the two-element sum count for every quotient."""
    subs = spaces(m)
    e = [1 << i for i in range(m)]
    tests = 0
    for w in subs:
        r = len(w).bit_length()-1
        coset = [min(x ^ v for v in w) for x in range(1 << m)]
        basis, span = [], w
        for i in e:
            if i not in span:
                basis.append(coset[i])
                span = extend(span, i)
        assert len(basis) == m-r
        copies = [coset[i] for i in e]
        clean = [a for a in basis if copies.count(a) == 1]
        assert len(clean) >= m-2*r
        pairs = {a ^ b for a in basis for b in basis if a != b}
        assert len(pairs) == comb(m-r, 2)
        for v in subs:
            b = len(v).bit_length()-1
            image = {coset[x] for x in v}
            assert len(image.intersection(clean)) <= b
            assert len(image.intersection(pairs)) <= b*(b+1)//2
            tests += 1
    return tests


def grouped(m):
    """One free scalar per column, duplicated at every row of that column.
    Check the projected real ranks using all binary tags for each output."""
    e = [1 << i for i in range(m)]
    count = collisions = 0
    for w in spaces(m):
        q = [min(x ^ v for v in w) for x in range(1 << m)]
        for tags in product(range(1 << m), repeat=2):
            for f in set(q):
                # Give each pivot coefficient 1 and other rows -1 or 1.
                diagonal = [sum((1 if i == s or i % 2 else -1)
                                for i in range(m) if q[e[i] ^ tags[s]] == f)
                            for s in range(2)]
                marked = [s for s in range(2) if q[e[s] ^ tags[s]] == f]
                single = [s for s in marked if sum(q[v] == q[e[s]] for v in e) == 1]
                assert all(diagonal[s] == 1 for s in single)
                collisions += sum(diagonal[s] == 0 for s in marked)
                count += 1
    assert collisions > 0
    return count, collisions


def dense_control():
    # Two sign blocks of width two, four outputs. In the indicator basis
    # one pattern per block and output is active. I + 11' makes every
    # label active. The inverse action recovers all indicators exactly.
    n = 32
    for bits in product((0, 1), repeat=4):
        old = [[int(tuple(bits[2*b:2*b+2]) == a and s == j) for j in range(4)]
               for b in range(2) for a in product((0, 1), repeat=2) for s in range(4)]
        mixed = [[x + sum(col) for x, col in zip(row, zip(*old))] for row in old]
        assert sum(map(any, old)) == 8 and sum(map(any, mixed)) == n
        assert all((n+1)*(y-x) == sum(col)
                   for u, v in zip(old, mixed) for x, y, col in zip(u, v, zip(*mixed)))


def build_test():
    # n=2, c=4, all binary group elements and all 24 allowed shifts.
    # Check membership in the claimed affine flat via the polar generators.
    def tag(h):
        a = [(h >> (4*i)) & 15 for i in range(4)]
        return sum((sum(((a[i] >> k) & 1)*(a[j+2] >> (k+1)).bit_count()
                        for k in range(4)) % 2) << (2*i+j)
                   for i, j in product(range(2), repeat=2))
    values = list(map(tag, range(65536)))
    probes = [(2*i+j, (a << (4*i)) ^ (a << (8+4*j)))
              for i, j in product(range(2), repeat=2)
              for a in range(16) if a.bit_count() == 2]
    for h, v in enumerate(values):
        w = frozenset({0})
        for k in range(16):
            t = 1 << k
            w = extend(w, v ^ values[t] ^ values[h ^ t])
        for i, t in probes:
            assert (values[h ^ t] ^ (1 << i) ^ v) in w
    return len(values)*len(probes)


if __name__ == "__main__":
    print("quotient and slot pairs", sum(quotient_tests(m) for m in range(1, 6)))
    print("groups and cancellations", grouped(4))
    dense_control()
    print("dense words", 16, "from 8 to 32")
    print("toy shift memberships", build_test())
