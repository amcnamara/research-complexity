"""Exact controls for the transverse incidence and conservation argument."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random


def moment_checks():
    tested = 0
    for b in range(1, 8):
        for n in range(b+1):
            for weight in (F(1, 2), F(1), F(4)):
                mean = (weight*n+b-n)/b
                for a in range(b+1):
                    samples = list(combinations(range(b), a))
                    lhs = sum(weight**sum(i < n for i in S) for S in samples)
                    assert lhs <= len(samples)*mean**a
                    tested += 1
    return tested


# Four rows, four columns, two strips. Vary the permutations of the
# second index in each strip by a cyclic shift.
rows = [{4*p+q for q in range(4)} for p in range(4)]
chunks = [{4*(2*d+t)+q for t in range(2)}
          for d in range(2) for q in range(4)]
variants = [(p, j, [4*d+(p+j*(d+1)) % 4 for d in range(2)])
            for p in range(4) for j in range(2)]


def wire(x):
    # Scaled ranks 2,3 on four bits and 1,2 on two bits.
    rc = [len(S & x) for S in rows]
    cc = [len(S & x) for S in chunks]
    out = [flag for c in rc for flag in (c >= 1, c >= 4)]
    out += [i in x for i in range(16, 24)]
    required = []
    for i, (p, j, Q) in enumerate(variants):
        flag = rc[p] >= 2+j
        for other in [cc[q] >= 1+j for q in Q] + [16+i in x]:
            out.append(flag and other)
            flag |= other
        required.append(flag)
    all_outputs = out+required
    assert len(all_outputs) == 48 and sum(all_outputs) == 2*len(x)
    return all_outputs


def check_edges(rng):
    # Check all elementary changes along independently sampled chains,
    # in particular the overlap of a horizontal and a vertical input.
    tested = 0
    for _ in range(500):
        indices = list(range(24))
        rng.shuffle(indices)
        x = set()
        old = wire(x)
        for i in indices:
            x.add(i)
            new = wire(x)
            assert all(a <= b for a, b in zip(old, new))
            assert sum(a != b for a, b in zip(old, new)) == 2
            old = new
            tested += 1
    return tested


def charge(rng):
    # For each family choose the original zeros. For a certificate use
    # all zeros in its row plus an arbitrary subset of the chunk zeros.
    # This tests the upper charge without requiring an active rank.
    count = 0
    for choice in product((-1, 0, 1), repeat=4):
        U = [p for p in range(4) if choice[p] >= 0]
        A = [2*p+choice[p] for p in U]
        sets = [set().union(*(chunks[q] for q in variants[i][2])) for i in A]
        assert all(all(len(S & R) == 1 for R in rows) for S in sets)
        for _ in range(64):
            zeros = {i for i in range(16) if rng.randrange(2)}
            n = rng.randrange(1, 9)
            B = [set() for _ in range(n)]
            for i in range(16):
                B[rng.randrange(n)].add(i)
            certs = [(rows[p] & zeros) | {i for i in S & zeros if rng.randrange(2)}
                     for p, S in zip(U, sets)]
            used = [sum(bool(C & G) for C in certs) for G in B]
            cost = sum(v*len(G) for G, v in zip(B, used))
            a = [sum(bool(G & rows[p] & zeros) for p in U) for G in B]
            assert all(v <= t for v, t in zip(a, used))
            for H, size, cap in product((1, 2), (2, 4), (1, 2)):
                live = {i for p in U for i in rows[p] & zeros
                        if sum(i in S for S in sets) <= cap}
                heavy = light = 0
                for G, v in zip(B, a):
                    if len(G) >= size:
                        occ = sum(len(S & C & G & live) for S, C in zip(sets, certs))
                        if v > H:
                            heavy += occ
                        else:
                            light += occ
                assert heavy*H <= cost*cap and light*size <= cost*H
                count += 1
    return count


if __name__ == "__main__":
    rng = Random(823)
    print("sample means, elementary insertions, two charge bounds")
    print(moment_checks(), check_edges(rng), charge(rng))
