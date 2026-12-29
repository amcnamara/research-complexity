"""Bit-parallel verification of the honest, shifted and single-use selectors."""

from collections import Counter
from itertools import chain, combinations, product

counts = Counter()


def digits(n, k):
    return tuple(map(int, f"{n:0{k}b}"))


def generate(D, r):
    m = (D - 1).bit_length() + 1
    h = (r - 1).bit_length() + 8
    assert h <= m and 2*r + 4 <= m
    src = range(4, 4+r)
    tgt = range(4+r, 4+2*r)
    good = []
    for a in product(range(2), repeat=m):
        b = a + a[:h]
        if all(len(set(b[j+1:j+h])) == 2 for j in tgt):
            good.append(a)
    assert len(good)*64 >= 63 * 2**m
    extra = (1,)*4 + tuple(i % 2 for i in range(m-4))
    assert extra in good
    labels = sorted(good[:D-1] + [extra])
    assert len(set(labels)) == D
    assert all(len(set(d)) == 2 for d in zip(*labels))
    return labels, src, tgt, h


def descriptions(a, tgt, h):
    honest = a + a[:h]
    yield honest, honest
    for j in tgt:
        shown = a[:j] + (1-a[j],) + (a[j],)*h + a[j+1:]
        intended = shown[:j] + (a[j],) + shown[j+1:]
        yield shown, intended


def columns(rows):
    return [sum(b << i for i, b in enumerate(col)) for col in zip(*rows)]


def check(D, r):
    labels, src, tgt, h = generate(D, r)
    k = len(labels[0]) + h
    traces = [(q, w, d) for q, a in enumerate(labels)
              for w, d in descriptions(a, tgt, h)]
    n = len(traces)
    # Precompute the actual terms of a single DAG. The zero positions
    # specify which physical outputs are required at each level.
    tests = [[] for _ in range(k)]
    decoder = [[] for _ in labels]
    for u, w, d in traces:
        zeros = ()
        for t, (b, want) in enumerate(zip(w, d)):
            if want:
                tests[t].append((u, zeros))
            if not b:
                zeros += (t,)
        decoder[u].append(zeros)

    def producer(t, supplies, width, one):
        out = 0
        for u, zeros in tests[t]:
            term = one & (-1 << (width*u))
            for j in zeros:
                term &= supplies[j]
            out |= term
        return out

    def decode(supplies, width, one):
        cumulative = 0
        for q, terms in enumerate(decoder):
            for zeros in terms:
                v = one
                for t in zeros:
                    v &= supplies[t]
                cumulative |= v
            assert cumulative == (1 << (width*(q+1))) - 1
        counts["cumulative truth entries"] += D * width * D

    # All descriptions against all descriptions. The equality checks
    # include the intended bits at the actual intervention sites.
    one = (1 << n) - 1
    supplies = [one ^ a for a in columns(w for _, w, _ in traces)]
    for t, intended in enumerate(columns(d for _, _, d in traces)):
        assert producer(t, supplies, r+1, one) == intended
    decode(supplies, r+1, one)
    counts["description slots"] += n
    counts["ordered pairs screened"] += n*n

    # Re-evaluate the physical positive formulas forward on all ranks.
    # Each trial changes only the earlier supply inside one later cone.
    one = (1 << D) - 1
    normal = columns(labels)
    for site in chain([None], product(src, tgt, range(2))):
        out = []
        changed = 0
        for t in range(k):
            local = out
            if site and t == site[1]:
                i, j, c = site
                local = out.copy()
                local[i] = one*c
            b = producer(t, local, 1, one)
            if site and t == site[1]:
                changed = b ^ normal[t]
                if c == 0:
                    assert changed == ((one ^ normal[i]) & normal[j])
                else:
                    assert not (changed & ((one ^ normal[i]) | normal[j]))
                # Genuine effects at interior ranks on both signs.
                assert any(32*q >= 3*D and 2*q < D and changed >> q & 1
                           for q in range(D))
                counts[f"effective force {c}"] += changed.bit_count()
                counts[f"unchanged force {c}"] += D - changed.bit_count()
            out.append(one ^ b)
        for q in range(D):
            record = tuple(1 - (x >> q & 1) for x in out)
            case = 0 if not (changed >> q & 1) else tgt.index(site[1]) + 1
            assert record == traces[q*(r+1)+case][1]
        decode(out, 1, one)
        counts["arc trials with honest"] += D
    counts["terms in built DAGs"] += sum(map(len, tests)) + len(traces)


def naive_spare():
    # Ordinary binary search with a spare last NOT on each rank.
    # A forced low branch bit sends the rest of the search to ones.
    # Check whether a single extra output could restore all ranks.
    for k in range(3, 12):
        for i, j in combinations(range(k), 2):
            for c in (0, 1):
                reachable = {}
                for q in range(1 << k):
                    w = digits(q, k)
                    val = 0
                    for t in range(k):
                        high = val << (k-t)
                        if t == j:
                            high += ((1-c)-w[i]) << (k-1-i)
                        val = 2*val + int(q >= high + (1 << (k-1-t)))
                    if w[i] == c and w[j] != c:
                        z = w[:j] + (c,) + (1-c,)*(k-1-j)
                        assert val == int("".join(map(str, z)), 2)
                        counts["spare changed ranks"] += 1
                    else:
                        assert val == q
                        counts["spare unchanged ranks"] += 1
                    reachable.setdefault(val, set()).add(q)
                assert max(map(len, reachable.values())) == 1 + 2**(k-1-j)
                if j < k-1:
                    assert any(len(group) > 2 for group in reachable.values())
                    counts["spare capacity violations"] += 1


def reviewed(D):
    k = (D-1).bit_length()
    one = (1 << D) - 1
    # Evaluate parent flags and true midpoint tests exactly, retaining
    # all ordinary forward uses when a NOT alone receives the copy.
    def level(t, parents):
        return tuple(v & (-1 << ((2*a+1) << (k-t-1)))
                     for a, v in enumerate(parents))

    def join(t, parents):
        val = 0
        for x in level(t, parents):
            val |= x
        return val

    def branch(parents, left, right):
        return tuple(p & sign for p in parents for sign in (left, right))

    for i, j, c in ((i, j, c) for i, j in combinations(range(k), 2)
                    for c in (0, 1)):
        parents = (one,)
        cone = (one,)
        for t in range(k):
            raw = join(t, parents)
            d = join(t, cone) if t == j else raw
            if t < j:
                local = one*c if t == i else one ^ d
                cone = branch(cone, local, join(t, cone))
            parents = branch(parents, one ^ d, raw)
        for q in range(D):
            w = digits(q, k)
            live = [a for a, p in enumerate(parents) if p >> q & 1]
            if w[i] == c and w[j] != c:
                if c:
                    assert not live
                    counts["reviewed lost all"] += 1
                else:
                    half = 1 << (k-1-j)
                    base = (q // (2*half))*2*half
                    assert live == [base+half-1, base+2*half-1]
                    counts["reviewed both"] += 1
            else:
                assert live == [q]
                counts["reviewed honest"] += 1


if __name__ == "__main__":
    naive_spare()
    for D in (5, 8, 9, 13, 16, 17, 53, 65, 128, 129):
        reviewed(D)
    for D, r in ((65, 1), (128, 1), (129, 2), (269, 3), (1025, 4)):
        check(D, r)
    for key, total in sorted(counts.items()):
        print(key, total)
