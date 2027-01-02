"""Exact simultaneous repair test. The pinned helper supplies incidence bases."""
from collections import Counter
from hashlib import sha256
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import sys

SOURCE = Path(__file__).resolve().parent.parent / "cc-marginal-coupling" / "faces.py"
assert sha256(SOURCE.read_bytes()).hexdigest() == (
    "22fd9158833d83c6b21704c9dce26f96c2be8988c823f8cd65258fb717594a33")
sys.path.insert(0, str(SOURCE.parent))
from faces import Basis, Grid, clique, g, pairs, total, trade  # noqa: E402


class Overlap(Grid):
    def unit(self, i, b):
        # Distinct signs and distinct filler pairs. The two variables can
        # occupy opposite parts of the hidden product's bipartition.
        return trade(self.ends[i, b][0], self.markers[i], *self.fill[2*i:2*i+2])


def signed_change(D, a, b, u, v):
    assert {u, v} <= D and D.isdisjoint((a, b))
    return {D: 1, (D - {u}) | {a}: -1, (D - {v}) | {b}: -1,
            (D - {u, v}) | {a, b}: 1}


def check():
    model = Overlap(5, [(1, 1)] * 2, markers=4)
    B = model.B
    K = B**6
    mass = sum(model.base.values())
    a, b, c, d = model.markers
    f, t, u, v = model.fill[:4]
    fixed = (c, d, f, u)
    initial = trade(*fixed)
    pos = [model.ends[i, 1][0] for i in range(2)]
    prod = trade(*pos, f, u)
    masks = {y: frozenset([pos[i] for i in range(2) if y[i]]
                          + model.fill[:5-sum(y)]) for y in model.cuts}
    all_edges = set(model.H)
    blocks = [
        ((0,), trade(c, a, f, t), {c, f, *model.ends[0, 0], *model.ends[0, 1]}),
        ((1,), trade(d, b, u, t), {d, u, *model.ends[1, 0], *model.ends[1, 1]}),
        ((0, 1), trade(b, a, f, u), {b, f, v, *model.ends[0, 0], *model.ends[0, 1]}),
    ]
    hidden_sets = []
    columns = {}
    pinned = {}
    made = 0
    for J, const, left in blocks:
        hidden = set(const)
        for i in J:
            for bit in range(2):
                hidden.update(model.unit(i, bit))
        if len(J) == 2:
            hidden.update(prod)
        assert all((i in left) != (j in left) for i, j in hidden)
        assert set(initial) - hidden
        hidden_sets.append(hidden)
        for pin in sorted({tuple(-1 if i in J else x[i] for i in range(2))
                           for x in model.cuts}):
            base = model.padded(pin)
            basis = Basis(base, len(all_edges) - 1 - len(J)*(len(J)+1)//2)
            pinned[pin] = {}
            for z, D in masks.items():
                if any(p == b0 == 1 for p, b0 in zip(pin, z)):
                    continue
                # The same column is used for every completion of this pin.
                T = total((1, const), *((-1, model.unit(i, 1)) for i in J if z[i]),
                          (int(len(J) == 2 and sum(z) == 2), prod))
                correction = total((-1, initial), (1, const),
                                   (4*K, T), (-4*K, clique(D)))
                P = total((1, base), (4*K, {D: 1}), (1, basis.represent(correction)))
                assert min(P.values()) > 0 and sum(P.values()) == mass
                assert P[D] >= 4*K
                assert set(P) - {D} <= set(base)
                readings = pairs(P)
                assert set(readings) == all_edges
                assert all(x == int(x) for x in readings.values())
                pinned[pin][z] = P, readings
                made += 1
    assert hidden_sets[0].isdisjoint(hidden_sets[1])
    assert set.union(*(all_edges - h for h in hidden_sets)) == all_edges
    assert all((all_edges-h) & (all_edges-j) for h, j in combinations(hidden_sets, 2))

    def encode(Z, mask):
        # Scaled inputs with matched cancellation bits at four shifted levels.
        words = {}
        for edge, entry in Z.items():
            assert entry == int(entry) and entry > 0
            # Negative units are subtracted using the other field.
            lo = int(entry) % 256
            assert lo in (0, 1, 255)
            neg = int(lo == 255)
            pad = mask * 2
            plus = int(entry) + neg
            assert plus & pad == neg & pad == 0
            words[edge] = (K*(plus | pad), K*(neg | pad))
            assert words[edge][0] - words[edge][1] == K * entry
        return words

    signed = comparisons = joint = largest = encodings = 0
    for x, cut in model.cuts.items():
        full = model.padded(x)
        for y, D in masks.items():
            if not D.isdisjoint(cut):
                continue
            Q = total((1, full), (-1, signed_change(D, *fixed)))
            target = pairs(Q)
            assert target == total((1, pairs(full)), (-1, initial))
            assert sum(Q.values()) == mass and Q[D] == -1
            assert sum(w*g(len(S & cut)) for S, w in Q.items()) == -1
            signed += 1
            shared = total((K, Q))
            # Each block uses the identical KQ, including its negative coordinate.
            for (J, _, _), hidden in zip(blocks, hidden_sets):
                pin = tuple(-1 if i in J else x[i] for i in range(2))
                visible = all_edges - hidden
                local = {z: pair for z, pair in pinned[pin].items()
                         if all(z[i] == y[i] for i in range(2) if i not in J)}
                winners = [z for z in local if len(masks[z] & cut) == 1]
                comparisons += len(winners)
                for z, (P, Z) in local.items():
                    assert all(Z[e] == target[e] for e in visible)
                    if z in winners:
                        assert all(1 <= len(A & cut) <= 2 for A in P)
                Py, Zy = local[y]
                lists = [Counter(seq) for n in range(4)
                         for seq in combinations_with_replacement(winners, n)]
                if winners:
                    # Maximal allowed list size, represented by multiplicities.
                    lists.append(Counter({winners[-1]: B**3}))
                for chosen in lists:
                    n = sum(chosen.values())
                    terms = [(w, local[z][0]) for z, w in chosen.items()]
                    R = total((K+n-1, Q), (1, Py), *((-w, P) for w, P in terms))
                    assert R[D] >= 2*K and min(R.values()) > 0
                    assert sum(R.values()) == K*mass
                    ZR = pairs(R)
                    assert all(value == int(value) and 0 < value <= K*mass
                               for value in ZR.values())
                    assert all(ZR[e] == K*target[e] for e in visible)
                    # Reassemble the full measure. Coefficients in the public
                    # affine combination have sum K+n-1 even with a translation.
                    out = total((K, R), *((K*w, P) for w, P in terms), (-K, Py))
                    assert out == total((K+n-1, shared))
                    assert K + sum(w for w, _ in terms) - 1 == K+n-1
                    joint += 1
                    largest += (n == B**3)
                    for fill in (0, 5, 10, 15):
                        fields = encode(target, fill)
                        for value in (ZR, {e: K*Zy[e] for e in visible}):
                            assert all(fields[e][0] - fields[e][1] == value[e]
                                       for e in visible)
                        encodings += 1
            columns[x, y] = shared
    assert len(columns) == 9
    print("signed laws, common columns, comparisons", signed, made, comparisons)
    print("joint repairs, maximal lists, cancellation patterns", joint, largest, encodings)


if __name__ == "__main__":
    check()
