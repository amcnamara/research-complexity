"""Controls for the single-rank argument. No use of the theorem as an oracle."""
from collections import Counter
from itertools import combinations, product
from supports import bits, parity, span

counts = Counter()


def reduce_rows(rows, order):
    pivots = {}
    for row in rows:
        for j in order:
            if row >> j & 1:
                if j not in pivots:
                    pivots[j] = row
                    break
                row ^= pivots[j]
    for j in reversed(order):
        if j in pivots:
            for k in pivots:
                if k != j and pivots[k] >> j & 1:
                    pivots[k] ^= pivots[j]
    return pivots


def bases():
    # A 4-dimensional ambient space. First row spans the internal
    # restrictions, the next two allow new constraints from the cut.
    for a,b,c,d in product(range(1,16), repeat=4):
        if len(span([a,b,c,d])) != 16:
            continue
        counts["coordinate_changes"] += 1
        big = reduce_rows([a,b,c], range(4))
        for extra in ([],[b],[c],[b ^ c],[b,c]):
            small = reduce_rows([a]+extra, range(4))
            for j,f in small.items():
                assert j in big
                if any(parity(f & z) and not parity(a & z) for z in range(16)):
                    assert any(parity(big[j] & z) and not parity(a & z) for z in range(16))
                    counts["nontrivial_pivots"] += 1


# Rows and columns of a 3 by 3 grid each induce triangles.
pieces = [set(range(3*i,3*i+3)) for i in range(3)]
vertical = [{i,i+3,i+6} for i in range(3)]
edges = [pair for line in pieces + vertical for pair in combinations(sorted(line), 2)]
vertices = set(range(9))
inc = {v: [2*i + e.index(v) for i,e in enumerate(edges) if v in e] for v in vertices}
used = {v: [j for j in inc[v] if j < 18] for v in vertices}
eqs = [3 << (2*i) for i in range(18)]
rhs = 36
target = {0,3,6}


def project(active, charges, pinned):
    drop = [j for v in sorted(vertices-active) for j in inc[v]]
    keep = [j for v in sorted(active) for j in inc[v]]
    rows = list(eqs)
    for v in vertices-active:
        rows.append(sum(1 << j for j in used[v]) | (int(v in charges) << rhs))
    rows.extend((1 << j) | (z << rhs) for j,z in pinned.items() if j in drop)
    pivots = reduce_rows(rows, drop + keep + [rhs])
    return [pivots.get(k,0) for k in keep + [rhs]]


def source_word(charges):
    # Only row edges can have address one. Each row is connected.
    for z in range(1 << 9):
        word = sum(3 << (2*i) for i in bits(z))
        if {v for v in vertices if parity(word & sum(1 << j for j in used[v]))} == charges:
            return word
    raise AssertionError("incompatible row charges")


def comparisons():
    for mask_size in (1,2):
        for mask in combinations(range(9), mask_size):
            active = set(mask)
            assert any(not active & p for p in pieces)
            flips = {min(p - active) for p in pieces}
            adjusted = target ^ flips
            word = source_word(adjusted)
            assert (adjusted ^ target).isdisjoint(active)
            count = 0
            for j in range(5):
                initial = {18 + 2*k:0 for k in range(j)}
                ext = vertices-active
                available = [a for v in sorted(ext) for a in inc[v]
                             if a != used[v][-1] and a not in initial]
                assert len(available) == sum(3 - len(set(inc[v]) & initial.keys()) for v in ext)
                # Pin additional independent bits to the coherent adjustment.
                # The translations toggle only the reserved used bit.
                for loss in range(len(available)+1):
                    pins = initial | {a:word >> a & 1 for a in available[:loss]}
                    correct = project(active, adjusted, pins)
                    bad = project(active, target, pins)
                    assert not correct[-1] and bad[-1] == 1 << rhs
                    assert all(not (r >> rhs) for r in bad[:-1])
                    assert all((r ^ s) & ((1 << rhs)-1) == 0 for r,s in zip(correct,bad))
                    assert all(not parity(r & (word | (1 << rhs))) for r in correct)
                    count += 1
            counts["masks"] += 1
            counts["rank_comparisons"] += count


def profiles():
    for j in range(5):
        # A mask is constant on one local list precisely when its local
        # normal belongs to the span of the parity and any zero pin.
        allowed = []
        for v in range(9):
            coeff = sum(1 << (k//2) for k in used[v])
            pins = [1 << (k//2) for k in inc[v] if k % 2 == 0 and 18 <= k < 18 + 2*j]
            allowed.append((sum(1 << (k//2) for k in inc[v]),span([coeff]+pins)))
        masks = {m for m in range(1 << 18) if all(m & local in W for local,W in allowed)}
        assert masks == span([7,56,448])
        counts["mask_tests"] += 1 << 18


if __name__ == "__main__":
    bases()
    comparisons()
    profiles()
    print(dict(counts))
