"""Regress the print and the profile leak on the eight-variable image only.

replay.sh supplies the pinned MASS description builder via PYTHONPATH.
"""
from collections import Counter
from itertools import product

from checks import apply, description, layout


Q = 2
U = H = 1 << Q
B = H * Q
P, Z, T = layout(Q, H)
M = 3 * len(P)
W = (M - 1).bit_length()
ROW = 2 * W + 4
N = 2 * M * ROW
POSITIONS = [T[U+1+2*j] * ROW + 2 * W - Q + i for j in range(H) for i in range(Q)]


def digits(n, length):
    return tuple((n >> i) & 1 for i in reversed(range(length)))


def pad(row):
    names, table = row
    extra = tuple(i for i in range(2) if i not in names)[:2-len(names)]
    return (names + extra, tuple(b for b in table for _ in range(1 << len(extra))))


def sample(x):
    addresses = [2*x[i] + x[i+1] for i in range(0, B, Q)]
    succ, pred = ([pad(row) for row in rows] for rows in description(Q, addresses))
    bits = tuple(bit for (j, k), table in succ + pred
                 for bit in digits(j, W) + digits(k, W) + table)
    assert len(bits) == N
    assert all(j != k and max(j, k) < M for (j, k), _ in succ + pred)
    assert tuple(bits[pos] for pos in POSITIONS) == x
    prev = (0,)*M
    assert apply(pred, prev) == prev
    for i in range(len(P)):
        nxt = apply(succ, prev)
        assert apply(pred, nxt) == prev
        assert tuple(nxt[j] for j in P) == (1,)*(i+1)+(0,)*(len(P)-i-1)
        prev = nxt
    assert apply(pred, apply(succ, prev)) != prev
    assert prev[0] == sum(x) % 2
    return bits, prev[0]


def flip(x, i):
    return x[:i] + (1-x[i],) + x[i+1:]


def profiles(samples, block):
    # One signed DNF per group, built from the exact odd patterns.
    terms = [v for v in product((0, 1), repeat=block) if sum(v) % 2]
    return {x: tuple(any(all(bits[p] == a for p, a in zip(POSITIONS[i:i+block], v, strict=True))
                         for v in terms) for i in range(0, B, block))
            for x, (bits, _) in samples.items()}


def run():
    samples = {x: sample(x) for x in product((0, 1), repeat=B)}
    edges = [(x, flip(x, i), pos) for x in samples for i, pos in enumerate(POSITIONS)]
    for x, y, pos in edges:
        a, red = samples[x]
        b, blue = samples[y]
        assert red != blue and a[:pos] == b[:pos] and a[pos+1:] == b[pos+1:] and a[pos] != b[pos]
    print(M, "vertex bits", N, "printed bits", len(samples), "words", len(edges), "oriented flips")
    for block in (1, 2, 4):
        profile = profiles(samples, block)
        for r in range(B//block + 1):
            cuts = sum(profile[x][:r] != profile[y][:r] for x, y, _ in edges)
            assert cuts == len(samples)*r*block
            counts = Counter((profile[x][:r], y) for x, (_, y) in samples.items())
            errors = sum(min(counts[z, 0], counts[z, 1]) for z in product((0, 1), repeat=r))
            assert errors == (len(samples)//2 if r*block < B else 0)
            assert len(edges) <= cuts + 2*B*errors
        assert all(sum(profile[x]) % 2 == y for x, (_, y) in samples.items())
        print("block", block, "first exact profile", B//block, "all shorter prefixes balanced")


if __name__ == "__main__":
    run()
