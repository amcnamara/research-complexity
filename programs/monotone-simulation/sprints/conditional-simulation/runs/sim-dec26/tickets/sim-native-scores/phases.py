"""Exact checks for the comparison construction and its probability proof."""
from collections import Counter
from itertools import combinations, product
from math import comb, prod
from random import Random


# A small four-part incidence system. Each vertex has three incidences.
rows = [(p, j) for p in range(3) for j in range(3)]
edges = [sum(1 << (3*i+(p+(i//2)*j) % 3) for i in range(4)) for p, j in rows]
signs = range(1 << 12)


def indices(mask):
    return tuple(i for i in range(mask.bit_length()) if mask >> i & 1)


def product_mask(z):
    return sum(((z & edge).bit_count() % 2) << i for i, edge in enumerate(edges))


def colors(active):
    red = 0
    todo = set(active)
    while todo:
        for i in sorted(todo):
            free = edges[i]
            for j in todo - {i}:
                free &= ~edges[j]
            if free.bit_count() >= 2:
                red |= free & -free
                todo.remove(i)
                break
        else:
            return None
    return red


def conditioned():
    masks = [product_mask(z) for z in signs]
    tested = 0
    for size in range(4):
        for active in combinations(range(len(edges)), size):
            red = colors(active)
            assert red is not None
            for color in (red, 4095 ^ red):
                mask = sum(1 << i for i in active)
                atoms = Counter((p & mask, z & color) for z, p in enumerate(masks))
                assert len(atoms) == 1 << (size+color.bit_count())
                assert len(set(atoms.values())) == 1
            tested += 1

    # A four-row square can defeat both the leaf test and independence.
    square = next(t for t in combinations(range(9), 4) if colors(t) is None)
    assert all(sum(m >> i & 1 for i in square) % 2 == 0 for m in masks)
    # The thinning expansion, using arbitrary signs and dyadic probabilities.
    coeff = [1, -2, 0, 4, -3, 2, -2, 1, 0]
    subsets = []
    for m in range(1 << 9):
        p = prod(abs(x) if m >> i & 1 else 4-abs(x) for i, x in enumerate(coeff))
        if p:
            subsets.append((m, p << m.bit_count()))
    target = sum((x < 0) << i for i, x in enumerate(coeff))
    for m in masks:
        left = prod(4+x*(-1)**(m >> i & 1) for i, x in enumerate(coeff))
        assert left == sum(p for subset, p in subsets if not (subset & (m ^ target)))
    return tested, square, len(masks)


# Compile comparisons on sorted threshold indices, recording every unused output.
lengths = [12]*3 + [3]*9 + [32]*24
offset = [sum(lengths[:i]) for i in range(len(lengths))]
P = sum(lengths)


def circuit():
    operations = []
    live = set(range(P))

    def gate(inputs, need_or):
        x = inputs[0]
        for y in inputs[1:]:
            live.remove(x)
            live.remove(y)
            opslot = P+2*len(operations)
            operations.append((x, y))
            live.update([opslot, opslot+1])
            x = opslot+int(need_or)
        return x

    outputs = []
    used = Counter()
    for i, (p, j) in enumerate(rows):
        terms = []
        for signs_mask in range(16):
            if signs_mask.bit_count() % 2 == 0:
                continue
            term = []
            for slot, vertex in enumerate(indices(edges[i])):
                block = 12+2*vertex+((signs_mask >> slot) & 1)
                term.append(offset[block]+9+used[block])
                used[block] += 1
            terms.append(gate(term, False))
        a = gate(terms, True)
        g = gate([offset[3+i]+1, a, offset[p]+4+j], True)
        outputs.append(g)
    assert len(used) == 24 and set(used.values()) == {12}
    assert len(live) == P and set(outputs) <= live
    assert len(operations) == 9*(4*8+1)
    positions = sorted(live)*2

    def evaluate(counts):
        bits = []
        for size, u in zip(lengths, counts):
            assert 0 <= u <= size
            bits.extend([1]*u+[0]*(size-u))
        for x, y in operations:
            bits.extend([bits[x] & bits[y], bits[x] | bits[y]])
        out = bytes(bits[x] for x in positions)
        assert sum(out) == 2*sum(counts)
        return out, [bits[x] for x in outputs]

    return evaluate


def wiring():
    evaluate = circuit()
    rng = Random(812)
    # Off-promise paths on the count cube, with every individual insertion.
    changes = 0
    for _ in range(4):
        counts = [0]*len(lengths)
        path = [i for i, size in enumerate(lengths) for _ in range(size)]
        rng.shuffle(path)
        prev = evaluate(counts)[0]
        for i in path:
            counts[i] += 1
            out, _ = evaluate(counts)
            assert all(x <= y for x, y in zip(prev, out))
            assert sum(x != y for x, y in zip(prev, out)) == 2
            prev = out
            changes += 1
    # All assignments of the twelve vertex signs at each of three shifts.
    cases = pivots = 0
    for shift in range(3):
        J = [(i+shift) % 3 for i in range(3)]
        for z in signs:
            H = product_mask(z)
            counts = [5+j for j in J]
            for i, (p, j) in enumerate(rows):
                low = (H >> i & 1) ^ int(J[p] == j)
                counts.append(1 if low else 2)
            for i in range(12):
                counts.extend([8, 24] if z >> i & 1 else [24, 8])
            assert all(evaluate(counts)[1])
            p = shift
            counts[p] -= 1
            bad = [i for i, x in enumerate(evaluate(counts)[1]) if not x]
            target = 3*p+J[p]
            assert bad == ([] if H >> target & 1 else [target])
            cases += 1
            pivots += bool(bad)
    assert 2*pivots == cases
    return changes, cases, pivots


def two_blocks(n, ds):
    """Integer likelihood ratios for mirrored bands. Lengths up to half."""
    prior = sum(comb(n, n//2+d) for d in ds)
    nums = []
    for l in range(0, n//2+1, n//32):
        parts = []
        for u in range(l+1):
            r = sum(comb(n-l, n//2+d-u) for d in ds)
            parts.append(r << l)
        nums.append((l, list(zip(parts, reversed(parts)))))
    cases = 0
    for l, left in nums:
        for m, right in nums:
            if l+m > n//2:
                continue
            bound = 2*(prior**2 * (n+8*(l+m)))**2
            for a, b in left:
                for c, d in right:
                    assert n*n*((a*d)**2+(b*c)**2) <= bound
                    cases += 1
    return cases


if __name__ == "__main__":
    print("small row sets, adverse square, thinning cases", conditioned())
    print("insertions, selected ranks, left breaks", wiring())
    print("paired band patterns", two_blocks(256, [1, 2]))
