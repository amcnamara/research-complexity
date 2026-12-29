"""Shared recoding control. Charge the decoder and every use of a mask."""
from collections import Counter
from random import Random

from stagger import bank, bits, odd_even, bitonic
from checks import Probe
from read_tests import reference, check, verifier


def mask_bank(g, table, b):
    k = b.bit_length()-1
    if g is None:
        return [int(any(all(table[r*b+j:r*b+j+k]) for r in range(b)))
                for j in range(0, b-k+1, k)]
    return [g.any(*(g.all(*table[r*b+j:r*b+j+k]) for r in range(b)))
            for j in range(0, b-k+1, k)]


def encode(t, b, row):
    masks = mask_bank(None, row[t.n:t.n+t.m], b)
    start = t.n + t.m
    out = row.copy()
    for j in range(len(t.rules)):
        out[start+j] ^= masks[j % len(masks)]
    return out


def circuit(t, b, mode):
    # 'raw' checks unmasked fields directly.
    # 'stored' receives and unmasks an encoded certificate.
    # 'composed' first expands a raw certificate to that encoding.
    # 'split' intentionally applies inconsistent masks to one report.
    g = Probe(t.n + t.length + t.m)
    pins = list(range(t.first+t.m))
    masks = mask_bank(g, pins[t.first:], b) if mode != "raw" else []
    xor = lambda x, y: g.neg(g.same(x, y))
    conditions = []
    for j, rule in enumerate(t.rules):
        v = len(pins)
        if mode != "raw":
            key = masks[j % len(masks)]
            if mode == "composed":
                v = xor(v, key)
            v = xor(v, key)
        conditions.append(g.same(v, rule(g, pins)))
        pins.append(v)
    for j, u in enumerate(t.answers):
        value = g.neg(pins[u]) if mode == "split" and j == 0 else pins[u]
        conditions.append(g.same(value, len(pins)+j))
    out = g.all(*conditions)
    hits = Counter([out])
    depth = [0]*g.start
    for _, args in g.gates:
        hits.update(args)
        depth.append(1+max(depth[u] for u in args))
    return g, out, (depth[out], sum(hits.values()), max(hits.values()))


def main():
    b = 4
    p = b*b
    t = bank(p, odd_even)
    rng = Random(126)
    names = [r*b+j for j in range(b//2) for r in range(b)]*2
    tables = [[0]*p, [1]*p] + [bits(rng.randrange(1 << p), p) for _ in range(64)]
    raw = [reference(t, names, table) for table in tables]
    coded = [encode(t, b, row) for row in raw]
    assert raw == [encode(t, b, row) for row in coded]

    # Vary one whole group from the all-zero table. This is a lower
    # bound on pointwise activity as other changes may also be possible.
    changed = [0]*len(t.rules)
    for r in range(b):
        x = [int(i//b == r) for i in range(p)]
        c = encode(t, b, reference(t, names, x))
        for j, v in enumerate(c[t.n+p:-p]):
            changed[j] += v != coded[0][t.n+p+j]
    assert min(changed) >= b-1
    print("active under single block probes", dict(Counter(changed)))
    for mode in ("raw", "stored", "composed", "split"):
        g, out, cost = circuit(t, b, mode)
        good = coded if mode in ("stored", "split") else raw
        wrong = [a[:-p] + [1-a[-p]] + a[1-p:] for a in good]
        check(g, out, good, [mode != "split"]*len(good))
        check(g, out, wrong, [mode == "split"]*len(wrong))
        print(mode, len(good), "wrong reports accepted", len(wrong) if mode == "split" else 0,
              "depth/ports/maxfan", cost)


def periods():
    for schedule in (bitonic, odd_even):
        for r in (3, 4, 5, 6):
            t = bank(16, schedule, r)
            g, out, stats = verifier(t, False)
            rows = [reference(t, z, bits(v, 16)) for v in (0, 65535, 20514, 9623)
                    for z in ([0]*16, [3, 9, 5, 4, 2, 7, 12, 14]*2, list(range(16)))]
            check(g, out, rows, [True]*len(rows))
            print(schedule.__name__, r, len(t.rules), stats)
            del g, t


if __name__ == "__main__":
    main()
    periods()
