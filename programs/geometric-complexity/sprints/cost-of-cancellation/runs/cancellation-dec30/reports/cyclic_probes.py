"""Exact finite checks for the orbit count. Standard library, no floating point."""
from itertools import product
from math import gcd


def periods():
    total = 0
    for q in range(1, 81):
        for ell in range(1, q + 1):
            if q % ell:
                continue
            assert sum((k * ell) % q == 0 for k in range(q)) == ell
            for k in range(q):
                # Among the phases from one residue class modulo ell, each
                # element of the order-m character subgroup occurs equally.
                m = q // gcd(k * ell, q)
                phases = [(k * ell * j) % q for j in range(q // ell)]
                assert sorted(phases) == [a * (q // m) for a in range(m)
                                          for _ in range(q // (ell*m))]
                total += 1
    return total


def slack():
    # t=p=2, q=3. Compare both prefix columns, including an arbitrary
    # common extra deficit. Enumerate every weight matrix in {1,2}.
    tuples = list(product((0, 1), repeat=4))
    count = 0
    for A, B in product(tuples, repeat=2):
        for weights in product((1, 2), repeat=6):
            for i in range(2):
                a, b = A[2*i:2*i+2], B[2*i:2*i+2]
                left = [sum(weights[3*h:3*h+3])*(1-a[h]) for h in range(2)]
                right = [sum(a[h]*weights[3*h+j] for h in range(2))
                         for j in range(3)]
                base = sum(u*v for u, v in zip(b, left)) + 11
                for j in range(3):
                    full = base + right[j] - sum(b[h]*weights[3*h+j] for h in range(2))
                    assert full >= 11
                    assert full-base == sum((a[h]-b[h])*weights[3*h+j] for h in range(2))
                    count += 1
    return count


def masks():
    # Direct orientation cuts. Each bit has q positions per orientation.
    # Some left labels see only the constant mode, as for an added
    # difference box on all their columns. For the other labels all
    # modes are available. Group the tuples by the active orbit bits.
    count = 0
    for t, p, q in [(2, 3, 4), (3, 2, 6)]:
        tuples = list(product((0, 1), repeat=t*p))
        for frozen in product((0, 1), repeat=p):
            dim = 0
            for k in range(q):
                free = [h for h in range(p) if k == 0 or not frozen[h]]
                dim += len(free)
                cells = {}
                for A in tuples:
                    active = frozenset((i, h, A[i*p+h]) for i in range(t) for h in free)
                    cells.setdefault(active, []).append(A)
                for cell in cells.values():
                    assert len(cell) == 2**(t*(p-len(free)))
                    for A, B in product(cell, repeat=2):
                        assert all(A[i*p+h] == B[i*p+h] for h in free for i in range(t))
                        count += 1
            assert dim == p*q - sum(frozen)*(q-1)
    return count


def kernel():
    # Equivariant upper bound, evaluating the two sign match products.
    count = 0
    for q in range(1, 6):
        for a, b in product((0, 1), repeat=2):
            for xy in product((-1, 1), repeat=2*q):
                x, y = xy[:q], xy[q:]
                paid = sum(2 for j in range(q) for tau in (-1, 1)
                           for s in (-1, 1) if 2*a-1 == tau and 2*b-1 == -tau
                           and x[j] == s and y[j] == tau*s)
                assert paid == q*abs(a-b)+(a-b)*sum(u*v for u, v in zip(x, y))
                count += 1
    return count


if __name__ == "__main__":
    print("period-mode tests", periods())
    print("slack differences", slack())
    print("within-record pairs", masks())
    print("signed payments", kernel())
