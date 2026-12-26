"""Construct (1) with positive binary gates on independent blocks of k-set choices."""
from functools import cache
from itertools import combinations, product
from math import comb
from pathlib import Path
from random import Random
import sys

sys.dont_write_bytecode = True
OLD = (Path(__file__).resolve().parents[7] / "representation-complexity"
       / "sprints/consistent-representations/runs/rep-dec25/tickets")
sys.path.insert(0, str(OLD / "cr-common-wire"))
from compiler import Positive, compile_proofs
from choice import decide, profile


def prefix(c, xs, k):
    rows = [[1] + [0]*k]
    for i, x in enumerate(xs):
        prev = rows[-1]
        row = [1] + [0]*k
        for j in range(1, min(i+1, k)+1):
            term = x if j == 1 else c.add("&", prev[j-1], x)
            row[j] = c.add("|", term, prev[j]) if prev[j] else term
        rows.append(row)
    return rows


def threshold(c, xs, k):
    return prefix(c, xs, k)[-1][k]


def omissions(c, xs, r):
    pref, suff = prefix(c, xs, r), prefix(c, xs[::-1], r)
    return [c.fold("|", (c.add("&", pref[i][j], suff[len(xs)-1-i][r-j])
                         for j in range(r+1))) for i in range(len(xs))]


def build_repair(c, xs, r, b, signed):
    """signed(c, positive, negative) implements the clipped point test."""
    @cache
    def rec(h, deleted):
        z = [0 if deleted >> i & 1 else x for i, x in enumerate(xs)]
        if h == 0:
            return threshold(c, z, r)
        neg = (omissions(c, z, r) if h == 1 else
               [rec(h-1, deleted | 1 << i) for i in range(len(z))])
        return signed(c, z, neg)
    return rec(max(0, b-r+1), 0)


def test_point(c, z, neg):
    """Two exact k-sets. Exchange 2 and 3 on the right if position 1 is absent."""
    k = len(z)//4
    x, y = z[:2*k], z[2*k:]
    nx, ny = neg[:2*k], neg[2*k:]
    exact = [threshold(c, v, k) for v in (x, nx, y, ny)]
    npi = ny[:]
    for i in (1, 2):
        npi[i] = c.add("&", c.add("|", ny[0], ny[i]), c.add("|", y[0], ny[3-i]))
    apart = threshold(c, [c.add("|", a, b) for a, b in zip(nx, npi)], k+1)
    outside = c.add("|", threshold(c, nx[:k+1], 2), threshold(c, ny[:k+1], 2))
    return c.fold("&", exact + [apart, outside])


def permute(y):
    if not y & 1 and (y >> 1 ^ y >> 2) & 1:
        return y ^ 6
    return y


def high_block(x, y, k):
    a = (1 << (k+1))-1
    image = y & ~6
    if y & 1:
        image |= y & 6
    if (y & ~1).bit_count() >= k:
        image |= (y & 2) << 1 | (y & 4) >> 1
    return ((x & image).bit_count() >= k or
            min((x & a).bit_count(), (y & a).bit_count()) >= k)


def different(x, y, k):
    return x != permute(y) and bool((x | y) >> (k+1))


