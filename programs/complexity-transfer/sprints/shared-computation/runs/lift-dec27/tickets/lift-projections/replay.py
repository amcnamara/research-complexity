"""Structural finite checks for proof.md. No external packages or search for proofs.
Use only the published construction's private witnesses and signed coordinate images.
"""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import sys

sys.dont_write_bytecode = True
programs = Path(__file__).resolve().parents[7]
prior = (programs / "guaranteed-existence/sprints/proofs-and-total-search/"
         "runs/total-dec25/tickets/ge-surplus-minimal")
sys.path.insert(0, str(prior))
from minimal import Family, Guard, literal  # noqa: E402


def words(length):
    return product((0, 1), repeat=length)


def block_projection():
    # Three triples and a free bit, then swap the nine constrained
    # addresses with another nine free positions. Keep the free factor symbolic.
    r, d = 3, 3
    width = r*d
    n = 2*width+1
    for vectors, s in [({(0, 0, 0)}, 0), ({(0, 0, 0), (1, 1, 1)}, 1)]:
        def parity(x):
            return tuple(sum(x[j:j+d]) % 2 for j in range(0, width, d))
        active = [x for x in words(width) if parity(x) in vectors]
        size = len(active) << (n-width)
        assert size == (1 << (n-r))*len(vectors)
        t = d*(s+1)-1
        counts = {}
        for j in range(t+2):
            for mask in combinations(range(width), j):
                counts[mask] = Counter(tuple(x[i] for i in mask) for x in active)
        checks = 0
        for j in range(t+1):
            for subset in combinations(range(n), j):
                for off in (0, width):
                    fixed = tuple(i-off for i in subset if off <= i < off+width)
                    m = counts[fixed]
                    assert len(m) == 1 << len(fixed)
                    assert {c << (n-width-j+len(fixed)) for c in m.values()} == {size >> j}
                checks += 1
        # The bound need not extend by one bit. Expose s+1 complete blocks.
        first = tuple(range(t+1))
        assert len(counts[first]) < 1 << (t+1)
        assert first[-1] < width  # these same coordinates are free after the swap
        print("projections", n, "rows per domain", size, "order", t, "subsets", checks)


def predictions():
    # Every address and every table, including mixed constant and varying cells.
    for d in (1, 3, 5):
        total = direct = parity = 0
        for tables in product(tuple(words(2)), repeat=d):
            constants = [i for i, b in enumerate(tables) if b[0] == b[1]]
            for x in words(d):
                total += 1
                z = [b[a] for a, b in zip(x, tables)]
                if constants:
                    predicted = tables[constants[0]][0]
                else:
                    # A bijective table has address b[0] for output zero.
                    predicted = (sum(x) + sum(b[0] for b in tables)) % 2
                if len(set(z)) == 1:
                    assert predicted == z[0]
                if predicted == z[0]:
                    continue
                if constants:
                    j = constants[0]
                    direct += 1
                else:
                    y = tuple(b.index(z[0]) for b in tables)
                    lo, hi = 0, d
                    while hi-lo > 1:
                        assert (sum(x[lo:hi]) ^ sum(y[lo:hi])) & 1
                        m = (lo+hi)//2
                        if (sum(x[lo:m]) ^ sum(y[lo:m])) & 1:
                            hi = m
                        else:
                            lo = m
                    j = lo
                    parity += 1
                assert j != 0 and z[j] != z[0]
        print("block", d, "pairs", total, "mismatches by constant / parity", direct, parity)
    # Even length would fail with two identity tables.
    assert sum((0, 0)) % 2 == sum((1, 1)) % 2


def events():
    # Check the three clauses for each conjunction gate on all values.
    for p, u, w in words(3):
        clauses = (not u or not w or p, u or not p, w or not p)
        assert all(clauses) == (p == (u and w))
    # Two vertices, opposite charges, two common arcs and one dummy at each.
    # Evaluate every event against every pair. No inference from a chosen output.
    tested = 0
    for x in words(2):
        for y in words(4):
            actual = sum(y[2*i+x[i]] for i in range(2)) % 2
            failures = []
            for vertex, string, pattern in product((0, 1), words(3), words(3)):
                if sum(pattern[:2]) % 2 == vertex:
                    continue
                select = (*x, 0) == string
                data = (y[string[0]], y[2+string[1]], 0) == pattern
                if select and data:
                    failures.append(vertex)
                tested += 1
            assert failures == [1-actual]
    print("small two-party event comparisons", tested)


