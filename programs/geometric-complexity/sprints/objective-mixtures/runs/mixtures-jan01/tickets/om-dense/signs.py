"""Small exact tests for signs.md. Only the fixed mixture family is used."""
from collections import Counter
from fractions import Fraction
from itertools import product

from slices import rank_mod


def reduced(rows):
    """Unique row basis over Q, including the case of no independent rows."""
    basis = {}
    for row in rows:
        v = tuple(map(Fraction, row))
        for j in sorted(basis):
            if v[j]:
                v = tuple(x - v[j] * y for x, y in zip(v, basis[j]))
        if not any(v):
            continue
        k = next(j for j, x in enumerate(v) if x)
        v = tuple(x / v[k] for x in v)
        for j, other in basis.items():
            if other[k]:
                basis[j] = tuple(x - other[k] * y for x, y in zip(other, v))
        basis[k] = v
    return tuple(basis[j] for j in sorted(basis))


def fixtures(m, p):
    n = m * p
    plain = [tuple(int(i // m == j) for i in range(n)) for j in range(p)]
    signed = [tuple(x * (-1)**(i % 3) for i, x in enumerate(row)) for row in plain]
    dense = [tuple((i+1)**j for i in range(n)) for j in range(p)]
    # An error can fill one block while having rank one on a transversal.
    local = [tuple(int(i == j) for i in range(n)) for j in range(m)]
    coupled = [tuple(int(i % m == j) for i in range(n)) for j in range(m)]
    return (plain, signed, dense, plain[:(p+1)//2] + dense[1:p//2+1],
            plain + local, plain + coupled)


def checks(m, p):
    n = m*p
    patterns = transversals = kernels = substantial = 0
    for rows in fixtures(m, p):
        u = reduced(rows)
        sizes = Counter()
        for signs in product((-1, 1), repeat=n):
            patterns += 1
            blocks = []
            for k in range(0, n, m):
                blocks.append([tuple(signs[i]*v[i] - signs[k]*v[k] for v in u)
                               for i in range(k+1, k+m)])
            # The restricted equations describe the kernel in coefficients on u.
            kernel_id = reduced(eq for group in blocks for eq in group)
            sizes[kernel_id] += 1
            if len(u) <= p:
                continue
            ranks = [len(reduced(choice)) for choice in product(*blocks)]
            transversals += len(ranks)
            by_group = []
            bad = set()
            for j, group in enumerate(blocks):
                for eq in group:
                    if len(reduced(by_group + [eq])) > len(by_group):
                        by_group.append(eq)
                        bad.add(j)
                        break
            assert len(bad) <= max(ranks)
            remaining = [eq for j, group in enumerate(blocks) if j not in bad for eq in group]
            assert len(reduced(remaining + by_group)) == len(bad)
            # Check the projected intersection dimension directly, even when
            # the unrestricted row basis collapses after deleting the bad blocks.
            keep = [i for i in range(n) if i // m not in bad]
            projected = [tuple(v[i] for i in keep) for v in u]
            targets = [tuple(signs[i] * int(i // m == j) for i in keep)
                       for j in range(p) if j not in bad]
            joint_rank = len(reduced(projected + targets))
            assert len(reduced(projected)) + len(targets) - joint_rank >= (
                len(reduced(projected)) - len(bad))
        if len(u) <= p:
            kernels += len(sizes)
            assert len(sizes) <= (6*m)**p
            for key, size in sizes.items():
                dim = len(u) - len(key)
                assert size <= 2**(n - (m-1)*dim)
                substantial += int(2*dim >= p)
    return patterns, transversals, kernels, substantial


def batch(m, p, signs, slots):
    """Check all four-word differences on the cross terms with the tester."""
    n = m*p
    active = [2*i + (signs[i] == -1) for i in range(n)]
    inactive = [i ^ 1 for i in active]
    independent = [(active[m*j+s], active[m*j]) for j, s in enumerate(slots)]
    independent += [(i, None) for i in inactive]
    tester, pin = 2*n, 2*n+1
    masks = [{tester, *active[m*j:m*j+m]} for j in range(p)]
    terms = [{tester, i} for i in range(2*n)]
    changes = []
    for flip, (pos, neg) in enumerate(independent):
        diff = [0] * (2*n)
        for bit, q in product((0, 1), repeat=2):
            y = {pin} | ({tester} if q else set())
            for j, (a, b) in enumerate(independent):
                chosen = a if j == flip and bit else b
                if chosen is not None:
                    y.add(chosen)
            assert all(1 <= len(mask & y) <= 2 for mask in masks)
            for i, mask in enumerate(terms):
                h = len(mask & y)
                diff[i] += (-1)**(bit+q) * ((h-1)*(h-2)//2)
        assert diff == [int(i == pos) - int(i == neg) for i in range(2*n)]
        changes.append(diff)
    assert rank_mod(changes) == p+n
    for j, s in enumerate(slots):
        a, b = m*j+s, m*j
        # Coefficients of R for the selected signed comparison in this block.
        x = [signs[i]*(int(i == a) - int(i == b)) for i in range(n)]
        expected = [c for v in x for c in (v, -v)]
        assert expected == [v-h+l for v, h, l in zip(
            changes[j], changes[p+a], changes[p+b])]
    return len(changes)


if __name__ == "__main__":
    cases = [(2, 2), (2, 3), (3, 1), (3, 2), (4, 2), (3, 3)]
    print("patterns, transversals, kernels, large intersections",
          *map(sum, zip(*(checks(m, p) for m, p in cases))))
    draws = [batch(m, p, signs, slots) for m, p in cases
             for signs in product((-1, 1), repeat=m*p)
             for slots in product(range(1, m), repeat=p)]
    print("batches, four-word differences", len(draws), sum(draws))