def tables(k, t):
    n, w = 2*k, 2*k*t
    mask = (1 << n)-1
    c = Positive(4*w+1)
    labels = list(range(2, 2+2*w))
    pieces = [threshold(c, labels[i:i+n], k) for i in range(0, 2*w, n)]
    left, right = c.fold("&", pieces[:t]), c.fold("&", pieces[t:])
    joint = c.add("&", left, right)
    probes = [c.add("&", left if i < w else right, 2+2*w+i) for i in range(2*w)]
    root = c.fold("|", [c.add("&", joint, 2+4*w)] + probes)

    def blocks(word):
        return [(word >> i) & mask for i in range(0, 2*w, n)]

    def keep(word):
        vals = blocks(word)
        tags = word >> (2*w)
        if tags >> (2*w) and all(high_block(x, y, k) for x, y in zip(vals[:t], vals[t:])):
            return False
        for i in range(2*w):
            if tags >> i & 1 and (vals[i//n] & ~(1 << (i % n))).bit_count() >= k:
                return False
        return True

    def low(word):
        vals = blocks(word)
        tags = word >> (2*w)
        good = [all(x.bit_count() >= k for x in half) for half in (vals[:t], vals[t:])]
        main = bool(tags >> (2*w))
        d = (main and all(good)) or any(good[i//w] and tags >> i & 1 for i in range(2*w))
        multiple = any(x.bit_count() > k and x >> (k+1) for x in vals)
        probe = any(tags >> i & word >> i & 1 and vals[i//n].bit_count() > k
                    for i in range(2*w))
        return bool(d), bool(d and (tags.bit_count() >= 2 or (main and multiple) or probe))

    counts = profile(c, root, keep)
    assert counts[left] == counts[right] == (comb(n, k)**t, w, 0)
    assert counts[joint] == (1, 1, 1)
    assert all(cc <= w and miss == int(g == joint) for g, (_, cc, miss) in counts.items())
    assert decide(c, counts, w)[0] == 1

    repaired = []

    def patch(out, gate, context, l, r, missing):
        assert gate == joint and context == 1 << (4*w)
        index = {}
        for side, col in enumerate((l, r)):
            for i in range(w*side, w*(side+1)):
                required = {p for p in col.rows if p >> i & 1}
                key, = [key for key in col.c if col.cols[key] == required]
                index[i] = col.bits[key]
        tests = []
        for e in range(t):
            keys = [index[side*w+e*n+i] for side in (0, 1) for i in range(n)]
            tests.append(build_repair(out, keys, n, n+2, test_point))
        bit = out.fold("&", [out.fold("|", l.bits.values()), out.fold("|", r.bits.values()),
                            out.fold("|", tests)])
        repaired.append((bit, missing))
        return bit

    out, accepted, _, width = compile_proofs(c, root, keep, set(c.gates), repair=patch)
    assert width == w and len(repaired) == 1
    bit, missing = repaired[0]
    # Independent existential test. All k-subsets in both blocks can be combined.
    choices = {x: [p for p in range(1 << n) if p.bit_count() == k and not p & ~x]
               for x in range(1 << n)}
    diff = {(x, y): any(different(p, q, k) for p in choices[x] for q in choices[y])
            for x in choices for y in choices}

    def check(word, answer_j, answer_bit):
        vals = blocks(word)
        expected = (all(choices[x] for x in vals)
                    and any(diff[x, y] for x, y in zip(vals[:t], vals[t:])))
        assert answer_bit == expected
        d, a = low(word)
        assert (a or answer_j) == (a or (d and keep(word)))

    if (k, t) == (2, 1):
        words = range(1 << c.n)
    else:
        rng = Random(2026)
        main = 1 << (4*w)
        full_a = sum(((1 << (k+1))-1) << (j*n) for j in range(2*t))
        words = [main | full_a, main | ((1 << (2*w))-1)]
        words += [main | x for x in range(1 << (2*w))]
        words += [rng.getrandbits(c.n) for _ in range(4096)]
    for start in range(0, len(words), 1024):
        chunk = words[start:start+1024]
        vs = out.evaluate(pack(chunk, c.n), (1 << len(chunk))-1)
        for i, word in enumerate(chunk):
            check(word, vs[accepted] >> i & 1, vs[bit] >> i & 1)
    print("k,t", k, t, "width", w, "rows", counts[left][0], "missed pairs", missing,
          "gates for J", len(out.gates), "inputs", len(words))


def pack(words, n):
    return [int("".join("1" if x >> i & 1 else "0" for x in reversed(words)), 2)
            for i in range(n)]


if __name__ == "__main__":
    for params in ((2, 1), (3, 1), (2, 2)):
        tables(*params)