def switches():
    # Independently verify every output chosen by the switch cases against
    # the complete signed violation list of the pinned constructor.
    raw = [(2*i-1, 4*j-2) for i, j in words(2)]
    guard = Guard(raw)
    assert guard.N == 13
    count = 0
    for word in words(guard.N):
        bit = (0, *word)
        a, b, h = (bit[v] for v in (guard.a, guard.b, guard.h))
        jumps = [bit[v] for v in guard.ys]
        jumps.append(1-jumps[0])
        i = next(j for j in range(4) if jumps[j] != jumps[j+1])
        e = 2*jumps[i]-1
        g = bit[guard.gs[i]]
        if a == b == 0:
            key = ("zero",)
        elif a and not b:
            if not g:
                key = ("select", i, e)
            else:
                miss = [t for t in raw[i] if bit[abs(t)] != (t > 0)]
                key = ("test", i, miss[0]) if miss else ("main", i)
        elif not a:
            f = 2*g-1
            key = ("spoke", i, f) if g != h else ("same", i, e, f)
        elif not h:
            key = ("spoke", i, 1) if g else ("select", i, e)
        else:
            source = 2*bit[1]+bit[2]
            key = ("main", source) if bit[guard.gs[source]] else ("spoke", source, -1)
        assert all(bit[abs(t)] == (t > 0) for t in guard.sources[key])
        count += 1
    chains = 0
    for length in range(2, 14):
        for middle in words(length-2):
            tests = (1, *middle, 0)
            j = length-1
            while not tests[j-1]:
                j -= 1
            assert tests[j-1:j+1] == (1, 0)
            chains += 1
    print("switch cases", count, "backward chain cases", chains)


def regularization(base, r, d):
    # Source clauses are represented by the signed tests in a violation.
    # Centers 1..r precede all leaves, as in the proof.
    centers = [0, *range(1, r+1)]
    raw = list(base)
    for i in range(1, r+1):
        for _ in range(d-1):
            j = len(centers)
            centers.append(i)
            raw.extend([(i, -j), (-i, j)])
    f = Family(raw)
    assert f.size == 435*len(raw)+60*sum(map(len, raw))-15*d*r
    f.witnesses()
    # Index one beyond r represents constant one in the composed map.
    centers.append(r+1)
    composed = [0] + [literal(centers, v) for v in f.image[1:]]
    slots = [aux[0] for key, (_, _, aux) in f.groups.items() if key[0] == "test"][:d*r]
    assert len(set(slots)) == d*r and min(slots) > d*r
    assert all(abs(composed[i]) == r+1 for i in slots)
    permutation = list(range(f.size+1))
    for j, v in enumerate(slots, 1):
        permutation[j], permutation[v] = v, j
    assert all(permutation[w] == j for j, w in enumerate(permutation))
    # Pull every final label back symbolically, including the equality clauses.
    seen = Counter()
    for triple in f.final:
        image = {literal(composed, test) for test in triple}
        if -(r+1) in image or any(-v in image for v in image):
            continue
        seen[frozenset(image - {r+1})] += 1
    assert seen == Counter(map(frozenset, base))
    print("all private witnesses", len(f.final), "swaps", len(slots),
          "surviving labels", sum(seen.values()), "price at strength >=3", 8*len(f.final))


if __name__ == "__main__":
    block_projection()
    predictions()
    events()
    switches()
    regularization([(1, 2), (1, -2), (-1, 2), (-1, -2)], 2, 3)
    regularization([(1, 2, 3), (1, 2, -3), (1, -2), (-1, 2), (-1, -2), (4, 5)], 5, 1)
