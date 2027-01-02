"""Integer replay for guard.md and projection.md. Exact counts throughout."""

from collections import Counter
from itertools import combinations, product, permutations
from math import comb

R0 = 3
K = 3*R0
labels = list(range(K))
pairs = list(combinations(labels, 2))
d = len(pairs)
R = 3*d+2*R0+1
register = {p: tuple(range(K+5*j, K+5*j+5)) for j, p in enumerate(pairs)}
bits = {i: {i: 1} for i in labels}
for p, cells in register.items():
    for j, c in enumerate(cells[:4]):
        bits[c] = dict(zip(p, divmod(j, 2)))
dummy = tuple(range(K+5*d, K+5*d+R0))
yes, no = dummy[-1]+1, dummy[-1]+2
anchor = tuple(range(no+1, no+1+K*R0))
pads = tuple(range(anchor[-1]+1, anchor[-1]+1+2*d))
assert pads[-1] < 3*R
b = R0+d


def pair(i, j):
    return (i, j) if i < j else (j, i)


def compatible(i, j):
    return all(bits[j].get(k, v) == v for k, v in bits[i].items())


def background():
    # Sparse off-guard pattern weights before the signed adjustment.
    out = {(): 1+comb(b-1, 2)}
    out.update({(i,): 1 for i in bits})
    out.update({e: 1 for e in combinations(sorted(bits), 2) if compatible(*e)})
    return out


def active(mask):
    return sorted(list(mask)+[cells[2*int(i in mask)+int(j in mask)]
                              for (i, j), cells in register.items()])


def projected_law(law, base):
    # No hidden information is used in encode(). This is a witness check.
    total = sum(law.values())
    off = Counter({w: weight*total for w, weight in base.items()})
    for mask, weight in law.items():
        w = active(mask)
        assert len(w) == b
        off[()] -= comb(b-1, 2)*weight
        for i in w:
            off[i,] += (b-2)*weight
        for e in combinations(w, 2):
            assert e in base
            off[e] -= weight
    assert min(off.values()) >= 0 and sum(off.values()) == (sum(base.values())-1)*total
    for mask, weight in law.items():
        off[tuple(active(mask))] += weight
    return off


def core(law):
    """Moments of completed choices, with the common multiplier r(r-1)."""
    h, z = Counter(), Counter()
    scale = R0*(R0-1)
    for word, p in law.items():
        a = set(word)
        count = R0-len(a.intersection(labels))
        for cells in register.values():
            if a.isdisjoint(cells):
                a.add(cells[4])
        assert len(a) == b-count
        for i in a:
            h[i] += p*scale
            if count:
                for j in dummy:
                    z[i, j] += p*count*(R0-1)
        for e in combinations(sorted(a), 2):
            z[e] += p*scale
        for i in dummy:
            h[i] += p*count*(R0-1)
        for e in combinations(dummy, 2):
            z[e] += p*count*(count-1)
    return h, z


def old_input(law):
    y = Counter()
    for mask, mass in law.items():
        for e in combinations(sorted(mask), 2):
            y[e] += mass
    return y


def encode(P, Q, baseline, M):
    Y = {e: P[e]-Q[e] for e in pairs}
    if min(Y.values()) < 0:
        return "negative"
    H = 2*sum(Y.values())
    if H == 0:
        return "zero"
    incident = [sum(x for e, x in Y.items() if i in e) for i in labels]
    on = Counter({i: R0*incident[i] for i in labels})
    for e, cells in register.items():
        i, j = e
        both = R0*(R0-1)*Y[e]
        for idx, v in enumerate((H-on[i]-on[j]+both, on[j]-both, on[i]-both, both)):
            on[cells[idx]] = v
    if min(on.values()) < 0:
        return "cell"
    scale = R0*(R0-1)
    W = scale*M*H*H
    h, z = Counter(), Counter()
    ch, cz = baseline
    for i in range(yes):
        h[i] = ch[i]*H*H
        z[i, yes] = scale*on[i]*H
        z[i, no] = h[i]-z[i, yes]
    for e, v in cz.items():
        z[e] = v*H*H
    h[yes], h[no] = scale*H*H, W-scale*H*H
    for x in anchor:
        p, i = divmod(x-anchor[0], K)
        h[x] = W*incident[i]//H
        for y in range(no+1):
            z[y, x] = h[y]*incident[i]//H
        for y in anchor:
            q, j = divmod(y-anchor[0], K)
            if p < q and i != j:
                z[x, y] = W*Y[pair(i, j)]//H
    for x in pads:
        h[x] = W
        for y in range(x):
            z[y, x] = h[y]
    assert min(z.values()) >= 0 and sum(h.values()) == R*W
    degree = Counter()
    for (i, j), v in z.items():
        degree[i] += v
        degree[j] += v
    assert all(degree[i] == (R-1)*h[i] for i in range(3*R))
    assert sum(z.values()) == W*comb(R, 2)
    for i, j in combinations(sorted(bits), 2):
        if not compatible(i, j):
            assert z[i, j] == 0
    for i in range(yes):
        assert H*z[i, yes] == h[yes]*on[i]
    # Every old cut is preserved on the independent ordered copy.
    for word in product((0, 1), repeat=K):
        J = [i for i in labels if word[i]]
        S = [x for x in anchor if (x-anchor[0]) % K in J]
        new = W-sum(h[x] for x in S)+sum(z[e] for e in combinations(S, 2))
        old = H-sum(on[i] for i in J)+scale*sum(Y[e] for e in combinations(J, 2))
        assert new*H == old*W
    return W, h, z
