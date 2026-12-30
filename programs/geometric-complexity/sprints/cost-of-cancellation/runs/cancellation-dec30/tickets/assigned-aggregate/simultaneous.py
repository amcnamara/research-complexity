"""Exact checks for the address adjustments in (26)–(30), t=q=4, m=2.

Use checks.Graph for the comparisons after column parities. The first
four raw coordinates are data. Marker inputs are two left column parities,
four right group parities, three address bits, then the scale. The other
raw coordinates are unused. Evaluate each address adjustment separately
with the same labels. These are the derivatives for flagged minus unflagged
continuations by the unit address property.
"""

from collections import Counter
from fractions import Fraction as Q
from functools import reduce
from itertools import product
from random import Random

from checks import Form, Graph, P, RAW, X, total, unit, x0


TAU = 32
GROUPS = range(2)
DEST = range(16)
WORDS = range(512)


def compress(left, right):
    bits = [sum((left >> (2*i+a)) & 1 for i in range(4)) % 2 for a in range(2)]
    bits += [((right >> (4*k+c)) ^ (right >> (4*k+2+c))) & 1
             for k in GROUPS for c in range(2)]
    return sum(x << i for i, x in enumerate(bits)) + ((left & 7) << 6)


def flip(i):
    if i < 8:
        return (1 << (i % 2)) ^ (((1 << i) & 7) << 6)
    return 1 << (2 + 2*((i-8)//4) + i % 2)


def check_classes():
    seen = Counter()
    for left, right in product(range(256), repeat=2):
        w = compress(left, right)
        seen[w] += 1
        # Linear parity map. Verify each bank's transitions on its
        # whole domain, fixing the other independent bank to zero.
        if not right:
            for i in range(8):
                assert compress(left ^ (1 << i), 0) == w ^ flip(i)
        if not left:
            for i in range(8):
                assert compress(0, right ^ (1 << i)) == w ^ flip(8+i)
    assert seen == Counter({w: 128 for w in WORDS})


def chi(w, k, h):
    return 1 - 2*(((w >> (h//2)) ^ (w >> (2+2*k+h%2))) & 1)


def adjustments():
    circuit = Graph()
    level = unit(13)
    address = total((1 << i)*unit(10+i) for i in range(3))
    markers = {(k, h): level-2*circuit.absolute(unit(4+h//2)-unit(6+2*k+h%2))
               for k, h in product(GROUPS, X)}
    low = reduce(circuit.low, map(circuit.absolute, markers.values()))
    high = reduce(circuit.high, (circuit.absolute(unit(h)) for h in X))
    limit = circuit.pos(low-high)

    def clamp(signal):
        return circuit.high((-1)*limit, circuit.low(signal, limit))

    labels = {}
    local, remote = [], []
    for k in GROUPS:
        sums = [Form() for _ in range(3)]
        for h in X:
            q = markers[k, h]
            offset = circuit.pos(q)
            for i in range(3):
                data = circuit.pos(unit(h)+(i+1)*q)
                labels[k, h, i] = next(iter(data))
                sums[i] += data - (i+1)*offset
        local.append(clamp(sums[0]-sums[1]))
        remote.append(clamp(sums[0]+sums[1]-2*sums[2]))

    outputs = [local[p//8] for p in DEST]
    for j in range(8):
        q = Q(1, 3)*level - circuit.absolute(address-j*level)
        for k in GROUPS:
            outputs[8*(1-k)+j] += TAU*(circuit.pos(remote[k]+q)-circuit.pos(q))
    assert len(circuit.gaps) == 16*4 + 7 + 5*8
    return circuit, labels, outputs


def responses():
    circuit, labels, outputs = adjustments()
    active, incoming = {}, {}
    for w in WORDS:
        raw = x0 + [P*((w >> i) & 1) for i in range(9)] + [P] + [0]*(len(RAW)-14)
        for p in DEST:
            circuit.output = outputs[p]
            # No compensated raw prices enter the adjustment subgraph.
            val, grad, used, adj, signs, rows = circuit.evaluate(raw, 4, 1, (0, 0) if p == 0 else None)
            assert not val and not grad
            if p == 0:
                active[w] = used
                for (k, h, i), g in labels.items():
                    assert signs[g] == chi(w, k, h)
                    assert rows[g] == chi(w, k, h)*unit(h)
                # At this fixed X every other nonzero data slope
                # belongs to a helper whose sign stays fixed.
                if not w:
                    other = set(rows) - set(labels.values())
                    first = signs
                else:
                    assert set(rows) - set(labels.values()) == other
                    assert all(signs[g] == first[g] for g in other)
            assert active[w] == used
            incoming[w, p] = {}
            for (k, h, i), g in labels.items():
                local = int(k == p//8)
                remote = TAU*int(p == 8*(1-k)+(w >> 6))
                assert adj[g] == (local+remote, -local+remote, -2*remote)[i]
                incoming[w, p][g] = int(adj[g])

    def slot(o, w, p, g):
        return incoming[w, p][g] if active[w][g] != active[o][g] else 0

    for o, p, h in product(WORDS, DEST, X):
        i, j = (p % 8)//2, 2*(p//8) + p%2
        a = o ^ flip(2*i+h//2)
        c = o ^ flip(8+2*j+h%2)
        for (k, h0, pos), g in labels.items():
            val = slot(o, o ^ a ^ c, p, g) - slot(o, a, p, g) - slot(o, c, p, g)
            assert val == ((-2, 2, 0)[pos] if k == p//8 and h == h0 else 0)

    rng = Random(270)
    for _ in range(24):
        raw = [rng.randrange(-2*P, 2*P) for _ in RAW]
        for output in outputs:
            circuit.output = output
            assert circuit.evaluate(raw, 4, -1)[:2] == (0, {})
    print(len(circuit.gaps), "maxima after the 10 parity comparisons,",
          len(WORDS)*16*4*len(labels), "scalar calibrations checked")


def check_rank():
    # Distinct right masks each have weight two. The character basis
    # underlying (30) is orthogonal by independence of the nine bits.
    basis = {(1 << (h//2)) | (1 << (2+2*k+h%2)) | (j << 6)
             for k, h, j in product(GROUPS, X, range(8))}
    assert len(basis) == 64
    for choices in product(((1, 1), (-1, 1), (0, 2)), repeat=2):
        matrix = []
        for k, j in product(GROUPS, range(8)):
            alpha, beta = choices[k]
            matrix.append([alpha*(p//8 == k)+TAU*beta*(p == 8*(1-k)+j) for p in DEST])
        for i in DEST:
            pivot = next(j for j in range(i, 16) if matrix[j][i])
            matrix[i], matrix[pivot] = matrix[pivot], matrix[i]
            for j in range(i+1, 16):
                c = Q(matrix[j][i], matrix[i][i])
                matrix[j] = [x-c*y for x, y in zip(matrix[j], matrix[i])]
    print("All 9 possible union matrices per data column have rank 16")


if __name__ == "__main__":
    check_classes()
    responses()
    check_rank()