def cut(h, z, weight, s):
    return weight-sum(h[i] for i in s)+sum(z[e] for e in combinations(sorted(s), 2))


def guarded_states(law):
    """Check all prefixes in this witness, keeping the pair groups intact."""
    triple = Counter()
    tests = 0
    for length in range(R0-1):
        for prefix in combinations(labels, length):
            words = [(set(active(m)).difference(prefix), w)
                     for m, w in law.items() if set(prefix) <= m]
            if not words:
                continue
            remaining = [i for i in labels if i not in prefix]
            h, z = Counter(), Counter()
            mass = sum(w for _, w in words)
            for a, w in words:
                for i in a:
                    h[i] += w
                for e in combinations(sorted(a), 2):
                    z[e] += w
            assert sum(h[i] for i in remaining) == (R0-length)*mass
            for i, j in combinations(remaining, 2):
                cells = register[i, j]
                assert h[cells[3]] == z[i, j]
                for G in (cells, (i, cells[0], cells[1]), (j, cells[0], cells[2])):
                    assert sum(h[x] for x in G) == mass
                    assert all(z[pair(x, y)] == 0 for x, y in combinations(G, 2))
                    for y in h:
                        if y not in G:
                            assert sum(z[pair(x, y)] for x in G) == h[y]
            for i, j, k in permutations(remaining, 3):
                ij, ik, jk = [register[pair(*p)][3] for p in ((i, j), (i, k), (j, k))]
                v = z[pair(i, jk)]
                assert v == z[pair(j, ik)] == z[pair(k, ij)] == z[pair(ij, ik)]
                if not length:
                    triple[i, j, k] = v
            for i in remaining:
                if not h[i]:
                    continue
                others = [j for j in remaining if j != i]
                cells = register[pair(i, others[0])]
                complement = [c for c in cells[:4] if bits[c][i] == 0]
                for word in product((0, 1), repeat=len(others)):
                    J = [j for j, bit in zip(others, word) if bit]
                    L = complement+[register[pair(i, j)][3] for j in J]
                    child = h[i]-sum(z[pair(i, j)] for j in J)
                    child += sum(z[pair(i, register[e][3])] for e in combinations(J, 2))
                    assert child == cut(h, z, mass, L) >= 0
                    tests += 1
    return tests, triple


def block(delta):
    # The strict value of delta is one unit at precision 2^-80.
    den = 2**80
    mass = 8*den*comb(R0, 2)*R0*(K-R0)*comb(K-R0, 2)
    aa = mass//2-delta*mass//(8*den)
    ab = 3*(R0-1)*mass//2-2*aa
    bb = comb(R0, 2)*mass-aa-ab
    return Counter({(i, j): aa//comb(R0, 2) if j < R0 else
                    bb//comb(K-R0, 2) if i >= R0 else ab//(R0*(K-R0)) for i, j in pairs})


if __name__ == "__main__":
    base = background()
    M = sum(base.values())
    baseline = core(base)
    laws = [{frozenset(2*i+x for i, x in enumerate(row)): 1
             for row in product((0, 1), repeat=3) if sum(row) % 2 == parity}
            for parity in (0, 1)]
    observed = []
    triples = []
    tests = 0
    for law in laws:
        total = sum(law.values())
        h, z = core(projected_law(law, base))
        assert h == Counter({i: v*total for i, v in baseline[0].items()})
        assert z == Counter({e: v*total for e, v in baseline[1].items()})
        observed.append(encode(old_input(law), Counter(), baseline, M))
        checks, tensor = guarded_states(law)
        tests += checks
        triples.append(tensor)
    assert observed[0] == observed[1] and triples[0] != triples[1]
    mixing = {**laws[0], **laws[1]}
    checks, tensor = guarded_states(mixing)
    assert tensor == triples[0]+triples[1]
    tests += checks
    cancel = Counter({e: (1 << 130)+i for i, e in enumerate(pairs)})
    assert encode(cancel, cancel, baseline, M) == "zero"
    assert encode(cancel, cancel+Counter({pairs[0]: 1}), baseline, M) == "negative"
    assert encode(Counter({pairs[0]: 1}), Counter(), baseline, M) == "cell"
    for delta in (0, 1):
        y = block(delta)
        out = encode(y+cancel, cancel, baseline, M)
        assert out == encode(y, Counter(), baseline, M)
        W, h, z = out
        S = [x for x in anchor if (x-anchor[0]) % K < R0]
        assert (8 << 80)*cut(h, z, W, S) == -delta*W
    print(len(base), "sparse patterns,", R, "physical slots,", tests, "pivot cut tests")
    print("Equal observations, different triples, split pooling, signed and strict checks passed")
